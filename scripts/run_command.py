#!/usr/bin/env python3
"""Execute one request (see .github/workflows/command.yml and produce.yml).

The request comes from: the daily schedule, the owner's Telegram (via the Cloudflare Worker),
or Claude (commands/request.json). Every outcome is reported to Telegram when configured, and
to a GitHub issue as a fallback, so nothing fails silently.

Actions
  produce      make (or resume) one Short; topic/angle/question/fresh/reset/skip are optional
  approve      upload as private + schedule (publish time from the active experiment, or publish_at)
  fix          apply the owner's note with minimal edits, reuse unchanged media, send the new version
  reject       drop the topic, keep the reason as feedback
  rerender     rebuild render/qa/package from saved media (no generation cost)
  verify       check uploads went public on time
  status       send a short status message
  revenue      record revenue entered by the owner (period YYYY-MM[-DD], usd, optional video_id)
  dashboard    rebuild the dashboard and upload it to the Worker's storage
  setup_studio deploy the Cloudflare Worker and connect the Telegram bot
  build_audio  one-time: generate the music and sound-effect library
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from shorts import experiments as X, notify  # noqa: E402
from shorts.config import load                # noqa: E402
from shorts.pipeline import StageFailed, Pipeline          # noqa: E402

JOB_RE = re.compile(r"[a-z0-9-]{3,80}")


def gh(*args: str, check: bool = True) -> str:
    if os.environ.get("SHORTS_NO_GITHUB") == "1":      # offline tests
        return ""
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=check).stdout.strip()


def issue_for(job: str, label: str = "review") -> str | None:
    out = gh("issue", "list", "--label", label, "--state", "open", "--limit", "100",
             "--json", "number,body", "-q",
             f'.[] | select(.body | contains("<!-- job:{job} -->")) | .number', check=False)
    return out.splitlines()[0] if out else None


def alert(p: Pipeline, title: str, body: str) -> None:
    import re as _re
    clean = _re.sub(r"<!--.*?-->", "", body).strip()
    notify.send(p.state, f"⚠️ {notify.esc(title)}\n{notify.esc(clean[:900])}")
    if notify.quiet_now():   # owner away: logged only; Claude's daily runs read the events
        p.state.log(f"ALERT {title}: {clean[:1500]}", "error")
        return
    gh("label", "create", "alert", "--color", "B60205", check=False)
    gh("issue", "create", "--label", "alert", "--title", title[:120], "--body", body[:60000], check=False)


def comment(job: str, text: str, close: bool = False) -> None:
    from shorts.notify import quiet_now
    if quiet_now():          # owner away: no issue comments (GitHub would e-mail him)
        return
    n = issue_for(job)
    if n:
        gh("issue", "comment", n, "--body", text, check=False)
        if close:
            gh("issue", "close", n, check=False)


def fetch_bundle(job: str, into: Path) -> bool:
    into.mkdir(parents=True, exist_ok=True)
    if os.environ.get("SHORTS_NO_GITHUB") == "1":      # offline tests: use a local copy if present
        local = ROOT / "build" / job / "media.tgz"
        if local.exists() and local.parent != into:
            subprocess.run(["tar", "-xzf", str(local), "-C", str(into)], check=True)
        return local.exists()
    r = subprocess.run(["gh", "release", "download", f"review-{job}", "-D", str(into), "--clobber"],
                       capture_output=True, text=True)
    if (into / "media.tgz").exists():
        subprocess.run(["tar", "-xzf", str(into / "media.tgz"), "-C", str(into)], check=True)
    return r.returncode == 0


def cache_voice(job: str) -> bool:
    """Copy a version's narration (voice_text.txt, narration audio, words.json) from its review bundle into
    Pipeline.VOICE_CACHE, keyed by the exact spoken text. Never fails a run: no bundle -> nothing cached."""
    import shutil
    import tempfile
    if not JOB_RE.fullmatch(job or ""):
        return False
    try:
        src = ROOT / "build" / job
        tmp = None
        if not (src / "voice_text.txt").exists():
            tmp = Path(tempfile.mkdtemp())
            fetch_bundle(job, tmp)
            src = tmp
        text_f = src / "voice_text.txt"
        audio = next((src / n for n in ("narration_trim.mp3", "narration_trim.wav", "narration.mp3", "narration.wav")
                      if (src / n).exists()), None)
        if not text_f.exists() or not audio or not (src / "words.json").exists():
            return False
        dst = Pipeline.VOICE_CACHE / Pipeline.voice_key(text_f.read_text())
        dst.mkdir(parents=True, exist_ok=True)
        for f in (text_f, audio, src / "words.json"):
            shutil.copy(f, dst / f.name)
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)
        return True
    except Exception as e:  # noqa: BLE001
        print(f"voice cache skipped for {job}: {e}")
        return False


def preserve_media(p: Pipeline) -> None:
    """After a crash: save every finished-but-unpublished video's media to its review release, so the next run can
    resume it instead of paying for new pictures and voice (30 Oct 2026: a crash lost the knife video's media)."""
    for jj in p.state.jobs("review") + p.state.jobs("paused"):
        d = ROOT / "build" / jj["id"]
        if (d / "final.mp4").exists() and (d / "metadata.json").exists():
            subprocess.run([str(ROOT / "scripts" / "open_review.sh"), jj["id"]], check=False)


def use_backup(p: Pipeline, job: str) -> None:
    """A series video was dropped (owner, 4 Nov 2026: "move on to the next idea"): the next backup idea takes its
    publish slot at once. Backups live in the state setting "series_backups" (a list of produce requests)."""
    pool = json.loads(p.state.get_setting("series_backups") or "[]")
    tie = p._news(job) if p.state.get_job(job) else None
    if not tie or not pool:
        if tie:
            notify.send(p.state, f"🔍 {notify.esc(job)} was dropped and no backup idea is left for its slot.")
        return
    nxt = pool.pop(0)
    p.state.set_setting("series_backups", json.dumps(pool))
    notes = nxt.setdefault("topic_def", {}).setdefault("notes", {})
    news = dict(notes.get("news") or tie)
    news["publish_at"] = tie.get("publish_at")            # the dropped video's slot
    notes["news"] = news
    chain_next(p, {"then": [nxt]})
    notify.send(p.state, f"🔁 {notify.esc(job)} was dropped; backup idea \"{notify.esc(nxt['topic_def'].get('title', ''))}\" "
                         f"is being made for its slot.", silent=True)


def limit_buttons(job: str) -> list:
    """Owner (4 Nov 2026): raise the limit that stopped a video, and finish it, from Telegram."""
    return [[("➕ $1 and finish", f"L1:{job}"), ("➕ $2 and finish", f"L2:{job}")], [("🗑 Drop", f"d:{job}")]]


def paused_note(p: Pipeline, job: str, why: str) -> None:
    notify.send(p.state, f"⏸ {notify.esc(job)} is paused by a spending limit: {notify.esc(why[:220])}\n\n"
                         "Nothing was published. Tap to raise that limit and finish it now, or drop it.",
                buttons=limit_buttons(job))


def hold_for_credits(p: Pipeline, req: dict) -> None:
    """A planned video stopped by low credits is kept and restarted automatically once credits are back
    (14 Nov 2026: the GTA 6 series stopped on BFL credits and its requests were lost)."""
    if not req.get("topic"):
        return
    held = json.loads(p.state.get_setting("credit_held") or "[]")
    if req.get("nonce") and any(h.get("nonce") == req.get("nonce") for h in held):
        return
    held.append({k: v for k, v in req.items() if k != "then"})
    p.state.set_setting("credit_held", json.dumps(held, ensure_ascii=False))


def chain_next(p: Pipeline, req: dict) -> None:
    """A series of videos (e.g. the Learjet news set): this request carries the rest in "then". Dispatch the next one
    now; GitHub queues it behind this run (same concurrency group), so the series runs on its own, one video at a
    time, with no one in the loop - and a crash in this run doesn't stop it."""
    rest = req.get("then") or []
    if not rest:
        return
    nxt = _compact({**rest[0], "then": rest[1:]})
    if os.environ.get("SHORTS_NO_GITHUB") == "1":
        print("next in series:", json.dumps(nxt)[:200])
        return
    import requests
    tok = os.environ.get("GH_DISPATCH_TOKEN") or os.environ.get("GH_TOKEN", "")
    repo = os.environ.get("GITHUB_REPOSITORY", "shalabhdesigns/secret-smart-stuff")
    for attempt in range(3):
        r = requests.post(f"https://api.github.com/repos/{repo}/actions/workflows/command.yml/dispatches",
                          json={"ref": "main", "inputs": {"request": json.dumps(nxt, ensure_ascii=False)}},
                          headers={"authorization": f"Bearer {tok}", "accept": "application/vnd.github+json"},
                          timeout=30)
        if r.status_code == 204:
            p.state.log(f"series: queued next video ({nxt.get('topic')}), {len(rest) - 1} after it")
            return
        time.sleep(10 * (attempt + 1))
    alert(p, "Series stopped", f"Could not queue the next video ({nxt.get('topic')}): GitHub said {r.status_code} "
                               f"{r.text[:300]}. Claude can restart it.")


def news_publish_time(state, now: float | None = None, gap_min: int = 60, margin_min: int = 20) -> str:
    """As soon as possible (margin for YouTube's scheduling) but at least `gap_min` after the last news video."""
    import datetime as dt
    now = now or time.time()
    t = now + margin_min * 60
    last = state.get_setting("news_last_publish")
    if last:
        t = max(t, dt.datetime.fromisoformat(last.replace("Z", "+00:00")).timestamp() + gap_min * 60)
    iso = time.strftime("%Y-%m-%dT%H:%M:00Z", time.gmtime(t + 59))     # next whole minute
    state.set_setting("news_last_publish", iso)
    return iso


def record_features(p: Pipeline, job: str) -> tuple[str, str]:
    """What the video is made of (for the learning loop) + its publish slot. Returns (slot, publish time)."""
    j = p.state.get_job(job)
    d = ROOT / "build" / job
    script = json.loads((d / "script.json").read_text())
    if p._news(job):
        # news tie-in (owner, 2 Nov 2026): publish as soon as ready, at least an hour after the previous news video;
        # not part of the publish-time experiment. A series can fix each video's time ("publish_at", 4 Nov 2026):
        # used if it is still at least 20 minutes away, otherwise as soon as possible.
        slot = "news"
        want = (p._news(job) or {}).get("publish_at")
        import datetime as _dt
        if want and _dt.datetime.fromisoformat(want.replace("Z", "+00:00")).timestamp() > time.time() + 20 * 60:
            when = want              # a fixed slot doesn't push "as soon as ready" videos behind it
        else:
            when = news_publish_time(p.state)
    else:
        fixed = (json.loads((p.state.get_topic(j["topic_id"]) or {}).get("notes") or "{}") or {}).get("publish_at")
        import datetime as _dt
        if fixed and _dt.datetime.fromisoformat(fixed.replace("Z", "+00:00")).timestamp() > time.time() + 20 * 60:
            # a planned batch (5 Nov 2026, the virality batch) fixes each video's time. It joins the publish-time
            # experiment only when that time is one of the arms (recorded as that arm, not a rotated one).
            when, slot = fixed, fixed[11:16]
            for e in X.load_experiments():
                if e.get("variable") == "publish_slot_utc" and e.get("status") == "active":
                    arm = next((a for a, v in e["arms"].items() if v == slot), None)
                    if arm and not p.state.db.execute("SELECT 1 FROM assignments WHERE experiment_id=? AND job_id=?",
                                                      (e["id"], job)).fetchone():
                        with p.state.tx() as db:
                            db.execute("INSERT INTO assignments(experiment_id, job_id, arm, at) VALUES (?,?,?,?)",
                                       (e["id"], job, arm, time.time()))
        else:
            slot = X.slot_for(p.state, job)
            when = X.next_publish_time(p.state, slot, margin_minutes=30)
    topic = p.state.get_topic(j["topic_id"])
    feats = X.features(script, json.loads((d / "visuals.json").read_text()) if (d / "visuals.json").exists() else {},
                       j["artifacts"].get("render"), topic, p.state.job_cost(job))
    try:
        beats, end = p._beat_frames(d)
        feats["beats"] = [{"id": b["id"], "start": b["start"], "words": b["words"]} for b in beats]
        feats.setdefault("seconds", round(end, 1))
    except Exception as e:  # noqa: BLE001
        p.state.log(f"beat timings not recorded: {e}", "warn", job)
    crit = json.loads((d / "critique.json").read_text()) if (d / "critique.json").exists() else []
    if crit:
        feats["self_review"] = {"rounds": len(crit), "mean": crit[-1].get("mean"), "scores": crit[-1].get("scores")}
    lj = d / "learnings.json"
    if lj.exists():                                     # which earlier lessons this video applied (for evaluation)
        feats["learnings_applied"] = json.loads(lj.read_text()).get("applied", [])
    p.state.set_features(job, {**feats, "publish_slot_utc": slot})
    return slot, when


def auto_mode(p: Pipeline) -> bool:
    """Owner (28 Oct 2026): publish without his approval for 28 days when the video passes the final review."""
    a = p.cfg.pipeline.get("approval") or {}
    until = str(a.get("auto_until") or "")
    on = a.get("mode") == "auto" and p.cfg.live and (not until or time.strftime("%Y-%m-%d", time.gmtime()) <= until)
    if a.get("mode") == "auto" and not on and until and not p.state.get_setting(f"auto_ended:{until}"):
        p.state.set_setting(f"auto_ended:{until}", "1")
        notify.send(p.state, f"🔔 The automatic publishing period ended ({until}). New videos now wait for your ✅ "
                             "again. Tell me if you want to extend it.")
    return on


def auto_publish(p: Pipeline, job: str) -> int:
    subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)     # record: release + issue
    d = ROOT / "build" / job
    slot, when = record_features(p, job)
    crit = json.loads((d / "critique.json").read_text()) if (d / "critique.json").exists() else [{}]
    c = crit[-1]
    p.decide(job, "approve", f"auto: passed the final review (mean {c.get('mean')})")
    try:
        rec = p.publish(job, publish_at=when)
    except Exception as e:  # noqa: BLE001
        p.state.set_job_status(job, "approved", str(e))
        alert(p, f"Upload failed: {job}", f"{e}\n\nNothing was published. It will be retried on the next run.")
        return 1
    feats = p.state.db.execute("SELECT data FROM features WHERE job_id=?", (job,)).fetchone()
    if feats:
        p.state.set_features(job, {**json.loads(feats["data"]), "publish_at": when})
    meta = json.loads((d / "metadata.json").read_text())
    sc = c.get("scores") or {}
    cap = (f"✅ <b>{notify.esc(meta.get('title', job))}</b>\nUploaded. Goes public {ist(when)} IST.\n"
           f"{rec.get('url')}\nMy review: {c.get('mean')}/5 · hook {sc.get('hook_curiosity', '?')} · "
           f"credibility {sc.get('visual_credibility', '?')} · share {sc.get('share', '?')} · cost ${p.state.job_cost(job):.2f}\n"
           f"{notify.esc(c.get('summary', ''))}\n<code>job:{job}</code>")
    notify.send_video(p.state, d / "final.mp4", cap, [[("⏸ Stop it", f"s:{job}"[:64])]])
    comment(job, f"✅ Auto-published (private until {when} UTC). {rec.get('url')}", close=True)
    return 0


def send_for_review(p: Pipeline, job: str) -> None:
    """Publish the review bundle (release + issue) and send the video to the owner's phone."""
    subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)
    j = p.state.get_job(job)
    d = ROOT / "build" / job
    meta = json.loads((d / "metadata.json").read_text()) if (d / "metadata.json").exists() else {}
    rv = (j["artifacts"].get("review") or {}).get("content") or {}
    vis = j["artifacts"].get("visuals") or {}
    slot, when = record_features(p, job)
    crit = json.loads((d / "critique.json").read_text()) if (d / "critique.json").exists() else []
    extra = ""
    if crit:
        c = crit[-1]
        sc = c.get("scores") or {}
        extra = (f"My review: {'passed' if c.get('passed') else 'NOT passed'} after {len(crit)} round(s) · "
                 f"hook {sc.get('hook_curiosity', '?')}/5 · credibility {sc.get('visual_credibility', '?')}/5 · "
                 f"rewatch {sc.get('rewatch', '?')}/5 · share {sc.get('share', '?')}/5\n{c.get('summary', '')}")
    notify.review(p.state, job, d / "final.mp4", meta.get("title") or job, rv.get("total", "?"),
                  p.state.job_cost(job), [f for f in (vis.get("flags") or []) if not f.startswith("BLOCKING")],
                  f"{when} UTC (≈ {ist(when)} IST)", extra)


def ist(iso: str) -> str:
    import datetime as dt
    t = dt.datetime.fromisoformat(iso.replace("Z", "+00:00")) + dt.timedelta(hours=5, minutes=30)
    return t.strftime("%a %d %b, %H:%M")


def report_failure(p: Pipeline, job: str) -> None:
    j = p.state.get_job(job)
    ev = p.state.db.execute("SELECT message FROM events WHERE job_id=? ORDER BY at DESC LIMIT 6", (job,)).fetchall()
    alert(p, f"Pipeline problem: {job}",
          f"<!-- job:{job} -->\nstatus: {j['status']} · last finished stage: {j['stage']}\n"
          f"error: {j['error']}\n\nrecent events:\n" + "\n".join(f"- {r['message'][:300]}" for r in ev))


# ---------------- actions ----------------

def keep_rejected(job: str) -> None:
    """Save a video that failed the final review (video, contact sheet, review notes) for inspection."""
    d = ROOT / "build" / job
    files = [str(d / f) for f in ("final.mp4", "contact_sheet.jpg", "critique.json", "review.md", "script.json")
             if (d / f).exists()]
    if files and os.environ.get("SHORTS_NO_GITHUB") != "1":
        gh("release", "create", f"rejected-{job}", *files, "--prerelease", "--title", f"Rejected by self-review: {job}",
           "--notes", "Not sent to the owner. Kept to learn from.", check=False)


def _prewritten_job(p: Pipeline, job: str) -> bool:
    try:
        t = p.state.get_topic(p.state.get_job(job)["topic_id"]) or {}
        return isinstance((json.loads(t.get("notes") or "{}") or {}).get("script"), dict)
    except Exception:  # noqa: BLE001
        return False


def self_review(p: Pipeline, job: str, rounds: int = 3) -> dict:
    """Claude's final review of the finished video, with up to `rounds` reviews (so at most rounds-1 targeted
    fixes). Only a video that passes reaches the owner. See Pipeline.critique for the bar."""
    d = ROOT / "build" / job
    if not (d / "final.mp4").exists():
        fetch_bundle(job, d)
    topic = p.state.get_job(job)["topic_id"]
    try:   # 16 Nov 2026: footage videos cost almost nothing to fix (no image generation): give them 5 rounds
        tn = json.loads((p.state.get_topic(topic) or {}).get("notes") or "{}") or {}
        if tn.get("official_images"):
            rounds = max(rounds, 5)
        if isinstance(tn.get("script"), dict):
            rounds = 1      # 18 Nov 2026 (cost): a script written in session gets one cheap check, no paid fix loop
    except Exception:  # noqa: BLE001
        pass
    c, prev = {}, None
    from shorts.budget import BudgetExceeded
    for r in range(1, rounds + 1):
        try:
            if p.cfg.live and p.cfg.pipeline.get("llm_checks", True) is False:      # owner, 29 Nov 2026: no Anthropic API
                p.state.log("final check off (llm_checks: false): held for Claude's daily check", "info", job)
                return {"passed": False, "check_error": True,
                        "summary": "automatic check is off; waiting for Claude's daily check (not a verdict)"}
            c = p.critique(job, r, prev)
        except BudgetExceeded as e:
            return {**(prev or {}), "passed": False, "budget_stop": True,
                    "summary": f"stopped: budget limit reached before review round {r} ({e})"}
        except Exception as e:  # noqa: BLE001
            # 24 Nov 2026: the Anthropic key returned 401 and the run crashed, leaving all 5 videos in 'review' with no
            # hold event, so the deadline safety net never saw them. A check that could not run is not a verdict:
            # the caller holds the video for Claude (and the safety net publishes it near its slot).
            if "LLMError" not in type(e).__name__ and "Anthropic" not in str(e):
                raise
            p.state.log(f"final check could not run: {str(e)[:200]}", "warn", job)
            return {"passed": False, "check_error": True,
                    "summary": f"could not run (API error: {str(e)[:120]}); not a verdict on the video"}
        if c.get("passed") or c.get("verdict") == "drop" or c.get("unshowable") or r == rounds:
            return c
        p.prepare_prior(job, c)
        try:
            p.decide(job, "selffix", p.fix_note(c, job))
            p.produce(topic)
        except BudgetExceeded as e:   # a spending limit is not a quality verdict: pause, never drop or crash
            return {**c, "passed": False, "budget_stop": True, "summary": f"fix paused: budget limit ({e})"}
        except StageFailed as e:      # the fix itself failed: the video can't be made good, so it isn't published
            p.state.log(f"self-review fix failed: {e}", "warn", job)
            return {**c, "passed": False, "summary": f"{c.get('summary', '')[:250]} (the fix failed: {e})"}
        j = p.state.get_job(job)
        if j["status"] != "review" or j["error"]:
            c = {**c, "passed": False, "summary": f"fix round stopped: {j['status']} {j['error'] or ''}"}
            return c
        prev = c
    return c


def do_produce(p: Pipeline, req: dict) -> int:
    tid = req.get("topic") or (req.get("topic_def") or {}).get("id")
    if tid and req.get("fresh") and not req.get("force"):
        # 18 Nov 2026 (cost): $10 of a $20 balance went on attempts that never published. A topic whose script was
        # dropped twice in the last 36 hours is not tried a third time.
        cutoff = time.time() - 36 * 3600
        drops = [j for j in p.state.jobs() if j["topic_id"] == tid and j["status"] == "rejected"
                 and float(j.get("created_at") or 0) >= cutoff and "review score" in str(j.get("error") or "")]
        if len(drops) >= 2:
            print(f"skip {tid}: dropped {len(drops)} times in 36 h (cost guard)")
            p.state.log(f"{tid} skipped: its script was dropped {len(drops)} times in 36 h", "warn")
            return 0
    for skip in req.get("skip") or []:
        for jj in p.state.jobs():
            if jj["topic_id"] == skip:
                p.state.set_job_status(jj["id"], "rejected", "skipped on request")
        if p.state.get_topic(skip):
            p.state.set_topic_status(skip, "rejected")
    for old in req.get("retire_jobs") or []:
        cache_voice(old)     # 28 Nov 2026 (cost): a remake with the same words reuses this version's voice
        # superseded versions (e.g. made in an old format): close them, keep the topic for a remake
        jj = p.state.get_job(old)
        if jj and jj["status"] in ("review", "failed", "paused", "running"):
            p.state.set_job_status(old, "rejected", "retired: superseded")
            p.state.set_topic_status(jj["topic_id"], "shortlisted")
            comment(old, "Retired: superseded by the current format.", close=True)
    if req.get("action") == "daily":
        # one video a day: two triggers (GitHub's schedule and the Worker's timer) may both fire
        today = time.strftime("%Y-%m-%d", time.gmtime(time.time() + 5.5 * 3600))     # IST day
        qf = ROOT / "config" / "daily_queue.json"
        nxt = None
        if p.cfg.pipeline.get("series_hold"):
            # 16 Nov 2026: a held series must not start from the dated queue either
            print("series_hold is on: the dated queue is skipped today")
            qf = ROOT / "config" / "__none__"
        if qf.exists() and p.state.get_setting("last_daily_ist") != today:
            # owner (5 Nov 2026): a planned batch is made one video per day, in order, before normal daily topics
            done = json.loads(p.state.get_setting("daily_queue_done") or "[]")
            allq = json.loads(qf.read_text()).get("queue") or []
            todays = [it for it in allq if it.get("day") == today and it.get("nonce") not in done]
            # 20 Nov 2026 (owner away 21-27 Nov): if the script desk did not fill all 5 GTA slots for today, evergreen
            # reserve scripts ("reserve": true, written and fact-checked in advance) take the empty slots
            if today <= str(p.cfg.pipeline.get("gta_reserve_until") or ""):
                nxt_day = time.strftime("%Y-%m-%d", time.gmtime(time.time() + 5.5 * 3600 + 86400))
                # slot times (UTC) from config gta_slots; an hour below 06 belongs to the next UTC day
                hm = p.cfg.pipeline.get("gta_slots") or ["14:00", "17:00", "20:00", "23:00", "02:00"]
                slots = [f"{nxt_day if int(h[:2]) < 6 else today}T{h}:00Z" for h in hm]
                have = {((it.get("topic_def") or {}).get("notes") or {}).get("publish_at") for it in todays}
                used = {jj["topic_id"] for jj in p.state.jobs()}
                res = [it for it in allq if it.get("reserve") and it.get("nonce") not in done and it.get("topic") not in used]
                for slot, it in zip([s_ for s_ in slots if s_ not in have], res):
                    todays.append({**it, "slot": slot})
                    p.state.log(f"daily: reserve {it.get('topic')} fills the empty {slot} slot", "warn")
            if todays:
                # owner (14 Nov 2026): several planned videos a day -> one chain; each keeps its fixed publish time
                for it in todays:
                    done.append(it.get("nonce"))
                p.state.set_setting("daily_queue_done", json.dumps(done))
                p.state.set_setting("last_daily_ist", today)
                head = dict(todays[0])
                head["then"] = todays[1:]
                req.clear()
                req.update(head)
                if req.get("slot") and req.get("topic_def"):
                    req["topic_def"] = json.loads(json.dumps(req["topic_def"]))
                    req["topic_def"]["notes"]["publish_at"] = req["slot"]
                print(f"daily: making today's {len(todays)} planned videos: {[t.get('topic') for t in todays]}")
                chain_next(p, req)        # 14 Nov 2026: main() chained the plain daily request, so queue the rest here
                nxt = head
            for item in ([] if todays else json.loads(qf.read_text()).get("queue") or []):
                made = any(jj["topic_id"] == item.get("topic") and jj["status"] in
                           ("published", "approved", "review", "running", "paused") for jj in p.state.jobs())
                if item.get("nonce") not in done and not made and not item.get("day") and not item.get("reserve"):
                    nxt = item
                    break
        if nxt and "then" not in nxt:          # a single planned video (a dated chain was booked above)
            p.state.set_setting("last_daily_ist", today)
            done.append(nxt.get("nonce"))
            p.state.set_setting("daily_queue_done", json.dumps(done))
            req.clear()
            req.update(nxt)
            print(f"daily: making today's planned video {nxt.get('topic')}")
        pause = str(p.cfg.pipeline.get("daily_paused_until") or "") if not nxt else ""
        if pause and today <= pause:
            print(f"daily video paused until {pause} (owner: a special series runs instead)")
            return 0
        if not nxt:
            if p.state.get_setting("last_daily_ist") == today:
                print(f"daily run already done for {today}; skipping")
                return 0
            p.state.set_setting("last_daily_ist", today)
    if p.cfg.live and os.environ.get("ELEVENLABS_API_KEY"):
        # don't start a video that can't get its voice (31 Oct 2026: credits ran out mid-video)
        from shorts.providers.tts import credit_check
        if not credit_check(p.state, os.environ["ELEVENLABS_API_KEY"]).get("ok", True):
            print("ElevenLabs credits too low; not starting a video")
            hold_for_credits(p, req)
            return 0
    if p.cfg.live and os.environ.get("BFL_API_KEY"):
        # same for pictures (3 Nov 2026: the image credits reached 0 after the news series)
        from shorts import usage
        b = usage.bfl(os.environ["BFL_API_KEY"])
        if b.get("source") == "measured" and b.get("usd_left", 1) < 0.60:
            day = time.strftime("%Y-%m-%d", time.gmtime(time.time() + 5.5 * 3600))
            if p.state.get_setting("bfl_empty_warned") != day:
                p.state.set_setting("bfl_empty_warned", day)
                notify.send(p.state, f"⚠️ Image credits (Black Forest Labs) are at ${b['usd_left']:.2f}, not enough for a "
                                     "video (~$0.50). Today's video is on hold. Top up at https://dashboard.bfl.ai/ and "
                                     "send /produce to the studio bot to make it.")
            print("BFL credits too low; not starting a video")
            hold_for_credits(p, req)
            return 0
    pending = p.state.jobs("review")
    if pending and not req.get("topic") and not req.get("allow_parallel"):
        # one video waits for review at a time: remind instead of making another
        notify.send(p.state, f"⏳ {len(pending)} video(s) still waiting for your review "
                             f"(oldest: {pending[0]['id']}). Approve, fix or drop it to get the next one.")
        return 0
    tid = req.get("topic") or ""
    if not tid:
        if len(p.state.topics("shortlisted")) < 3:
            p.discover(8)
        t = p.next_topic()
        tid = t["id"] if t else ""
    if not tid:
        alert(p, "Pipeline problem: no topic", "Discovery returned no usable topics.")
        return 1
    if req.get("topic_def"):
        # a topic written by Claude/the owner (e.g. a news tie-in): create it, then make it like any other
        td = req["topic_def"]
        tid = td["id"]
        ov_path = ROOT / "config" / "series_overrides.yaml"
        if ov_path.exists():          # owner/Claude changes to a queued series video, applied at its start
            import yaml as _yaml
            ov = ((_yaml.safe_load(ov_path.read_text()) or {}).get(tid)) or {}
            if ov:
                notes = dict(td.get("notes") or {})
                add = ov.pop("angle_add", None)
                notes.update(ov)
                if add:
                    notes["angle"] = (notes.get("angle", "") + " " + add).strip()
                td = {**td, "notes": notes}
        p.state.upsert_topic(tid, td["title"], notes=json.dumps(td.get("notes") or {}, ensure_ascii=False),
                             pillar=td.get("pillar", "news"), status="shortlisted")
    if req.get("angle") and p.state.get_topic(tid):
        t = p.state.get_topic(tid)
        notes = json.loads(t.get("notes") or "{}")
        notes["angle"] = req["angle"]
        if req.get("question"):
            notes["question"] = req["question"]
        p.state.upsert_topic(tid, "", notes=json.dumps(notes), status="shortlisted")
        if req.get("question"):
            p.state.db.execute("UPDATE topics SET title=? WHERE id=?", (req["question"], tid))
            p.state.db.commit()
    if req.get("reset"):
        mine = [jj for jj in p.state.jobs() if jj["topic_id"] == tid]
        if mine:
            latest = max(mine, key=lambda jj: jj["created_at"])
            for jj in mine:
                if jj["id"] == latest["id"]:
                    p.state.db.execute("UPDATE jobs SET attempts=0, status='failed' WHERE id=?", (jj["id"],))
                elif jj["status"] in ("failed", "paused", "running"):
                    p.state.db.execute("UPDATE jobs SET status='rejected' WHERE id=?", (jj["id"],))
            p.state.db.commit()
    job = p.produce(tid, fresh=bool(req.get("fresh")))
    j = p.state.get_job(job)
    tries = 1
    while j["status"] == "rejected" and tries < 3 and not req.get("topic"):
        t = p.next_topic()          # the quality gate dropped this topic: try the next best one
        if not t:
            break
        job = p.produce(t["id"])
        j = p.state.get_job(job)
        tries += 1
    topics_left = 2           # a topic that fails the final review is dropped; one more topic is tried
    while j["status"] == "review" and not j["error"] and not req.get("skip_self_review"):
        c = self_review(p, job)
        if c.get("passed"):
            break
        if (_prewritten_job(p, job) or c.get("check_error")) and not c.get("budget_stop"):
            # never drop a script Claude wrote and checked: hold it; Claude fixes it in session (no API cost)
            subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)
            p.state.log(f"{job} held for Claude: final check said {c.get('summary', '')[:200]}", "warn", job)
            print(f"held for checking: {job} ({c.get('summary', '')[:200]})")
            return 0
        if c.get("budget_stop"):
            # not a failed video: keep it, tell the owner, finish it when money allows (never publish it unreviewed)
            preserve_media(p)                                   # keep the paid-for media for the next run
            p.state.set_job_status(job, "paused", c["summary"][:300])
            paused_note(p, job, c["summary"])
            return 0
        reason = f"self-review: {c.get('summary', '')}"[:400]
        keep_rejected(job)
        p.decide(job, "reject", reason)
        p.state.log(f"{job} dropped by self-review: {reason}", "warn", job)
        if req.get("topic"):
            use_backup(p, job)
        topics_left -= 1
        t = p.next_topic() if topics_left > 0 and not req.get("topic") else None
        if not t:
            notify.send(p.state, f"🔍 No video this time: it failed my final check ({c.get('summary', '')[:300]}). "
                                 "I'll try a new topic on the next run.")
            return 0
        job = p.produce(t["id"])
        j = p.state.get_job(job)
    if j["status"] == "review" and not j["error"]:
        if auto_mode(p) and not req.get("hold"):
            return auto_publish(p, job)
        if req.get("hold"):
            # Claude checks it frame by frame first, then sends it with {"action":"send_review","job":...}
            subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)
            print(f"held for checking: {job}")
            return 0
        send_for_review(p, job)
        return 0
    if j["status"] == "paused":
        paused_note(p, job, j.get("error") or "budget limit")
        return 0
    if j["status"] == "review" and str(j.get("error") or "").startswith("held for Claude before voice"):
        # 20 Nov 2026 (cost): the text check found a real script problem before the voice was paid for. Claude fixes
        # it in session (scripts/gta_scripts.py) and remakes it; nothing is published and the owner is not alerted.
        print(f"held for checking (before voice): {job} ({str(j.get('error'))[:300]})")
        return 0
    if j["status"] == "rejected" and req.get("topic"):
        use_backup(p, job)                 # dropped at the review gate: the backup takes the slot
        # a planned video (series or batch) that failed a check is a handled drop, not a crashed run: the owner is
        # told once by report_failure; no failure issue/e-mail
        report_failure(p, job)
        return 0
    if "credit balance is too low" in str(j.get("error") or ""):
        # 17 Nov 2026: the Anthropic account ran dry and all 5 GTA videos of the day failed one by one. Keep the
        # request (it restarts with the others) and tell the owner once, plainly.
        hold_for_credits(p, req)
        if not p.state.get_setting("anthropic_dry_told"):
            p.state.set_setting("anthropic_dry_told", "1")
            notify.send(p.state, "⚠️ The Anthropic API account is out of credit, so videos can't be written. "
                                 "Add credit at console.anthropic.com → Settings → Billing; the held videos restart.")
        return 0
    report_failure(p, job)
    return 1


def do_decision(p: Pipeline, req: dict) -> int:
    action, job, note = req["action"], req.get("job", ""), (req.get("note") or "").strip()
    if not JOB_RE.fullmatch(job):
        raise SystemExit("bad job id")
    j = p.state.get_job(job)
    if not j:
        notify.send(p.state, f"I can't find video {job}.")
        return 1
    up = p.state.db.execute("SELECT * FROM uploads WHERE job_id=?", (job,)).fetchone()
    if up and up["video_id"]:
        notify.send(p.state, f"ℹ️ {job} is already uploaded: {up['url']} (nothing changed).")
        return 0
    d = ROOT / "build" / job
    if action == "reject":
        p.decide(job, "reject", note)
        notify.send(p.state, "🗑 Dropped. The next video comes with the next daily run (or send /produce).")
        comment(job, f"❌ Dropped by owner. Reason: {note or 'none given'}", close=True)
        return 0
    if action == "fix":
        if not note:
            notify.send(p.state, "Please say what to change.")
            return 0
        if j["status"] not in ("review", "approved"):
            notify.send(p.state, f"{job} is '{j['status']}', so it can't be fixed now.")
            return 0
        if p.cfg.live and p.cfg.pipeline.get("llm_checks", True) is False:
            notify.send(p.state, "✏️ The fix button is off (no Anthropic key, 29 Nov). Tell Claude in the Claude app "
                                 "what to change, or ⏸ Stop it.")
            return 0
        fetch_bundle(job, d / "prior")
        for f in ("script.json", "review.json"):
            if (d / "prior" / f).exists() and not (d / f).exists():
                (d / f).write_text((d / "prior" / f).read_text())
        cost_before = p.state.job_cost(job)
        try:
            p.decide(job, "fix", note)
        except Exception as e:  # noqa: BLE001
            notify.send(p.state, f"⚠️ I couldn't apply that fix: {e}. The video is unchanged; try wording it differently.")
            p.state.set_job_status(job, "review")
            return 1
        p.produce(j["topic_id"])
        j2 = p.state.get_job(job)
        if j2["status"] == "review" and not j2["error"]:
            self_review(p, job, rounds=2)
            if req.get("hold"):           # Claude's fix: re-check the frames before the owner sees it
                subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)
                print(f"held for checking: {job}")
                return 0
            send_for_review(p, job)
            extra = p.state.job_cost(job) - cost_before
            notify.send(p.state, f"✏️ Fixed version above (fix cost ${extra:.2f}).", silent=True)
            return 0
        report_failure(p, job)
        return 1
    # approve
    if j["status"] not in ("review", "approved"):
        notify.send(p.state, f"{job} is '{j['status']}', so it can't be approved.")
        return 0
    fetch_bundle(job, d)
    p.decide(job, "approve")
    if not p.cfg.live:
        notify.send(p.state, "✅ Approved (dry-run mode: nothing uploaded).")
        return 0
    # 11 Dec 2026: 5 approvals without "publish_at" went to the old 13:30/02:00 fallback slots although each video's
    # topic notes carry its planned slot (F50 again). A planned slot still 20+ min away now wins over the fallback.
    planned = (json.loads((p.state.get_topic(j["topic_id"]) or {}).get("notes") or "{}") or {}).get("publish_at")
    import datetime as _dtp
    if planned and _dtp.datetime.fromisoformat(planned.replace("Z", "+00:00")).timestamp() <= time.time() + 20 * 60:
        planned = None
    when = req.get("publish_at") or planned or X.next_publish_time(p.state, X.slot_for(p.state, job))
    try:
        rec = p.publish(job, publish_at=when)
    except Exception as e:  # noqa: BLE001
        p.state.set_job_status(job, "approved", str(e))
        alert(p, f"Upload failed: {job}", f"<!-- job:{job} -->\n{e}\n\nNothing was published. Tap Approve again "
                                          "after the cause is fixed.")
        return 1
    feats = p.state.db.execute("SELECT data FROM features WHERE job_id=?", (job,)).fetchone()
    if feats:
        data = json.loads(feats["data"])
        data["publish_at"] = when
        p.state.set_features(job, data)
    notify.send(p.state, f"⬆️ Uploaded (private until {ist(when)} IST).\n{rec.get('url')}\n"
                         "I'll confirm when it is live.")
    comment(job, f"✅ Uploaded as private, scheduled for {when} UTC. {rec.get('url')}", close=True)
    return 0


def do_longform_thumbs(p: Pipeline, req: dict) -> int:
    """{"action":"longform_thumbs","id":"<spec id>","variants":[{"still":"vi_...","lines":["..",".."],"side":"left",
    "focus_x":0.6,"zoom":1.2}, ...],"set":<index or null>}: renders thumb_v<n>.jpg into the release long-<id>; with
    "set", that variant becomes the video's YouTube thumbnail (owner, 30 Nov 2026)."""
    from shorts import longform as LF
    from shorts.publish.youtube import set_thumbnail
    sid = req["id"]
    job = LF.slug(sid)
    d = ROOT / "build" / job
    d.mkdir(parents=True, exist_ok=True)
    files = []
    for i, v in enumerate(req.get("variants") or [], 1):
        out = d / f"thumb_v{i}.jpg"
        LF.thumbnail_still(v["still"], v["lines"], out, v.get("side", "left"), v.get("focus_x"), v.get("zoom", 1.0))
        files.append(out)
    if files:
        subprocess.run(["gh", "release", "upload", job, *map(str, files), "--clobber"], check=True)
    pick = req.get("set")
    if pick:
        row = p.state.db.execute("SELECT video_id FROM uploads WHERE job_id=? AND video_id IS NOT NULL", (job,)).fetchone()
        if not row:
            print(f"{job}: no uploaded video")
            return 1
        t = set_thumbnail(row[0], d / f"thumb_v{int(pick)}.jpg", p.state)
        p.state.set_setting(f"thumb:{job}", "set v%s" % pick if t["ok"] else "retry " + t.get("error", "")[:200])
        print(f"{job}: thumbnail v{pick} {'set' if t['ok'] else t}")
        return 0 if t["ok"] else 1
    print(f"{job}: {len(files)} thumbnails in release {job}")
    return 0


def do_longform(p: Pipeline, req: dict) -> int:
    """Long-form GTA 6 video (owner, 29 Nov 2026). {"action":"longform","id":"<spec id>","mode":"preview"|"publish",
    "publish_at":"<RFC 3339>"?}. preview = render + bundle in the draft release long-<id> (nothing public).
    publish = upload the previewed file (same spec) to YouTube, scheduled for publish_at (or the spec's), + thumbnail.
    Voice is cached per chapter in the release, so a re-render after a fix re-voices only changed chapters."""
    import hashlib
    from shorts import longform as LF
    sid = req["id"]
    spec = LF.load(sid)
    errs = LF.check(spec)
    if errs:
        print("longform spec problems:\n- " + "\n- ".join(errs))
        return 1
    job = LF.slug(sid)
    tag = job
    d = ROOT / "build" / job
    d.mkdir(parents=True, exist_ok=True)
    cache = d / "vcache"
    cache.mkdir(exist_ok=True)
    spec_hash = hashlib.sha1(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:12]
    have = subprocess.run(["gh", "release", "view", tag, "--json", "assets", "-q", ".assets[].name"],
                          capture_output=True, text=True)
    names = have.stdout.split() if have.returncode == 0 else []
    for n in names:
        if n.startswith("vo_"):
            subprocess.run(["gh", "release", "download", tag, "-p", n, "-D", str(cache), "--clobber"], check=False)
    mode = req.get("mode", "preview")
    final, thumb, meta_f = d / "final.mp4", d / "thumbnail.jpg", d / "render.json"
    reuse = mode == "publish" and f"final-{spec_hash}.mp4" in names
    if reuse:
        subprocess.run(["gh", "release", "download", tag, "-p", f"final-{spec_hash}.mp4", "-p", "thumbnail.jpg",
                        "-p", "render.json", "-D", str(d), "--clobber"], check=True)
        (d / f"final-{spec_hash}.mp4").rename(final)
        info = json.loads(meta_f.read_text())
    else:
        if not p.cfg.live:
            print("dry-run mode: long-form needs live mode (real voice)")
            return 1
        recs = LF.voice(spec, d, p.tts, cache=cache)
        spent = sum(r["usd"] for r in recs if not r.get("reused"))
        p.state.add_cost("elevenlabs", "tts_chars", sum(r["chars"] for r in recs if not r.get("reused")), spent, job,
                         estimated=False, meta={"longform": sid})
        out = LF.render(spec, d, recs)
        LF.thumbnail(spec, d)
        info = {"duration": out["duration"], "chapters": out["chapters"], "spec_hash": spec_hash,
                "voice_reused": sum(1 for r in recs if r.get("reused")), "voice_new": sum(1 for r in recs if not r.get("reused")),
                "voice_usd": round(spent, 3)}
        meta_f.write_text(json.dumps(info, indent=1))
        shutil_copy = __import__("shutil").copy
        shutil_copy(final, d / f"final-{spec_hash}.mp4")
        # contact sheet: one frame every 20 s, for Claude's check
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(final), "-vf",
                        "fps=1/20,scale=384:216,tile=6x8", "-frames:v", "1", str(d / "sheet.jpg")], check=False)
        files = [str(d / f"final-{spec_hash}.mp4"), str(thumb), str(meta_f), str(d / "sheet.jpg")]
        files += [str(x) for x in cache.glob("vo_*")]
        if names:
            subprocess.run(["gh", "release", "upload", tag, *files, "--clobber"], check=True)
        else:
            subprocess.run(["gh", "release", "create", tag, *files, "--draft", "--title", f"Long video: {sid}",
                            "--notes", f"Long-form preview for {sid} (not public)."], check=True)
        print(f"longform {sid}: {info['duration']:.0f} s, {len(info['chapters'])} chapters, voice new "
              f"{info['voice_new']} / reused {info['voice_reused']} (${info['voice_usd']}); bundle in release {tag}")
    if mode != "publish":
        return 0
    from shorts.publish.youtube import VideoMeta, set_thumbnail, upload
    when = req.get("publish_at") or spec.get("publish_at")
    chapters = [tuple(c) for c in info["chapters"]]
    vm = VideoMeta(spec["title"], LF.description(spec, chapters), spec.get("tags") or [], "20", "en", False, True, when)
    rec = upload(p.state, job, final, vm)
    if rec.get("video_id"):
        t = set_thumbnail(rec["video_id"], thumb, p.state)
        p.state.set_setting(f"thumb:{job}", "set" if t["ok"] else "retry " + t.get("error", "")[:200])
        p.state.log(f"long video uploaded: {rec.get('url')} (public {when}); thumbnail {'set' if t['ok'] else t}", "info", job)
    print(f"longform {sid}: uploaded {rec.get('url')} scheduled {when}")
    return 0


def do_rerender(p: Pipeline, req: dict) -> int:
    job = req["job"]
    if not JOB_RE.fullmatch(job):
        raise SystemExit("bad job id")
    j = p.state.get_job(job)
    d = ROOT / "build" / job
    if not j or not fetch_bundle(job, d) or not (d / "visuals.json").exists():
        alert(p, f"Pipeline problem: {job}", f"<!-- job:{job} -->\nNo saved media for {job}; a new version is needed.")
        return 1
    after = req.get("after", "visuals")          # the last stage to keep ("voice" re-makes the visuals too)
    if after not in ("voice", "visuals"):
        raise SystemExit("bad stage")
    p.state.db.execute("UPDATE jobs SET stage=?, status='failed', error=NULL WHERE id=?", (after, job))
    p.state.db.commit()
    p.produce(j["topic_id"])
    j = p.state.get_job(job)
    if j["status"] == "review" and not j["error"]:
        if req.get("hold"):           # Claude re-checks the frames first (16 Nov 2026)
            subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)
            print(f"held for checking: {job}")
            return 0
        send_for_review(p, job)
        return 0
    report_failure(p, job)
    return 1


def do_status(p: Pipeline) -> int:
    now = time.time()
    rev = p.state.jobs("review")
    lines = ["📋 Status"]
    lines.append(f"Waiting for your review: {', '.join(j['id'] for j in rev) or 'none'}")
    ups = p.state.db.execute("SELECT job_id, url, status, publish_at FROM uploads ORDER BY at DESC LIMIT 3").fetchall()
    for u in ups:
        lines.append(f"• {u['status']}: {u['url']} ({u['publish_at'] or ''})")
    lines.append(f"Spend last 24 h: ${p.state.spend_since(now - 86400):.2f} · 30 days: ${p.state.spend_since(now - 30 * 86400):.2f}")
    lines.append(f"Topics in backlog: {len(p.state.topics('shortlisted'))}")
    bad = p.state.db.execute("SELECT message FROM events WHERE level='error' AND at>=? ORDER BY at DESC LIMIT 2",
                             (now - 86400,)).fetchall()
    if bad:
        lines.append("Problems (24 h): " + " | ".join(r["message"][:120] for r in bad))
    url = p.state.get_setting("worker_url")
    if url:
        lines.append(f"Dashboard: {url}/dash")
    notify.send(p.state, "\n".join(lines))
    print("\n".join(lines))
    return 0


def do_revenue(p: Pipeline, req: dict) -> int:
    period, usd, vid = str(req.get("period", "")), float(req.get("usd")), str(req.get("video_id") or "")
    if not re.fullmatch(r"\d{4}-\d{2}(-\d{2})?", period) or not (0 <= usd < 1e6) or (vid and not re.fullmatch(r"[\w-]{6,20}", vid)):
        notify.send(p.state, "That revenue entry looks wrong; nothing saved.")
        return 1
    with p.state.tx() as db:
        db.execute("INSERT INTO revenue(period, video_id, usd, source, at) VALUES (?,?,?,?,?) "
                   "ON CONFLICT(period, video_id, source) DO UPDATE SET usd=excluded.usd, at=excluded.at",
                   (period, vid, usd, "owner", time.time()))
    notify.send(p.state, f"💰 Saved: ${usd:.2f} for {period}{' (' + vid + ')' if vid else ''}. Shown on the dashboard after the next refresh.")
    return 0


def do_verify(p: Pipeline) -> int:
    from shorts.publish.verify import run
    res = run(p.state)
    print(json.dumps(res, indent=1))
    return 0


def do_dashboard(p: Pipeline) -> int:
    from shorts.dashboard import build, upload
    html = build(p.state, p.cfg)
    out = ROOT / "build" / "dashboard.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html)
    ok = upload(p.state, html)
    print(json.dumps({"uploaded": ok, "bytes": len(html)}))
    return 0


def _login_link(p: Pipeline) -> str:
    """A one-time link to the Worker's YouTube login (same as sending /ytlogin to the bot)."""
    import secrets as _s
    import requests
    acc = (os.environ.get("CLOUDFLARE_ACCOUNT_ID") or str(p.cfg.pipeline.get("cloudflare_account_id", ""))).strip()
    ns, url = p.state.get_setting("cf_kv_namespace"), p.state.get_setting("worker_url")
    n = _s.token_hex(24)
    r = requests.put(f"https://api.cloudflare.com/client/v4/accounts/{acc}/storage/kv/namespaces/{ns}/values/oauth_link:{n}",
                     params={"expiration_ttl": 1800}, data="1",
                     headers={"Authorization": f"Bearer {os.environ['CLOUDFLARE_API_TOKEN']}"}, timeout=30)
    if r.status_code != 200:
        return "(could not make the link; send /ytlogin to this bot instead)"
    return f"{url}/oauth/start?n={n}"


def _queue_item(nonce: str) -> dict | None:
    qf = ROOT / "config" / "daily_queue.json"
    if not qf.exists():
        return None
    return next((dict(it) for it in json.loads(qf.read_text()).get("queue") or [] if it.get("nonce") == nonce), None)


def _compact(item: dict) -> dict:
    """16 Nov 2026: a queued GTA item is ~27 KB, and GitHub caps a dispatch at 65 KB, so a chain of 5 can't travel
    whole. Items that live in config/daily_queue.json travel as their nonce and are looked up again on arrival."""
    if item.get("nonce") and item.get("topic_def") and _queue_item(item["nonce"]):
        return {"queue_nonce": item["nonce"], **({"slot": item["slot"]} if item.get("slot") else {}),
                "then": [_compact(t) for t in item.get("then") or []]}
    return {**item, "then": [_compact(t) for t in item.get("then") or []]} if item.get("then") else item


def main(path: str) -> int:
    req = json.loads(Path(path).read_text())
    if req.get("queue_nonce"):
        full = _queue_item(req["queue_nonce"])
        if not full:
            raise SystemExit(f"queued item {req['queue_nonce']} not found in config/daily_queue.json")
        full.pop("day", None)
        full["then"] = req.get("then") or []
        for k in ("hold", "test_while_held", "publish_at", "slot", "retire_jobs"):   # 15 Dec: retire_jobs was dropped here; 18 Nov 2026: a held sample of a queued video
            if k in req:
                full[k] = req[k]
        req = full
    if req.get("slot") and req.get("topic_def"):
        # 20 Nov 2026: a reserve script filling an empty slot today (owner away): it takes that slot's publish time
        req["topic_def"] = json.loads(json.dumps(req["topic_def"]))
        req["topic_def"].setdefault("notes", {})["publish_at"] = req["slot"]
    action = req.get("action")
    p = Pipeline(load())
    if req.get("owner_ok_extra_daily_usd"):
        # one-off, owner-approved extra room on the rolling 24 h limit (the monthly cap still applies)
        extra = min(float(req["owner_ok_extra_daily_usd"]), 5.0)
        spent_24h = p.state.spend_since(time.time() - 86400)
        p.budget.limits.daily_usd = max(p.budget.limits.daily_usd, spent_24h + extra)
        p.state.log(f"owner allowed +${extra:.2f} on today's daily limit for this run")
    # ---- Secret Smart Stuff explainers (the live format) ----
    if req.get("backup_pool") is not None:             # backup ideas for a series (see use_backup)
        p.state.set_setting("series_backups", json.dumps(req["backup_pool"]))
    if action in ("produce", "daily") and req.get("topic_def") and p.cfg.pipeline.get("series_hold") \
            and not req.get("test_while_held"):   # 16 Nov 2026: one held test video for the owner to see first
        # a series is on hold (e.g. a provider ran out of credits): keep this request and the rest, spend nothing
        held = json.loads(p.state.get_setting("series_held") or "[]")
        held.append(req)
        p.state.set_setting("series_held", json.dumps(held))
        notify.send(p.state, f"⏸ Series on hold: {req.get('topic')} and {len(req.get('then') or [])} after it are "
                             "saved and will resume when the hold is lifted.", silent=True)
        print("series on hold; request saved")
        return 0
    if action == "series_resume":
        # lift a hold: start the saved requests again (the first carries the rest in "then")
        held = json.loads(p.state.get_setting("series_held") or "[]")
        p.state.set_setting("series_held", "[]")
        for h in held:
            chain_next(p, {"then": [{k: v for k, v in h.items() if k != "then"}] + list(h.get("then") or [])})
        print(f"resumed {len(held)} held series")
        return 0
    if action in ("produce", "daily"):
        chain_next(p, req)          # queue the next video of a series first, so the chain survives a crash
        try:
            return do_produce(p, req)
        except Exception:
            preserve_media(p)       # a crash must not throw away paid-for pictures and voice
            raise
    if action in ("approve", "reject", "fix"):
        return do_decision(p, req)
    if action == "rename_repo":
        # owner asked (28 Oct 2026): repo back to its Secret Smart Stuff name; then redeploy the Worker so its
        # Telegram buttons dispatch to the new name (GitHub redirects git, but not workflow dispatch POSTs)
        import requests
        old, new = os.environ.get("GITHUB_REPOSITORY", ""), f"{os.environ.get('GITHUB_REPOSITORY_OWNER', 'shalabhdesigns')}/{req['name']}"
        if old.lower() != new.lower():
            r = requests.patch(f"https://api.github.com/repos/{old}", json={"name": req["name"]},
                               headers={"authorization": f"Bearer {os.environ['GH_DISPATCH_TOKEN']}",
                                        "accept": "application/vnd.github+json"}, timeout=30)
            print("rename:", r.status_code, r.json().get("full_name") if r.ok else r.text[:300])
            if not r.ok:
                alert(p, "Repo rename failed", f"{r.status_code} {r.text[:500]}")
                return 1
        env = {**os.environ, "GITHUB_REPOSITORY": new}
        d = subprocess.run([sys.executable, str(ROOT / "scripts" / "deploy_worker.py")], capture_output=True, text=True, env=env)
        print(d.stdout, d.stderr[-2000:])
        if d.returncode != 0:
            alert(p, "Studio redeploy after rename failed", d.stdout[-1500:] + "\n" + d.stderr[-1500:])
            return d.returncode
        notify.send(p.state, f"🔧 Repo is now {new}; studio address: {p.state.get_setting('worker_url') or '?'}. "
                             "Buttons and /ytlogin keep working; your YouTube login is unchanged.")
        return 0
    if action == "archive_old_show_data":
        # one-off (28 Oct 2026): move the dropped sketch show's rows out of the live database into a JSON file on
        # the archive branch, then remove those tables, so nothing of it is left in the live system
        tables = [r[0] for r in p.state.db.execute("SELECT name FROM sqlite_master WHERE type='table' AND "
                                                   "(name LIKE '%_bhaukaali' OR name='episodes')")]
        dump = {t: [dict(r) for r in p.state.db.execute(f"SELECT * FROM {t}")] for t in tables}
        wt = ROOT / ".archive-wt"
        subprocess.run(["git", "config", "user.name", "shorts-bot"], check=True)
        subprocess.run(["git", "config", "user.email", "shorts-bot@users.noreply.github.com"], check=True)
        subprocess.run(["git", "fetch", "-q", "origin", "archive/bhaukaali-toons"], check=True)
        subprocess.run(["git", "worktree", "add", "-q", str(wt), "FETCH_HEAD"], check=True)
        (wt / "data").mkdir(exist_ok=True)
        (wt / "data" / "state_export_28oct2026.json").write_text(json.dumps(dump, indent=1, default=str, ensure_ascii=False))
        subprocess.run(["git", "-C", str(wt), "add", "data"], check=True)
        subprocess.run(["git", "-C", str(wt), "commit", "-qm", "Archive: live-database rows of the dropped show"], check=True)
        subprocess.run(["git", "-C", str(wt), "push", "-q", "origin", "HEAD:refs/heads/archive/bhaukaali-toons"], check=True)
        subprocess.run(["git", "worktree", "remove", "--force", str(wt)], check=True)
        with p.state.tx() as db:
            for t in tables:
                db.execute(f"DROP TABLE {t}")
            db.execute("DELETE FROM settings WHERE key LIKE 'publish_slot_ist%' OR key LIKE 'art_%' OR key LIKE 'sketch%'")
        print({t: len(v) for t, v in dump.items()})
        return 0
    if action == "drop_topics":
        for tid in req.get("topics") or []:
            for jj in p.state.jobs():
                if jj["topic_id"] == tid and jj["status"] not in ("published", "approved"):
                    p.state.set_job_status(jj["id"], "rejected", req.get("reason", "dropped"))
            if p.state.get_topic(tid):
                p.state.set_topic_status(tid, "rejected")
        return 0
    if action == "image_bakeoff":
        # same hard prompts on several BFL models; images + credibility checks go to a release and an issue
        from shorts.providers.images import BFLImages
        ic = p.cfg.pipeline["providers"]["images"]
        prices = {**ic["usd_each"], **(req.get("prices") or {})}
        gen = BFLImages(p.cfg.secret("BFL_API_KEY"), ic["model"], ic["width"], ic["height"], prices)
        d = ROOT / "build" / "bakeoff"
        d.mkdir(parents=True, exist_ok=True)
        style = p.cfg.channel["style"]["image_style"]
        rows, files = [], []
        for i, pr in enumerate(req["prompts"]):
            for m in req["models"]:
                out = d / f"p{i + 1}_{m}.png"
                try:
                    if p.cfg.live:
                        p.budget.authorize(float(prices.get(m, 0.08)), "bakeoff", None)
                    img, usd = gen.generate(f"{pr}. {style}. Vertical 9:16 composition.", out, seed=1234 + i, model=m)
                    p.state.add_cost("bfl", "image", 1, usd, "bakeoff")
                    real = p._realism(img, pr, "image model comparison", "bakeoff")
                    rows.append(f"- p{i + 1} {m}: ok={real.get('ok')} blocking={real.get('blocking')}")
                    from PIL import Image as _I
                    im = _I.open(img).convert("RGB")
                    im.thumbnail((720, 1280))
                    jp = out.with_suffix(".jpg")
                    im.save(jp, quality=88)
                    files.append(str(jp))
                except Exception as e:  # noqa: BLE001
                    rows.append(f"- p{i + 1} {m}: ERROR {str(e)[:200]}")
        if files:
            tag = req.get("tag", "bakeoff-1")
            if subprocess.run(["gh", "release", "view", tag], capture_output=True).returncode == 0:
                gh("release", "upload", tag, *files, "--clobber", check=False)
            else:
                gh("release", "create", tag, *files, "--prerelease", "--title", "Image model bake-off",
                   "--notes", "same prompts, several models", check=False)
        gh("issue", "create", "--title", "Image model bake-off", "--body", "\n".join(rows), check=False)
        print("\n".join(rows))
        return 0
    if action == "claude_fix":
        # Claude's own frame check found something: targeted fix, re-review once, keep it held for Claude
        job, note = req.get("job", ""), (req.get("note") or "").strip()
        j = p.state.get_job(job) if JOB_RE.fullmatch(job) else None
        if not j or not note or j["status"] != "review":
            return 1
        d = ROOT / "build" / job
        fetch_bundle(job, d)
        fetch_bundle(job, d / "prior")
        p.decide(job, "selffix", note)
        p.produce(j["topic_id"])
        c = p.critique(job, 9)
        subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)
        print(json.dumps({k: c.get(k) for k in ("passed", "mean", "scores", "summary", "blocking")}, indent=1))
        return 0
    if action == "critic_only":
        # calibration: score an existing video with the final review, no fixes, nothing sent
        job = req.get("job", "")
        if not JOB_RE.fullmatch(job) or not p.state.get_job(job):
            return 1
        d = ROOT / "build" / job
        fetch_bundle(job, d)
        c = p.critique(job, 1)
        body = json.dumps({k: c.get(k) for k in ("passed", "mean", "scores", "summary", "blocking", "improvements",
                                                  "retention_risks")}, indent=1, ensure_ascii=False)
        gh("issue", "create", "--title", f"Calibration: final review of {job}", "--body", body[:60000], check=False)
        print(body)
        return 0
    if action == "health":
        # 20 Nov 2026: can everything run unattended? Credits, logins, limits. Printed (no messages); Claude reads it.
        from shorts import usage
        from shorts.dispatch import anthropic_ok
        out = {"anthropic_ok": anthropic_ok(),
               "elevenlabs": usage.elevenlabs(os.environ.get("ELEVENLABS_API_KEY", "")),
               "youtube": usage.youtube(), "instagram": usage.instagram()}
        try:
            out["youtube_live"] = usage.youtube_live(p.state)
        except Exception as e:  # noqa: BLE001
            out["youtube_live"] = f"error: {e}"
        print("HEALTH " + json.dumps(out, default=str))
        return 0
    if action == "set_covers":   # 20 Nov 2026: put the real logo on every older GTA video's thumbnail in one run
        bad = 0
        for item in req["items"]:
            try:
                tmp = Path(tempfile.mkstemp(suffix=".json")[1])
                tmp.write_text(json.dumps({**item, "action": "set_cover"}))
                bad += main(str(tmp)) or 0
            except Exception as e:  # one old bundle must not stop the rest
                print(f"{item.get('job')}: {e}"); bad += 1
        return 1 if bad else 0
    if action == "set_cover":
        # 19 Nov 2026: Claude picks a better cover frame for a made video: {"job", "frame": {"image", "t", "x"},
        # "lines"?}. Re-renders the cover from the saved clips (no paid call), updates the review release (which the
        # uploads and the Instagram post read) and, if the video is already on YouTube, its thumbnail.
        from shorts.render import cover
        from shorts.publish.youtube import set_thumbnail
        job = req["job"]
        d = ROOT / "build" / job
        if not fetch_bundle(job, d) or not (d / "script.json").exists():
            print(f"{job}: no saved media"); return 1
        jj = p.state.get_job(job)
        tn = json.loads((p.state.get_topic(jj["topic_id"]) or {}).get("notes") or "{}") if jj else {}
        cp = d / "cover_plan.json"
        plan_ = json.loads(cp.read_text()) if cp.exists() else json.loads((d / "cover.json").read_text())
        plan_["frame"] = req.get("frame") or plan_.get("frame")
        if req.get("lines"):
            plan_["lines"] = req["lines"]
        cp.write_text(json.dumps(plan_, ensure_ascii=False))
        cover.make(None, d, badge=req.get("badge") or tn.get("badge"))
        subprocess.run(["bash", "-c", f'cd "{d}" && tar -czf /tmp/media.tgz --exclude=./final.mp4 --exclude=./video.mp4 '
                        '--exclude=./mix.wav --exclude=./mix.bed.wav --exclude=./media.tgz --exclude=./prior . && '
                        f'mv /tmp/media.tgz "{d}/media.tgz"'], check=True)
        gh("release", "upload", f"review-{job}", str(d / "cover.jpg"), str(d / "media.tgz"), "--clobber")
        r = p.state.db.execute("SELECT video_id FROM uploads WHERE job_id=? AND video_id IS NOT NULL", (job,)).fetchone()
        if r:
            t = set_thumbnail(r["video_id"], d / "cover.jpg", p.state)
            print("thumbnail", t)
        print(f"{job}: cover set {plan_['lines']}")
        return 0
    if action == "covers_backfill":
        # owner, 3 Nov 2026: give every published video a designed cover. YouTube: set by API. Instagram: its API can't
        # change the cover of a Reel that is already up, so the owner gets each cover in Telegram to set in the app.
        from shorts.render import cover
        from shorts.publish.youtube import set_thumbnail
        only = req.get("jobs") or []
        rows = p.state.db.execute("SELECT job_id, video_id FROM uploads WHERE video_id IS NOT NULL AND status != 'failed' "
                                  "ORDER BY at").fetchall()
        report = []
        for r in rows:
            job = r["job_id"]
            if only and job not in only:
                continue
            with tempfile.TemporaryDirectory() as tmp:
                d = Path(tmp)
                if not fetch_bundle(job, d) or not (d / "script.json").exists():
                    report.append(f"{job}: no saved pictures, skipped")
                    continue
                try:
                    ask = lambda prompt: p._llm(prompt, None, "cover", est=0.03, max_tokens=600,  # noqa: E731
                                                model=p.cfg.pipeline["providers"]["llm"]["model_script"]).data
                    cp = cover.make(ask, d, news=bool(p._news(job)), news_rule=(p._news(job) or {}).get("cover_rule"))
                except Exception as e:  # noqa: BLE001
                    report.append(f"{job}: cover failed ({e})")
                    continue
                t = set_thumbnail(r["video_id"], d / "cover.jpg", p.state)
                p.state.set_setting(f"thumb:{job}", "set" if t["ok"] else "retry " + t.get("error", "")[:200])
                gh("release", "upload", f"review-{job}", str(d / "cover.jpg"), "--clobber", check=False)
                ig = p.state.db.execute("SELECT permalink FROM ig_posts WHERE job_id=? AND status IN ('posted','manual')",
                                        (job,)).fetchone()
                line = (f"{job}: YouTube {'✅ set' if t['ok'] else '❌ ' + t.get('error', '')[:120]}"
                        + (f"; Instagram: set by hand ({ig['permalink']})" if ig else ""))
                report.append(line)
                notify.send_photo(p.state, d / "cover.jpg",
                                  f"Cover for {notify.esc(job)}: {notify.esc(' / '.join(cp['lines']))}\n"
                                  f"YouTube: {'set ✅' if t['ok'] else 'not set'}"
                                  + (f"\nInstagram: open {ig['permalink']} → ⋯ → Edit → Edit cover → add this image"
                                     if ig else ""))
        msg = "Covers for published videos:\n" + "\n".join(f"- {x}" for x in report)
        gh("issue", "create", "--title", "Covers backfill", "--body", msg, check=False)
        print(msg)
        return 0
    if action == "raise_limit":
        # owner tapped "➕ $N and finish" in Telegram: raise whichever limit stopped this video, then finish it
        job, add = req.get("job", ""), min(5.0, max(0.0, float(req.get("usd", 1))))
        j = p.state.get_job(job) if JOB_RE.fullmatch(job) else None
        if not j:
            return 1
        ev = p.state.db.execute("SELECT message FROM events WHERE job_id=? AND message LIKE 'budget stop:%' "
                                "ORDER BY rowid DESC LIMIT 1", (job,)).fetchone()
        scope = next((sc for sc in ("video", "day", "month") if ev and f"{sc} left" in ev["message"]), "video")
        key = {"video": f"video_extra:{job}",
               "day": "day_extra:" + time.strftime("%Y-%m-%d", time.gmtime(time.time() + 5.5 * 3600)),
               "month": "month_extra:" + time.strftime("%Y-%m", time.gmtime())}[scope]
        p.state.set_setting(key, str(float(p.state.get_setting(key) or 0) + add))
        p.state.add_feedback(job, "limit", f"owner raised the {scope} limit by ${add:.2f}")
        notify.send(p.state, f"✅ {scope.capitalize()} limit raised by ${add:.2f}. Finishing {notify.esc(job)} now.",
                    silent=True)
        f = Path(tempfile.mkstemp(suffix=".json")[1])
        f.write_text(json.dumps({"action": "finish", "job": job, "rounds": 3}))
        return main(str(f))
    if action == "finish":
        # resume a video whose final review/fix was stopped (e.g. by a budget limit): review, fix, then the normal
        # path - publish in auto mode if it passes, drop it if it fails, pause again if a limit stops it
        chain_next(p, req)                  # finish requests can be a series too
        job = req.get("job", "")
        if "publish_at" in req and JOB_RE.fullmatch(job) and p.state.get_job(job):
            # a new slot for a series video (null = as soon as it is ready)
            t = p.state.get_topic(p.state.get_job(job)["topic_id"])
            notes = json.loads(t.get("notes") or "{}")
            if notes.get("news") is not None:
                notes["news"]["publish_at"] = req["publish_at"]
                p.state.upsert_topic(t["id"], "", notes=json.dumps(notes, ensure_ascii=False))
        j = p.state.get_job(job) if JOB_RE.fullmatch(job) else None
        if j and j["status"] in ("published", "approved", "rejected"):
            print(f"{job} is already {j['status']}; nothing to finish")      # a safety resume that wasn't needed
            return 0
        if not j or j["status"] not in ("review", "paused"):
            notify.send(p.state, f"I can't finish {job}: it is {j['status'] if j else 'unknown'}.")
            return 1
        if j["status"] == "paused":
            p.state.set_job_status(job, "review", "")
        d = ROOT / "build" / job
        if not fetch_bundle(job, d) or not (d / "final.mp4").exists():
            # the media is gone (the run that made it crashed): rebuild from the saved, already-reviewed script
            p.state.log("finish: media not saved; rebuilding pictures and voice from the saved script", "warn", job)
            p.state.set_job_status(job, "paused", "")     # produce() skips a job in 'review'; 'paused' resumes it
            p.produce(j["topic_id"])
            j = p.state.get_job(job)
            if j["status"] != "review" or j["error"]:
                if j["status"] == "paused":
                    paused_note(p, job, j.get("error") or "while rebuilding")
                    return 0
                if j["status"] == "rejected":
                    # the rebuilt script failed the fact gate (4 Nov 2026, Jatayu): a drop, not a crash; the backup
                    # idea takes its slot
                    notify.send(p.state, f"🔍 {notify.esc(job)} failed the fact check when rebuilt, so it was dropped: "
                                         f"{notify.esc((j.get('error') or '')[:300])}")
                    use_backup(p, job)
                    return 0
                report_failure(p, job)
                return 1
        try:
            c = self_review(p, job, int(req.get("rounds", 3)))
        except Exception:
            preserve_media(p)
            raise
        if c.get("passed"):
            if req.get("hold"):           # 16 Nov 2026: Claude's own fix on a held video stays held for checking
                subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)
                print(f"held for checking: {job}")
                return 0
            if auto_mode(p):
                return auto_publish(p, job)
            send_for_review(p, job)
            return 0
        if c.get("budget_stop"):
            preserve_media(p)                                   # keep the paid-for media for the next run
            p.state.set_job_status(job, "paused", c["summary"][:300])
            paused_note(p, job, c["summary"])
            return 0
        reason = f"self-review: {c.get('summary', '')}"[:400]
        keep_rejected(job)
        p.decide(job, "reject", reason)
        notify.send(p.state, f"🔍 {job} failed my final check after the fix, so it was dropped: "
                             f"{notify.esc(c.get('summary', '')[:300])}")
        use_backup(p, job)
        return 0
    if action == "ig_hold":
        # 21 Nov 2026 (owner away): cancel only the pending Instagram post of a video whose facts went out of date
        # before it went public (its replacement takes the slot). No owner message, no "stop" feedback.
        from shorts.publish import instagram as IG
        done = {j: IG.hold(p.state, j) for j in req.get("jobs") or []}
        for j, r in done.items():
            p.state.log(f"{j}: Instagram post {r} ({req.get('why', 'replaced')})", "info", job_id=j)
        print(json.dumps(done))
        return 0
    if action == "ig_reschedule":
        # 17 Nov 2026: move only the Instagram post of a video (e.g. Reels that failed and are now overdue)
        # {"moves": {"job": "2026-11-17T12:30:00Z", ...}}
        from shorts.publish import instagram as IG
        done = {}
        for job_id, when in (req.get("moves") or {}).items():
            n = p.state.db.execute("UPDATE ig_posts SET publish_at=?, error=NULL WHERE job_id=? AND status='pending'",
                                   (when, job_id)).rowcount
            p.state.db.commit()
            if n:
                IG._kv_try(IG._kv_put, f"igdue:{job_id}", when, ttl=7 * 86400)
            done[job_id] = f"Instagram at {when}" if n else "not pending"
        print(json.dumps(done))
        notify.send(p.state, "🕒 Instagram times:\n" + "\n".join(f"{k}: {v}" for k, v in done.items()), silent=True)
        return 0
    if action == "reschedule":
        # move publish times of videos not yet public (YouTube + the Instagram queue + our records), and the planned
        # time of queued batch videos (topic notes). {"moves": {"job-or-topic": "2026-11-08T14:00:00Z", ...}}
        import datetime as _dt
        from shorts.publish.youtube import reschedule
        from shorts.publish import instagram as IG
        done = {}
        for key, when in (req.get("moves") or {}).items():
            if _dt.datetime.fromisoformat(when.replace("Z", "+00:00")).timestamp() < time.time() + 30 * 60:
                done[key] = "skipped: too soon"
                continue
            up = p.state.db.execute("SELECT * FROM uploads WHERE job_id=? AND video_id IS NOT NULL", (key,)).fetchone()
            if up:
                if up["status"] not in ("uploaded", "scheduled"):
                    done[key] = f"skipped: {up['status']}"
                    continue
                reschedule(up["video_id"], when)
                with p.state.tx() as db:
                    db.execute("UPDATE uploads SET publish_at=? WHERE job_id=?", (when, key))
                    db.execute("UPDATE ig_posts SET publish_at=? WHERE job_id=? AND status='pending'", (when, key))
                IG._kv_try(IG._kv_put, f"igdue:{key}", when, ttl=7 * 86400)
                done[key] = f"moved to {when}"
            t = p.state.get_topic(key)
            if t:                       # a planned video's topic: its notes carry the fixed time
                notes = json.loads(t.get("notes") or "{}")
                notes["publish_at"] = when
                p.state.upsert_topic(key, "", notes=json.dumps(notes, ensure_ascii=False))
                done.setdefault(key, f"planned for {when}")
        print(json.dumps(done))
        notify.send(p.state, "🕒 Publish times updated:\n" + "\n".join(f"{k}: {v}" for k, v in done.items()), silent=True)
        return 0
    if action == "credit_release":
        # restart videos held for credits, in a chosen order, with new publish times; clears the hold so the
        # automatic restart can't make them twice. {"order": [topic, ...], "moves": {topic: iso_time}}
        held = {h.get("topic"): h for h in json.loads(p.state.get_setting("credit_held") or "[]")}
        chain = []
        for t in req.get("order") or list(held):
            h = held.pop(t, None)
            if not h:
                continue
            when = (req.get("moves") or {}).get(t)
            if when and h.get("topic_def"):
                h["topic_def"].setdefault("notes", {})["publish_at"] = when
            h["nonce"] = f"rel-{t}"
            chain.append(h)
        p.state.set_setting("credit_held", json.dumps(list(held.values()), ensure_ascii=False))
        if chain:
            head = dict(chain[0])
            head["then"] = chain[1:]
            chain_next(p, {"then": [head]})
        print("released", [c["topic"] for c in chain], "still held", list(held))
        return 0
    if action == "credit_hold":
        # park planned videos until credits are back (they restart from the analytics run)
        for it in req.get("items") or []:
            if it.get("queue_nonce") and not it.get("topic"):     # look the queued item up (17 Nov 2026)
                full = _queue_item(it["queue_nonce"]) or {}
                it = {"queue_nonce": it["queue_nonce"], "nonce": it["queue_nonce"], "topic": full.get("topic")}
            hold_for_credits(p, it)
        print(p.state.get_setting("credit_held")[:500])
        return 0
    if action == "cc_clips":
        # owner (14 Nov 2026): find GTA 6 videos we may legally reuse. YouTube's own Creative Commons filter
        # (videoLicense=creativeCommon) + the licence field on each video. A CC BY label only clears the
        # UPLOADER's rights: re-uploads of Rockstar material are flagged, never "safe".
        import requests as _rq
        from shorts.publish.youtube import access_token
        tok = access_token()
        H = {"Authorization": f"Bearer {tok}"}
        qs = req.get("queries") or ["GTA 6", "GTA VI", "Grand Theft Auto VI", "GTA 6 gameplay", "GTA 6 trailer breakdown",
                                    "GTA 6 Vice City", "GTA 6 map"]
        ids = {}
        for q in qs:
            r = _rq.get("https://www.googleapis.com/youtube/v3/search", headers=H, timeout=30, params={
                "part": "snippet", "q": q, "type": "video", "videoLicense": "creativeCommon", "maxResults": 50,
                "order": req.get("order", "viewCount"), "publishedAfter": req.get("after", "2023-12-01T00:00:00Z")})
            if r.status_code != 200:
                print("search error", q, r.status_code, r.text[:200]); continue
            for it in r.json().get("items", []):
                ids[it["id"]["videoId"]] = q
        rows = []
        idl = list(ids)
        for i in range(0, len(idl), 50):
            r = _rq.get("https://www.googleapis.com/youtube/v3/videos", headers=H, timeout=30, params={
                "part": "snippet,status,contentDetails,statistics", "id": ",".join(idl[i:i + 50])})
            for v in r.json().get("items", []):
                sn, st = v["snippet"], v["status"]
                t = sn["title"]
                low = (t + " " + sn.get("channelTitle", "")).lower()
                official = sn.get("channelTitle", "").lower().startswith("rockstar games")
                reupload = (not official) and any(k in low for k in ("official trailer", "trailer 1", "trailer 2",
                                                                        "launch trailer", "extended look", "leak"))
                rows.append({"id": v["id"], "title": t, "channel": sn.get("channelTitle"), "channel_id": sn.get("channelId"),
                             "published": sn.get("publishedAt", "")[:10], "license": st.get("license"),
                             "duration": v["contentDetails"].get("duration"),
                             "views": int(v.get("statistics", {}).get("viewCount", 0) or 0),
                             "flag": "official" if official else ("likely re-upload of Rockstar/leak: do not use" if reupload else "check")})
        rows = [r for r in rows if r["license"] == "creativeCommon"]
        rows.sort(key=lambda r: -r["views"])
        p.state.set_setting("cc_clips_json", json.dumps({"at": time.time(), "rows": rows}))
        print(f"CC videos found: {len(rows)}")
        for r in rows[:80]:
            print(json.dumps(r, ensure_ascii=False))
        return 0
    if action == "audience":
        from shorts import analytics as an
        print(json.dumps(an.audience(p.state)))
        print(p.state.get_setting("audience_json")[:3000])
        return 0
    if action == "clear_planned":
        # owner (5 Nov 2026): drop everything planned except the virality batch (held series requests, backups)
        p.state.set_setting("series_held", "[]")
        p.state.set_setting("series_backups", "[]")
        for jid in req.get("retire_jobs") or []:
            jj = p.state.get_job(jid)
            if jj and jj["status"] in ("failed", "paused", "running", "created", "review"):
                p.state.set_job_status(jid, "rejected", "dropped: owner focused on the 7-video batch (5 Nov)")
        return 0
    if action == "use_backup":
        # a series video was dropped before the automatic hand-over existed: give its slot to the next backup idea
        job = req.get("job", "")
        if JOB_RE.fullmatch(job) and p.state.get_job(job):
            use_backup(p, job)
        return 0
    if action == "self_review":
        job = req.get("job", "")
        if not JOB_RE.fullmatch(job) or not p.state.get_job(job):
            return 1
        c = self_review(p, job, int(req.get("rounds", 3)))
        subprocess.run([str(ROOT / "scripts" / "open_review.sh"), job], check=True)
        print(json.dumps({k: c.get(k) for k in ("passed", "mean", "scores", "summary", "blocking")}, indent=1))
        if not c.get("passed") and req.get("drop_if_failed"):
            p.decide(job, "reject", f"self-review: {c.get('summary', '')}"[:400])
        return 0
    if action == "unpublish":
        # owner tapped "Stop it": keep the video private and cancel its scheduled publish
        from shorts.publish.youtube import unschedule
        up = p.state.db.execute("SELECT * FROM uploads WHERE job_id=?", (req.get("job", ""),)).fetchone()
        if not up or not up["video_id"]:
            notify.send(p.state, "I can't find that upload.")
            return 1
        yt_note = ""
        try:
            unschedule(up["video_id"])
        except Exception as e:  # noqa: BLE001
            # 16 Nov 2026: the stored login only has the upload scope, so YouTube refuses status changes. Still stop
            # Instagram and our records, and tell the owner exactly what to do in Studio.
            yt_note = (f" ⚠️ YouTube refused to unschedule it (the login can only upload). Open "
                       f"https://studio.youtube.com/video/{up['video_id']}/edit → Visibility → Private → Save.")
            print(f"youtube unschedule failed: {e}")
        with p.state.tx() as db:
            db.execute("UPDATE uploads SET status='held', privacy='private' WHERE job_id=?", (up["job_id"],))
        p.state.add_feedback(up["job_id"], "stop", req.get("note", ""))
        from shorts.publish import instagram as ig
        igs = ig.hold(p.state, up["job_id"])
        ig_note = {"held": " The Instagram post is cancelled too.",
                   "posted": " ⚠️ It is already on Instagram: delete it in the Instagram app (the API can't hide it)."}
        notify.send(p.state, (f"⏸ Stopped. {up['url']} stays private (not scheduled)." if not yt_note else
                              f"⏸ Stopped here.{yt_note}") + f"{ig_note.get(igs, '')} Reply to "
                             "this message with what was wrong if you want; I'll learn from it.")
        return 0
    if action == "ig_whoami":
        # which Instagram account the stored login posts to, its token expiry and posting quota (no secrets printed)
        from shorts.publish import instagram as ig
        try:
            msg = "Instagram login OK.\n" + json.dumps(ig.whoami(), indent=1)
        except Exception as e:  # noqa: BLE001
            msg = f"Instagram login check: {e}"
            try:      # which login keys the Worker's store holds (names only, never values)
                msg += "\nStore keys: " + ", ".join(k for k in ig.kv_keys() if not k.startswith(("media:", "oauth_", "ig_state:", "dash")))
            except Exception as e2:  # noqa: BLE001
                msg += f"\nStore keys: unavailable ({e2})"
        gh("issue", "create", "--title", "Instagram login check", "--body", msg, check=False)
        print(msg)
        return 0
    if action == "backfill_reviews":
        # one-off: load the final-review findings of earlier videos into the learning loop (shorts/carry.py)
        from shorts import carry
        import tarfile
        carry._ensure(p.state)
        done = []
        for jj in p.state.jobs()[-12:]:
            if p.state.db.execute("SELECT 1 FROM review_notes WHERE job_id=?", (jj["id"],)).fetchone():
                continue
            with tempfile.TemporaryDirectory() as tmp:
                hist = None
                for tag in (f"rejected-{jj['id']}", f"review-{jj['id']}"):
                    subprocess.run(["gh", "release", "download", tag, "-p", "critique.json", "-p", "media.tgz",
                                    "-D", tmp, "--clobber"], capture_output=True)
                    cj, tgz = Path(tmp) / "critique.json", Path(tmp) / "media.tgz"
                    if cj.exists():
                        hist = json.loads(cj.read_text())
                    elif tgz.exists():
                        with tarfile.open(tgz) as tf:
                            m = next((x for x in tf.getmembers() if x.name.endswith("critique.json")), None)
                            hist = json.loads(tf.extractfile(m).read()) if m else None
                    if hist:
                        break
                for c in hist or []:
                    carry.record_review(p.state, jj["id"], c)
                if hist:
                    done.append(jj["id"])
        print(json.dumps({"backfilled": done}))
        return 0
    if action == "ig_due":
        # same as the instagram workflow: post what is due, preparing early and publishing at the exact minute
        from shorts.publish import instagram as ig
        print(json.dumps(ig.publish_due(p.state, early_min=int(req.get("early_min", 0)),
                                        late_min=req.get("late_min", 20)), default=str))
        return 0
    if action == "ig_watch_test":
        # live check of the Worker's 5-minute watcher: a dummy Reel "due" in 12 minutes. The watcher should start
        # igpost.yml for it within 5 minutes; that run finds nothing to post and ends. The key expires in an hour.
        from shorts.publish import instagram as ig
        ig._kv_put("igdue:watcher-test", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 720)), ttl=3600)
        print("igdue:watcher-test written")
        return 0
    if action == "ig_one":
        # the exact-minute post of one Reel (igpost.yml, started by the Worker ~10-15 min before it is due). This run
        # doesn't save the state database: the result is recorded in the Worker's store (igdone:<job>).
        from shorts.publish import instagram as ig
        job = req.get("job", "")
        if not JOB_RE.fullmatch(job):
            return 1
        print(json.dumps(ig.publish_due(p.state, early_min=60, only=job), default=str))
        # 21 Nov 2026: a cover set right after the upload (video still processing) was replaced by a video frame on
        # YouTube for 3 videos. Set it again now, at the minute the video goes public.
        try:
            from shorts.publish.youtube import set_thumbnail
            up = p.state.db.execute("SELECT video_id FROM uploads WHERE job_id=? AND video_id IS NOT NULL",
                                    (job,)).fetchone()
            tmp = Path(tempfile.mkdtemp())
            gh("release", "download", f"review-{job}", "-p", "cover.jpg", "-D", str(tmp), check=False)
            if up and (tmp / "cover.jpg").exists():
                print("youtube cover again:", json.dumps(set_thumbnail(up["video_id"], tmp / "cover.jpg")))
        except Exception as e:  # noqa: BLE001
            print("youtube cover again failed:", e)
        return 0
    if action == "ig_manual":
        # the owner posted this Reel by hand (Telegram "I posted it" button): never auto-post it later
        from shorts.publish import instagram as ig
        ig.manual(p.state, req.get("job", ""), req.get("permalink") or None)
        notify.send(p.state, f"✅ Noted: {req.get('job')} was posted on Instagram by hand. It won't be posted again.",
                    silent=True)
        return 0
    if action == "ig_hand":
        # Instagram API is down: send the owner the Reel + caption to post by hand now
        from shorts.publish import instagram as ig
        ig.send_for_hand_posting(p.state, req.get("job", ""), req.get("why") or "Instagram API unavailable")
        return 0
    if action == "ig_queue":
        # queue an already-uploaded YouTube video for Instagram at a given time (default: its YouTube publish time)
        from shorts.publish import instagram as ig
        job = req.get("job", "")
        up = p.state.db.execute("SELECT status, publish_at FROM uploads WHERE job_id=?", (job,)).fetchone()
        if not up or up["status"] == "held":
            notify.send(p.state, f"I can't queue {job} for Instagram: it is not a published YouTube video.")
            return 1
        ig.queue(p.state, job, req.get("at") or up["publish_at"])
        print(json.dumps(dict(p.state.db.execute("SELECT * FROM ig_posts WHERE job_id=?", (job,)).fetchone())))
        return 0
    if action == "ig_post":
        # post one already-published YouTube video to Instagram NOW (owner-approved test or catch-up)
        from shorts.publish import instagram as ig
        job = req.get("job", "")
        up = p.state.db.execute("SELECT status FROM uploads WHERE job_id=?", (job,)).fetchone()
        if not up or up["status"] == "held":
            notify.send(p.state, f"I can't post {job} to Instagram: it is not a published YouTube video.")
            return 1
        ig._ensure(p.state)
        with p.state.tx() as db:
            db.execute("INSERT OR IGNORE INTO ig_posts(job_id, status, publish_at, at) VALUES (?,?,?,?)",
                       (job, "pending", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), time.time()))
        try:
            res = ig.post(p.state, job)
        except Exception as e:  # noqa: BLE001
            alert(p, "Instagram test post failed", f"{job}: {e}")
            return 1
        notify.send(p.state, f"📸 Posted to Instagram: {res.get('permalink')}")
        gh("issue", "create", "--title", "Instagram post", "--body", json.dumps(res), check=False)
        return 0
    if action == "send_review":
        job = req.get("job", "")
        if not JOB_RE.fullmatch(job) or not p.state.get_job(job) or p.state.get_job(job)["status"] != "review":
            notify.send(p.state, f"I can't send {job}: it is not waiting for review.")
            return 1
        d = ROOT / "build" / job
        fetch_bundle(job, d)
        send_for_review(p, job)
        if req.get("note"):
            notify.send(p.state, req["note"], silent=True)
        return 0
    if action == "longform":
        return do_longform(p, req)
    if action == "longform_thumbs":
        return do_longform_thumbs(p, req)
    if action == "rerender":
        return do_rerender(p, req)
    if action == "status":
        return do_status(p)
    if action == "tell":   # 8 Dec 2026 (owner: alert when footage runs low): one plain Telegram message to the owner
        text = str(req.get("text") or "").strip()[:900]
        if text:
            r = notify.send(p.state, notify.esc(text))
            print("sent" if r else "not sent (quiet mode or no chat)")
        return 0
    if action == "backfill":
        # videos published before features/experiments existed: record what they were made of
        import time as _t
        for up in p.state.db.execute("SELECT job_id, publish_at FROM uploads WHERE video_id IS NOT NULL").fetchall():
            job = up["job_id"]
            if p.state.db.execute("SELECT 1 FROM features WHERE job_id=?", (job,)).fetchone():
                continue
            d = ROOT / "build" / job
            fetch_bundle(job, d)
            if not (d / "script.json").exists():
                continue
            j = p.state.get_job(job)
            slot = (up["publish_at"] or "T13:30")[11:16]
            for e in X.load_experiments():
                if e.get("variable") == "publish_slot_utc":
                    arm = next((a for a, v in e["arms"].items() if v == slot), None)
                    if arm:
                        X.sync(p.state)
                        with p.state.tx() as db:
                            db.execute("INSERT OR IGNORE INTO assignments(experiment_id, job_id, arm, at) VALUES (?,?,?,?)",
                                       (e["id"], job, arm, _t.time()))
            vis = json.loads((d / "visuals.json").read_text()) if (d / "visuals.json").exists() else {}
            words = json.loads((d / "words.json").read_text()) if (d / "words.json").exists() else []
            from shorts.render.sfx import pick_music
            render = {"duration": (words[-1]["end"] + 0.12) if words else 0, "music": str(pick_music(job) or "")}
            p.state.set_features(job, {**X.features(json.loads((d / "script.json").read_text()), vis, render,
                                                    p.state.get_topic(j["topic_id"]), p.state.job_cost(job)),
                                       "publish_slot_utc": slot, "publish_at": up["publish_at"]})
        return do_verify(p)
    if action == "fetch":
        # copy files from signed URLs (e.g. ElevenLabs generations) into a GitHub pre-release
        import requests
        name = re.sub(r"[^a-z0-9-]", "", req["name"])
        d = ROOT / "build" / name
        d.mkdir(parents=True, exist_ok=True)
        files = []
        for fn, url in (req.get("files") or {}).items():
            fn = re.sub(r"[^A-Za-z0-9._-]", "", fn)
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            (d / fn).write_bytes(r.content)
            files.append(str(d / fn))
        tag = f"media-{name}"
        if subprocess.run(["gh", "release", "view", tag], capture_output=True).returncode == 0:
            gh("release", "upload", tag, *files, "--clobber")
        else:
            gh("release", "create", tag, *files, "--prerelease", "--title", tag, "--notes", "working media")
        return 0
    if action == "accounts":
        # provider balances (no secrets printed), reported on a GitHub issue
        import requests
        lines = []
        try:
            r = requests.get("https://api.elevenlabs.io/v1/user/subscription",
                             headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "")}, timeout=30).json()
            lines.append(f"ElevenLabs: tier={r.get('tier')} used={r.get('character_count')} limit={r.get('character_limit')} "
                         f"next_reset={r.get('next_character_count_reset_unix')} status={r.get('status')}")
        except Exception as e:  # noqa: BLE001
            lines.append(f"ElevenLabs: error {e}")
        try:
            r = requests.get("https://api.bfl.ai/v1/credits", headers={"x-key": os.environ.get("BFL_API_KEY", "")}, timeout=30)
            lines.append(f"BFL: {r.status_code} {r.text[:200]}")
        except Exception as e:  # noqa: BLE001
            lines.append(f"BFL: error {e}")
        gh("issue", "create", "--title", "Accounts check", "--label", "audio", "--body", "\n".join(f"- {x}" for x in lines), check=False)
        print(lines)
        return 0
    if action == "video_status":
        import requests as _rq
        from shorts.publish.youtube import access_token
        ids = ",".join(req["ids"])
        r = _rq.get("https://www.googleapis.com/youtube/v3/videos",
                    params={"part": "status,snippet,statistics,contentDetails", "id": ids},
                    headers={"Authorization": f"Bearer {access_token()}"}, timeout=60)
        rows = [f"- {v['id']}: {v['snippet']['title']} | channel={v['snippet'].get('channelTitle')} | "
                f"privacy={v['status'].get('privacyStatus')} | publishAt={v['status'].get('publishAt')} | "
                f"published={v['snippet'].get('publishedAt')} | madeForKids={v['status'].get('madeForKids')} | "
                f"lang={v['snippet'].get('defaultAudioLanguage')} | dur={v['contentDetails'].get('duration')} | "
                f"views={v['statistics'].get('viewCount')} likes={v['statistics'].get('likeCount')} "
                f"comments={v['statistics'].get('commentCount')} | tags={v['snippet'].get('tags')}"
                for v in r.json().get("items", [])] or [f"no data: {r.status_code} {r.text[:200]}"]
        ch = _rq.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "snippet,statistics,brandingSettings",
                     "mine": "true"}, headers={"Authorization": f"Bearer {access_token()}"}, timeout=60).json()
        for c in ch.get("items", []):
            rows.append(f"- CHANNEL {c['snippet']['title']} | subs={c['statistics'].get('subscriberCount')} | "
                        f"videos={c['statistics'].get('videoCount')} | views={c['statistics'].get('viewCount')} | "
                        f"country={c['snippet'].get('country')} | lang={c['snippet'].get('defaultLanguage')}")
        lst = _rq.get("https://www.googleapis.com/youtube/v3/search", params={"part": "snippet", "forMine": "true",
                      "type": "video", "maxResults": 25, "order": "date"},
                      headers={"Authorization": f"Bearer {access_token()}"}, timeout=60).json()
        for it in lst.get("items", []):
            rows.append(f"- recent: {it['id'].get('videoId')} {it['snippet']['publishedAt']} {it['snippet']['title']}")
        gh("issue", "create", "--title", "Video status", "--body", "\n".join(rows), check=False)
        print(rows)
        return 0
    if action == "diag":
        # run CLI subcommands and post the tail of their output (no secrets are printed by these)
        out = []
        for sub in req.get("run") or ["analytics", "learn"]:
            r = subprocess.run([sys.executable, "-m", "shorts.cli", sub], capture_output=True, text=True, timeout=600)
            tail = (r.stdout + "\n" + r.stderr).strip().splitlines()[-30:]
            out.append(f"### `{sub}` → exit {r.returncode}\n```\n" + "\n".join(tail) + "\n```")
        gh("issue", "create", "--title", "Diagnostics", "--body", "\n\n".join(out), check=False)
        print("\n".join(out))
        return 0
    if action == "yt_login":
        notify.send(p.state, "🔑 Connect the Secret Smart Stuff channel (link works once, 30 minutes):\n" + _login_link(p))
        return 0
    if action == "probe":
        # what each service account looks like right now (names, plans, permissions; never secret values)
        import requests
        out = []
        def safe(label, fn):
            try:
                out.append(f"- {label}: {fn()}")
            except Exception as e:  # noqa: BLE001
                out.append(f"- {label}: ERROR {type(e).__name__}: {str(e)[:200]}")
        repo = os.environ.get("GITHUB_REPOSITORY", "")
        ght = os.environ.get("GH_DISPATCH_TOKEN", "")
        H = {"authorization": f"Bearer {ght}", "accept": "application/vnd.github+json"}
        safe("GH token can read secrets key", lambda: requests.get(f"https://api.github.com/repos/{repo}/actions/secrets/public-key", headers=H, timeout=30).status_code)
        safe("GH token repo admin", lambda: requests.get(f"https://api.github.com/repos/{repo}", headers=H, timeout=30).json().get("permissions"))
        safe("GH token type", lambda: "fine-grained" if ght.startswith("github_pat_") else ("classic" if ght.startswith("ghp_") else "other"))
        tg = os.environ.get("TELEGRAM_BOT_TOKEN", "")
        safe("Telegram bot", lambda: {k: v for k, v in requests.get(f"https://api.telegram.org/bot{tg}/getMe", timeout=30).json().get("result", {}).items() if k in ("first_name", "username")})
        safe("Telegram description", lambda: requests.get(f"https://api.telegram.org/bot{tg}/getMyDescription", timeout=30).json().get("result"))
        safe("Telegram short description", lambda: requests.get(f"https://api.telegram.org/bot{tg}/getMyShortDescription", timeout=30).json().get("result"))
        safe("Telegram webhook", lambda: requests.get(f"https://api.telegram.org/bot{tg}/getWebhookInfo", timeout=30).json().get("result", {}).get("url", "")[:80])
        cft, acc = os.environ.get("CLOUDFLARE_API_TOKEN", ""), os.environ.get("CLOUDFLARE_ACCOUNT_ID", "")
        CH = {"authorization": f"Bearer {cft}"}
        safe("Cloudflare subdomain", lambda: requests.get(f"https://api.cloudflare.com/client/v4/accounts/{acc}/workers/subdomain", headers=CH, timeout=30).json().get("result"))
        safe("Cloudflare workers", lambda: [w.get("id") for w in requests.get(f"https://api.cloudflare.com/client/v4/accounts/{acc}/workers/scripts", headers=CH, timeout=30).json().get("result") or []])
        safe("Cloudflare account", lambda: [a.get("name") for a in requests.get("https://api.cloudflare.com/client/v4/accounts", headers=CH, timeout=30).json().get("result") or []])
        el = {"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "")}
        safe("ElevenLabs plan", lambda: {k: v for k, v in requests.get("https://api.elevenlabs.io/v1/user/subscription", headers=el, timeout=30).json().items() if k in ("tier", "character_count", "character_limit", "next_character_count_reset_unix", "voice_slots_used", "voice_limit", "status")})
        safe("ElevenLabs own voices", lambda: [(v.get("name"), v.get("category")) for v in requests.get("https://api.elevenlabs.io/v1/voices", headers=el, timeout=30).json().get("voices", []) if v.get("category") != "premade"])
        bfl = {"x-key": os.environ.get("BFL_API_KEY", "")}
        safe("BFL credits", lambda: requests.get("https://api.bfl.ai/v1/credits", headers=bfl, timeout=30).json())
        gh("issue", "create", "--title", "Accounts probe", "--body", "\n".join(out), check=False)
        print("\n".join(out))
        return 0
    if action == "whoami":
        # which YouTube channel the stored login uploads to (no secrets printed)
        import requests
        from shorts.publish.youtube import access_token
        try:
            tok = access_token(check_channel=False)
            r = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "snippet,status", "mine": "true"},
                             headers={"Authorization": f"Bearer {tok}"}, timeout=30).json()
            items = r.get("items") or []
            msg = "\n".join(f"- Channel: {c['snippet'].get('title')} | handle: {c['snippet'].get('customUrl')} | id: {c['id']} | "
                            f"madeForKids: {c.get('status', {}).get('madeForKids')}" for c in items) or f"- No channel found: {str(r)[:300]}"
            msg = "Login OK.\n" + msg
        except Exception as e:  # noqa: BLE001
            msg = f"Login check: {e}"
        gh("issue", "create", "--title", "YouTube login check", "--body", msg, check=False)
        print(msg)
        return 0
    if action == "retire":
        for old in req.get("jobs") or []:
            jj = p.state.get_job(old)
            if jj and jj["status"] in ("review", "failed", "paused", "running"):
                p.state.set_job_status(old, "rejected", "retired: superseded")
                p.state.set_topic_status(jj["topic_id"], "shortlisted")
                comment(old, "Retired: superseded by the current format. The topic stays in the backlog.", close=True)
        return 0
    if action == "revenue":
        return do_revenue(p, req)
    if action == "verify":
        return do_verify(p)
    if action == "dashboard":
        return do_dashboard(p)
    if action == "setup_studio":
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "deploy_worker.py")], capture_output=True, text=True)
        print(r.stdout, r.stderr[-2000:])
        if r.returncode == 0:
            notify.send(p.state, "🤝 Connected. New Secret Smart Stuff videos will arrive here for your review.\nSend /help to see what I can do.")
            try:
                do_dashboard(p)
            except Exception as e:  # noqa: BLE001
                print("dashboard skipped:", e)
        else:
            alert(p, "Studio setup problem", r.stdout[-1500:] + "\n" + r.stderr[-1500:])
        return r.returncode
    if action == "build_audio":
        from shorts.providers.music import generate_library, generate_sfx
        key = os.environ.get("ELEVENLABS_API_KEY", "")
        notes = []
        for name, fn, folder in (("music", generate_library, "music"), ("sfx", generate_sfx, "sfx")):
            try:
                notes.append(f"{name}: {len(fn(key, ROOT / 'assets' / folder))} new")
            except Exception as e:  # noqa: BLE001
                notes.append(f"{name} failed: {e}")
        subprocess.run(["git", "config", "user.name", "shorts-bot"], check=True)
        subprocess.run(["git", "config", "user.email", "shorts-bot@users.noreply.github.com"], check=True)
        subprocess.run(["git", "add", "assets/music", "assets/sfx"], check=False)
        if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode != 0:
            subprocess.run(["git", "commit", "-m", "Add generated audio library"], check=True)
            subprocess.run(["git", "push", "origin", "HEAD:main"], check=True)
        print(notes)
        return 0 if all("failed" not in n for n in notes) else 1
    raise SystemExit(f"unknown action {action!r}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
