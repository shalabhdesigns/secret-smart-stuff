# GTA 6 learnings: what works, with numbers

Owner, 20 Nov 2026: learn only from our GTA videos; no generic, repeated observations; every finding must change
the next videos; identifying patterns and improving is Claude's job, not the owner's.

## How this file works (Claude's daily run follows it)
1. Refresh the numbers (4 Dec, F54: first dispatch `analytics.yml` and wait ~2 min for it, the schedule skips runs): `git show origin/state:state/live.db > /tmp/live.db && python3 scripts/gta_learn.py /tmp/live.db`
   (fills "Numbers" below; GTA videos only; no API cost).
2. Judge every **running experiment** whose videos have 24 h numbers: compare its videos with the control
   (same days, other videos) on IG views 24h first, then YT views 24h, IG avg watch seconds and IG skip rate.
   Write the result with the numbers and a decision: **adopt** (becomes a rule below), **drop**, or **extend**
   (not enough videos yet; say how many more).
3. Start 1-2 new experiments for tomorrow: one clear change, a hypothesis with a number, which of tomorrow's
   5 videos get it (set `experiment="E<n>"` in their scripts) and which don't. Never more than 2 at once.
4. Apply every adopted rule to tomorrow's scripts.
5. Rules: a learning without a number, or one that changed nothing, is deleted, not repeated. Never compare with
   the old product videos. Small samples (n < 3 per side) are "extend", not "adopt".

## What the numbers say so far (4 Dec 07:17 UTC, 83 of 88 GTA videos with 24 h numbers)
(F1-F4 deleted 21 Nov; F5 deleted 24 Nov: E3 tested it and is now rule R7.)

- F6 Full analysis (21 Nov 04:18 UTC, all 23 GTA videos; IG + YT live counts; table in the owner report):
  - Version decides most: story + real logo (7 videos, 19-21 Nov) median 1,471 IG views vs 346 (old format, 11)
    and 382 (story without logo, 4). Watch time 19-28 s vs 9-16 s; skip 21-33 % vs 27-44 %. Every IG share
    (13 of 14) and most saves came from the logo videos.
  - Cover picture: a clear Lucia/Jason face (Lucia 1,583; cast 1,267; masked Lucia covers 1,4xx) beats faceless
    covers. The one logo video with a dark car cover (PC v3) got 739, half the others. Faceless covers before the
    logo were mostly 135-350.
  - Topic: characters, records (biggest launches 1,389; review scores 1,471), real world / practical (Tokyo
    1,647; real places 1,470; India price 1,531) and "does it affect me" tech (PS5 1,357) win. Events (NBA 198),
    launch timing (184), timelines (192) and trailer trivia (135) lose. Same as F3, now on 23 videos.
  - Shares and saves come from practical / real-world facts (Tokyo 4+4, real places 4+2, India 3).
  - Comments: ~0 on Instagram everywhere. YouTube: PC v3 got 13 (PC vs console argument) - a side-taking
    question gets comments; a neutral one does not.
  - YouTube: either ~1.0-1.2k or under 400. All 4 videos at 23:00 UTC were under 210 (E3 moves that slot).
    In the logo era every non-23:00 video reached ~1.1k except leak-war (381).
  - Followers: IG 8 total from ~25k views (E2 tests a follow line). YT subscribers 15 -> 49.
  - Length: the 50-65 s story videos hold 19-28 s average watch; E1 still tests 40 s.

- F7 Instagram reach is mostly decided in the first ~6 hours, but not always (21 Nov; corrected 22 Nov):
  real places 1,452 at 5.7 h -> 1,470 at 26 h (99 %); Florida videos 1,271 at 6.7 h -> 1,280 at 41 h. But PC v3 went
  467 at 3.7 h -> 739 at 11 h -> 1,219 at 24 h (+65 % after 11 h).
  Change (22 Nov): judge experiments on 24 h Instagram numbers; a 6 h number is only a preview, never a verdict.
- F8 News made a script wrong before it went out (21 Nov): tonight's "19 million? Here's the catch" video said
  "Take-Two hasn't confirmed a single sales number"; Rockstar published official numbers on 20 Nov ($3.79B day one,
  32.5M copies pre-release). Change: every daily run re-checks the facts of that day's not-yet-public videos
  against the newest news; tonight's 23:00 UTC slot gets a remake with the official numbers.

- F9 Face covers vs no face, 21 Nov batch (IG views, ages 5-17 h): the 3 videos with a big Lucia/Jason face on the
  cover got 1,650 (story length, Lucia in prison orange, 11 h), 1,485 (2021 first look, Lucia close-up, 5 h) and
  1,396 (official sales, Jason at the marina, 8 h). The 2 covers made before R3 without one got 152 (stream record,
  wide jet-ski shot, 17 h) and 340 (Dexter, a masked stranger, 14 h; skip 47 %, watch 12 s). 4-10x. Topic also
  differs (a viewer-count record is event-like; F6), so both count.
  Change: R3 tightened (big face of Lucia or Jason only; no wide shots, no strangers, no masks hiding the face);
  R2 adds viewer/stream-count records to the "avoid" list.
- F10 A huge official number with a famous comparison gets shared (22 Nov): official sales ($3.79B day one, beats
  Avengers: Endgame) got 14 IG shares in 8 h - the most ever (old best 4: Tokyo, real places) - and 29.4 s watch.
  Watch time also jumped on the newest videos: 29.1-30.5 s (story length, official sales, 2021 first look) vs
  19-28 s before. Change: R5 widened: each batch has 1 video built on one big hard number set against something
  everyone knows (23 Nov: critics 99 vs players 5.6 vs Zelda; map about 2x GTA 5).
- F11 YouTube slots (22 Nov): 23:00 UTC stayed weak - official sales 188 YT at 8 h vs 1,396 IG; the replaced 19M
  video 221. 02:00 is mixed: Trailer 2 284 at 24 h (22 % of IG) vs real places 1,040 (71 %) and 2021 first look 912
  at 5 h. 20:00: story length 1,199 YT at 11 h. Change: none yet (E3 already moved 23:00 to 12:00); if 02:00 stays
  under 40 % on 22-24 Nov, test moving it too.
- F12 Every one of the 5 morning scripts on 22 Nov was held by the script check (5 of 5; then 2 + 3 more holds on the
  remakes), mostly for one wording each: the E2 follow line "a new GTA 6 secret every day" (unsourced promise, all
  5), a hedge dropped ("seems quite as big"), "Florida rapper", "Bigfoot is real". Change: follow line is now
  "Follow for more GTA 6 secrets/facts/tips" (no promise); keep every hedge word of the source; describe in-game
  things as in-game ("players have spotted Bigfoot in the game").

- F13 Characters + a relationship question win YouTube and shares (23 Nov): "Is dating Lucia cheating?" got 1,891
  YouTube views (140 % of its 1,347 IG views; the best YT result of any GTA video) and 6 IG shares (2nd best after
  official sales' 14). Console-best: 1,434 IG, 980 YT, 4 shares, 28.2 s watch. Change: each batch keeps >= 1 character
  video with a question that splits viewers on the character (24 Nov: Jason's Army past, "pushed by money or wired
  that way?").
- F14 Lists of small secrets hold viewers worst (23 Nov): weird-secrets 13.5 s average watch, 39 % skip; Kodak radio
  (posters to find) 12.8 s, 36.5 % - vs 22-28 s and 22-32 % for the other three 22 Nov videos. Reach was still
  1,223-1,426. Change: a secret video tells ONE secret as a story with a payoff (24 Nov: Mount Chiliad), never a
  list; how-to steps stay at 3 short beats (24 Nov: Xbox glitch).
- F15 Face covers keep working (23 Nov): all 5 face covers of 22 Nov reached 1,223-1,602 IG views; no video with a
  face cover has fallen under 1,200 IG views (faceless/masked covers: 152, 340). R3 holds.
- F16 Wrong shot descriptions cause most holds after rendering (23 Nov): 4 of 5 remakes rendered today were held by
  the final check for a picture that showed something else - all traced to wrong descriptions (00961 "Lucia" = her
  back; 00920 "dancing" = a scuffle; 00000 = the age-rating card; v_7f4ce4e75d = a stranger; 07899 "a man" = Jason).
  Each costs a ~$0.07 render. Change: 7 descriptions fixed from frames, 00000 marked avoid; a shot not seen in a
  rendered video is previewed with `shotframes` before use. And 10 of 10 morning scripts on 22-23 Nov were held by the
  paid script check for one word stronger than the source; gta_scripts.py now flags (free) absolute words and years
  that no fact claim contains.

- F17 Lucia wins biggest (24 Nov): "Lucia's actress was in GTA 5" got 2,252 IG views at 12 h - the best GTA video
  ever (old best 1,658) - with 30.9 s watch, 21 % skip, 13 saves and 1,632 YouTube views at 12 h. "Is dating Lucia
  cheating?" holds the best YouTube result (1,891 at 24 h; 2,267 now). The other 23 Nov videos: 1,315-1,694 IG.
  Change: E4 tests Lucia's name in the title + a Lucia face cover (25 Nov: lucia-liberty).
- F18 Step-by-step unlock videos get saved (24 Nov): Kodak radio ("how to unlock it") got 48 IG saves; every other
  GTA video got 0-13. Saves are a strong Instagram signal. Change: the practical slot (R5) is a how-to with clear
  steps whenever the news gives one (24 Nov Xbox 60 fps; 25 Nov money glitch).
- F19 YouTube looked slow for the 23 Nov 14:00/17:00/20:00 videos at 4-10 h (map 52, online mode 28, Zelda 106 YT
  vs 1,315-1,694 IG) while the 12:00 video had 1,632 at 12 h. Preview only (F7): judged at 24 h tomorrow. If 2 days
  in a row the non-12:00 videos stay under 30 % of their IG views on YouTube at 24 h, test 4 uploads a day instead
  of 5 (YouTube may be splitting one day's audience across too many uploads).
- F20 Followers are stuck (24 Nov): Instagram 10 followers on 22, 23 and 24 Nov after ~14,000 views (0 per 1,000);
  YouTube subscribers 49 (21 Nov) -> 58 (24 Nov). Views grow, follows don't. The follow line (E2) did not help.
  Change: nothing yet; the next follower test needs a reason to follow (a series), planned once E4 ends.

- F21 Every 24 Nov video beat the 23 Nov batch on Instagram (25 Nov): Cheetah 1,838, Chiliad 1,813, Jason's Army
  1,705, Xbox glitch 1,578 IG views at 3-11 h vs a 23 Nov median of 1,456 at 24 h. Lucia's actress ended at 2,259 at
  24 h (best ever; 1,856 on YouTube = 82 %). Change: the 26 Nov batch keeps the same mix (1 Lucia, 1 big official
  number, how-tos, 1 secret told as one story).
- F22 "Where to find it / how to do it" videos get saved (25 Nov): Kodak radio 48 saves, egg tower 25, Lucia's
  actress 13, Chiliad 11; all other 23-24 Nov videos 0-6. Shares fell to 0-2 a video on 24 Nov (14 on official
  sales). Change: 3 of 5 videos on 26 Nov are step-by-step how-tos (Lucia's magazine looks, car tools, keeping your
  cash) and 1 is a find-it secret with 3 numbered steps (Mario-style caps); steps go in numbered callouts.
- F23 YouTube at 24 h, 23 Nov non-12:00 videos: map 62 (4 % of IG), online mode 616 (36 %), Zelda 459 (34 %), egg
  tower 319 (25 %); 12:00 Lucia actress 1,856 (82 %). YouTube day totals at 24 h fell from 5,807 (22 Nov) to 3,312
  (23 Nov). 24 Nov preview: the 12:00 video (Xbox) had only 101 at 19 h, so the slot alone is not the reason.
  F19's trigger (2 days in a row under 30 %) is not met (2 of 4 were 34-36 %). Change: none yet; judge the 24 Nov
  batch at 24 h tomorrow; if its non-12:00 median is under 30 %, test 4 uploads a day (E5).
- F24 Wrong shot facts caused today's only remake (25 Nov): lucia-liberty opened on extended_look_09026 (2.7 s), the
  5 s hook ran on into a stranger in glasses for 2.5 s, and its cover (08816) was too dark to see Lucia. Remade for
  $0.06 before upload. extended_look_10196 has opened 8 GTA videos and was a cover on 21 and 25 Nov. Change: 15
  shots previewed with shotframes today and their descriptions corrected (2 "Jason/Lucia" shots are strangers);
  the 26 Nov batch opens on 5 different shots, none of them 10196.

- F25 YouTube views often come after 24 h (26 Nov): Jason's Army 267 YT at 24 h -> 1,012 now; online mode 616 -> 970;
  map 62 -> 246; dating Lucia 1,891 -> 2,702. Instagram stays flat after 24 h (+0-1 %). F19/F23 trigger checked on the
  24 Nov batch: non-12:00 videos got 16 % (Army), 62 % (Cheetah), 77 % (Chiliad), 24 % (outsold) of their IG views on
  YouTube at 24 h - median 43 %, over the 30 % bar. Change: no "4 uploads a day" test (5 a day stays); YouTube numbers
  in experiments are read at 48 h, not 24 h.
- F26 The 3 best Instagram videos all hook on an older GTA (26 Nov): Lucia's actress was in GTA 5 2,259; the real
  Cheetah (a classic GTA car) 1,868; GTA 5's Mount Chiliad mystery 1,836 - vs 1,262-1,708 for the other 10 videos of
  23-24 Nov at 24 h (median 1,457). Saves too: Chiliad 11, Lucia's actress 13. Change: E5 tests it (27 Nov: GTA 6
  cut GTA 5's tennis; GTA 4's Niko in GTA 6).
- F27 Two of five 26 Nov covers showed no face (26 Nov): extended_look_10330 at f 0.2 = a basketball hoop with
  Jason's face under the logo; trailer_1_00604 at f 0.8 = a car interior. Both were "25 Nov preview" entries. A third
  try, extended_look_02968 at f 0.2, was too dark. Fixed before upload with launch_trailer_00119 (Jason on the
  phone, bright) and launch_trailer_00263 (Lucia at a red convertible). Change: 10330 and 00604 removed from `faces`;
  the face list is now used up for the week (27 Nov covers reuse 21-23 Nov shots), so the next run previews new
  face shots with `shotframes` (or a still from the catalogue) before picking covers.

- F28 Sales-number videos have worn out (27 Nov): official sales (21 Nov) 1,407 IG and 14 shares; then analyst and
  platform numbers fell each time: outsold consoles 1,423 (25 Nov), 44.9M analyst 957 IG / 135 YT, Sony's PlayStation
  record 213 IG / 49 YT at ~17 h (the lowest of any logo-era video; same day: 1,475-1,644 IG). It had a face cover
  (Jason on the phone), so the topic, not the cover, failed. Change: no sales / launch-number videos (analyst,
  Sony, "outsold") until Rockstar or Take-Two publish a new number; R5's "big number" slot is dropped; R2 tightened.
- F29 Lucia never flops, but her name does not add a lift (27 Nov, E4 dropped): Lucia from Liberty City 1,599 IG and
  Lucia's magazine looks 1,644 IG were +5 % and +11 % over their days (bar +25 %). But they are steady: the 5 Lucia
  videos since 23 Nov got 1,599-2,259 IG, and the best YouTube share of IG (77-108 %; magazine looks 1,783 YT).
  Change: each batch keeps >= 2 Jason/Lucia character videos (28 Nov: ages, four heroes, break-up); Lucia's name in
  the title is no longer required.
- F30 Step videos are saved but not watched (27 Nov): Mario caps (3 steps to find) 11.7 s average watch and 31 %
  skip, but 21 saves; magazine looks 17.7 s, 31 saves; money glitch 26.1 s, 17 saves; car tools 26.2 s, 8 saves. The
  ones that tell a story around the steps (a catch, a "why") hold about twice as long. Change: a how-to has at most 3
  numbered steps and then a catch or a pro move as its payoff (28 Nov snap gun: the alarm catch + the back-door move).
- F31 The `faces` list was used up; official character stills are a new pool (27 Nov): only 3 unused face shots
  were left for 22-28 Nov, all dark or masked. `shotframes` now previews catalogue stills too: 15 previewed, 9 put a
  big face above the logo (Jason_Duval_01/02/07/08/15, Lucia_Caminos_06/07/09/12); wide Jason-and-Lucia stills put
  both faces under the logo (unusable); Jason_Duval_07's eyes sat under the logo. Today's lucia-svu and pc-port
  covers were moved to stills (the old ones repeated 22-23 Nov pictures; lucia-svu's face sat under the logo). A
  cover can now be `{"image": "imgN", "zone": "lower"}` for a still in the video. Change: E6 tests still covers.

- F32 The ~1,500 wall (27 Nov, owner asked how to break it; 53 videos): Instagram reach is 1,115-1,500 for almost
  every Reel since 21 Nov (median 1,243; best 1,875) and is reached in ~6 h, then stops (real places 1,198 at 6 h ->
  1,209 at 7 days). That is Instagram's first test group; 0 of 50 Reels were pushed past it. So IG views between
  1,200 and 1,900 are noise inside the test group: E1-E6 could only move that, never a breakout. Per 1,000 people
  reached: sends 0.8, likes 19, saves 2.4, comments ~0; Mosseri: watch time, likes and sends rank Reels, sends
  matter most for non-followers. Followers 10, so every Reel starts cold.
  YouTube: median 978 views vs 1,494 IG (31 videos since 21 Nov); only 55 % of YouTube views are "engaged" (stayed
  past the start) - 45 % swipe away during the opening, which is a still 2.6 s title card (the Shorts feed shows no
  cover). The two best YouTube videos had the most staying (dating Lucia 64 % -> 2,630; Lucia's actress 60 % ->
  1,972); 45-50 % stayed -> mostly under 500. 12:00 UTC slot median 1,234 YT vs 705 at 02:00.
  Change: judge videos by sends, likes and saves per 1,000 reached, IG breakouts (reach >= 3,000) and YouTube
  "stayed %" (gta_learn.py now reports them), not by IG views; E7 + E8 start 29 Nov; R8.
  Re-checked 28 Nov (35 logo videos since 21 Nov): still 0 breakouts; best reach 1,877 (Lucia's actress).
- F33 Sends and saves come from different videos (28 Nov, 35 logo videos since 21 Nov): the two highest send rates
  are an official big number (official sales 11.7 per 1,000 reached) and a couple debate (dating Lucia 5.0; median
  0.7). The couple debate is also our best YouTube video (2,929 views, 63 % stayed). Saves go to find-it / how-to
  videos (Kodak radio 37.3, Lucia's looks 23.7, egg tower 22.4, Mario caps 17.6 per 1,000; median 2.2), which get
  sent at only 0-1.6. Change: E7's first tests are a couple debate (the viral "Lucia will appreciate this" flowers
  trend) and a "know this before you play" warning (Tourist Trap wipes your cash), both built to be sent; how-tos
  (hunting, police) stay in the control group for saves.
- F34 What GTA 6 players talk about now (web, 28 Nov): the "training the men" trend (Jason's in-game prompts, "Lucia
  will appreciate this"; a husband bought real flowers, IBTimes 27 Nov; Mike From PA's post 1.4 million views; a
  TikTok 3.2 million views), the Chapter 1 money wipe at Tourist Trap (guides from GTABase, MovieWeb, KeenGamer,
  SSBCrack on 19-23 Nov), Vicki's casting (Taryn Manning, reported 23 Nov) and a Ninja Turtles egg (30,000+ likes on
  X, location unknown, so not used). Change: 3 of 29 Nov's 5 videos come from these.
  29 Nov web: the sheriff-truck trick (Reddit, ComicBook 28 Nov), the relationship meter dropping after a day apart
  (r/GTA6 24 Nov; GameRant, VIP Game News 24-27 Nov), Michael's boat in Jason's yard and the Skunk Ape quest (guides
  19-20 Nov). Change: all 5 of 30 Nov's videos come from these + the missable Lucia meditation.

- F35 Older-GTA hooks win, and one of them got sent (29 Nov; E5 judged): the four E5 videos (a GTA 4/5 link in the
  hook) have a median 1,711 IG views vs 1,453 for the same days' control (black-friday 1,135, pc-port 1,499, snap-gun
  1,453; break-up too young) = +18 %. Two were still young when read (ages 1,992 at 8.6 h, four-heroes 1,738 at
  6.6 h), so the gap can only grow. "Ages" (Jason and Lucia's ages, Lucia's licence from GTA 4's Liberty City) has
  15 sends = 9.6 per 1,000 reached (median 0.8; the best since 21 Nov) and 1,560 reach at 8.6 h, at the top of the
  wall. YouTube: E5 videos 1,021-1,353 at 12:00/14:00 vs 227-535 for the control at 17:00-02:00 (slot effect, R8).
  Change: rule R9; 2 of 30 Nov's 5 videos use an older-GTA link (Michael's boat, the Skunk Ape).
- F36 Still covers are not better than trailer-frame covers (29 Nov; E6 judged): 5 still-cover videos median 1,499
  IG (lucia-svu 1,493, pc-port 1,499, ages 1,992, four-heroes 1,738, snap-gun 1,453) vs 7 trailer-frame face covers
  median 1,504 (0 %); sends per 1,000 0-9.6 vs 0-3.7 (one outlier each way). Change: stills stay only as extra cover
  supply (R3 widened); 30 Nov uses 3 trailer frames (last used 22-23 Nov) and 2 new stills (Jason_Duval_05/19,
  previewed 29 Nov; 7 other stills failed: no face, faces cut or under the logo).

- F37 Instagram did not show Lucia Files #1 to anyone (30 Nov): reach 2, views 6 at 15.5 h, while every other Reel of
  29 Nov had 1,039-1,221 reach within 3-8 h (hunting 1,062, lose-cops 1,136, flowers 1,223). The same video got 985
  YouTube views, so the content works; Instagram held it back. It is the only Reel that said "a club ... as a
  bartender and dancer" (the source calls Delights a strip club) over a club-entrance shot, and showed a woman on a
  bed; Instagram does not recommend sexually suggestive content. Change: scripts avoid strip-club/dancer/sex words and
  shots (gta_scripts.py now warns); Lucia Files #2 (today) and #3 have none. Next run reads Lucia Files #2's reach: if
  it is also near 0, the "Lucia Files" series itself is the problem and E8 stops.
- F38 Wrong shots slipped through for 3 of today's 5 videos (30 Nov): a line about Lucia in a bandana over a still of
  masked Jason (an "avoid: violence" still); "construction truck" over a scuffle; "traffic" over a man at a garage;
  "a huge boar" label over an elk. All fixed before upload (3 remakes, voices reused: $0). Change: the checker warns
  on "avoid" stills; 2 shot descriptions corrected; tomorrow's 5 scripts lean on stills and shots seen in renders.
- F39 Sends, first E7 read (30 Nov, ages 9-18 h): E7 flowers 4.9 sends per 1,000 reached (6 shares; reach 1,223),
  tourist-trap 0.9 (but 15.2 saves); control hunting 1.9, lose-cops 0. Median of all logo videos ~0.8. Too early to
  judge (n=2 vs 2); E7 continues to n=6.
- F40 What GTA 6 players talk about now (web, 30 Nov): the UFO abduction trophy "The Truth Is Out There" (Beebom,
  GamesFuze), the secret Satan mission in Port Gellhorn (GamingBible 23 Nov), the postgame relationship lock (TheGamer
  29 Nov, from Reddit), a "portal to 2002 Vice City" (one source only, not used). Change: 3 of 1 Dec's 5 videos.

- F41 Older-GTA secrets are our best send engine (1 Dec): Michael's boat (R9) got 16 IG shares in 13 h = 13.3 sends
  per 1,000 reached (the best since 21 Nov; median ~0.8), 47.5 likes per 1,000 (best ever; median ~15), 19.3 % skip
  (lowest) and 24.6 s watch; YouTube 1,176. The three R9 videos with numbers: ages 9.6, niko-cameo 2.7, michael-boat
  13.3 sends per 1,000. Change (R10 double-down, >= 3x median sends): the "older-GTA jaw-drop secret" format gets 2
  slots on 2 Dec (Belville house hidden in San Andreas, 12:00; the 2002 Vice City portal, 14:00), and long video 2 is
  "20 old GTA secrets inside GTA 6".
- F42 The Lucia Files are not blocked; #1's topic was (1 Dec): Lucia Files #2 reached 1,907 people in 15 h (top of the
  wall; best since Lucia's actress 1,882) with 23.6 s watch, while #1 (strip-club job) reached 3. So F37 holds: the
  topic, not the series. But #2 got 0.5 sends per 1,000: the series brings reach, not sends. E8 is read on 2 Dec.
- F43 Bold mode did not ship on 1 Dec, and a strip-club sign was in 2 videos (1 Dec): the checker stopped on one cover
  line starting "GTA 6", so config/gta_scripts.json was never rewritten and the 05:47 run made all 5 with the old,
  quiet titles and covers. Also vi_Port_Gellhorn_04 (described as "neon roadside signs") is the Delights strip-club
  sign ("new girls", "hiring dancers"); it was in the UFO and Satan videos. Fixed before upload: 5 remakes with the
  voices reused ($0), new bold titles/covers looked at; the still is now "avoid". Change: a script commit is only
  made after gta_scripts.py prints "wrote config/gta_scripts.json".
- F44 What GTA 6 players talk about now (web, 1 Dec): the soundtrack is the first game album ever at No. 1 on the
  Billboard 200 (30 Nov); Circana says GTA 6 took over 40 % of all PS5/Xbox play time in week one; patch 930.087.001
  (30 Nov) removed the phone trick that gave first person, and players want a real first-person mode; PS5 error
  CE-108255-1 refunds; the first 100 % in 9 days; Asmongold on a wanted billboard; a Red Dead Undead Nightmare
  painting. Biggest new GTA 6 Shorts (LetsPlayIndex, ~1 Dec): "Is Jason Jack's Son?" 461K, "Jason X Lucia" 109K,
  "Jason Breaks Up With Lucia" 15K - short yes/no questions with the characters' names first. Change: 2 of 2 Dec's 5
  come from this list (first-person patch, Billboard); 3 Dec tests a names-first question title ("Is Lucia...?").

- F45 In-game secrets with no footage got the lowest reach of the week (2 Dec): the three 30 Nov-1 Dec secrets told
  over mood shots reached 301 (Bigfoot hunter, 24 h; 43 % skip, 9.8 s watch), 741 (UFO, 40 % skip) and 1,011 (Satan,
  49 % skip, 9.8 s watch) people on Instagram, vs 1,178-1,438 for the same days' Jason/Lucia videos. They still got
  the most saves (UFO 20.2, Satan 32.6 per 1,000; median ~2) and Satan 1.0 sends - people keep them, but the feed stops
  showing them after a weak first test. The same videos were the worst picture-match (F38: 3 of 12 beats). Change: the
  3 Dec batch has no in-game secret without footage; all 5 are Jason/Lucia, places or trailer moments we can show
  (FACT cards only for facts no footage shows, max 3).
- F46 Picture-match fixes caught on today's videos (2 Dec, match.jpg): billboard-no1 put Real Dimez (an in-game
  singer) under "Olivia Rodrigo came second" - viewers would read her as Olivia - and a man by spray cans under "57,000
  vinyl records". Both are FACT cards now (remake v2, voice reused, $0). Two covers rendered dark/cut (vice-portal:
  00232; first-person: 09026) and were re-made with lit faces (launch_trailer_00119, trailer_1_00625). Change: a line
  that names a real person never sits on any in-game face, not just on Jason/Lucia (checked in the storyboard).
- F47 What GTA 6 players talk about now (web, 2 Dec): Rockstar's Original Score by Justice (Grammy-winning duo) on
  11 Dec, 30 tracks + bonus, ~3 hours (GameRant, Screen Rant); fans think Jason and Lucia's actors are dating (Dexerto
  1 Dec; NOT used: a rumour about real people's private lives); a new first-person glitch after the patch (NOT used:
  exploit risk); Rockstar's character texts ("best or worst thing to ever happen to him") keep circulating. No reliable
  48 h numbers for other channels' GTA 6 Shorts were found on the web today. Change: 3 Dec uses the score (hot take),
  Rockstar's Jason/Lucia texts (POV, Hinglish) and the Bonnie and Clyde inspiration (real crime).

- F48 Day 1 of bold mode (2 Dec, IG at ~17-24 h): reach belville-house 1,159, eat-first 1,084, first-person 1,083,
  billboard-no1 1,154 (5 PM-2 AM slots); YouTube 1,179 / 1,260 / 1,144 / 712. All inside the wall; 0 breakouts. The
  one standout is the brain-breaking number (Billboard No. 1): 4.3 sends and 36.4 likes per 1,000 reached (medians
  ~0.8 and ~15), lowest skip of the day (21.7 %). Playing-it-wrong (meals) and Rockstar-vs-fans (first person) got 0
  sends and 6.5 likes per 1,000 - the weakest. Change: none yet (R10 needs 3 runs per format; first kill/double-down
  read 5 Dec). 4 Dec tests the two weak formats once more with stronger, showable topics (settings list, downgrade
  verdict) so the 5 Dec read is fair.
- F49 YouTube showed the Satan Short to almost no one (3 Dec): "You Can FIGHT SATAN" has 2 YouTube views after 36 h
  while Instagram reached 1,033 people and every other Short of the week got 700-1,600 on YouTube. A Satan/Hell topic is
  the likely cause (YouTube limits some horror/occult content). Change: no Satan, demon or Hell topics.
- F50 The 3 Dec batch nearly did not ship (3 Dec): GitHub's late "produce" schedule started it at 21:41 UTC (03:11
  IST), made video 1 only, and could not queue videos 2-5 (produce.yml had no dispatch token). The Worker's 00:17 UTC
  run then saw the day as done. Fixed: produce.yml has GH_DISPATCH_TOKEN; the 4 missing videos were made at 07:15 UTC,
  checked (match.jpg, covers) and approved for their slots. Also: an "approve" without publish_at goes to the 13:30
  fallback slot, and "reschedule" fails (YouTube login lacks the scope), so lucia-first goes out 13:30, not 12:00.
  Change: every approve request carries "publish_at".
- F51 What GTA 6 players talk about now (web, 3 Dec): "downgrade" claims after the patches, debunked by Digital
  Foundry - the only real change was the weather that had been stuck (Kotaku, 2 Dec); Kotaku's "stop playing and change
  these settings" list (2 Dec); Michael's son Jimmy's cameo in "Headliners" (GTABase, GameRant); GTA 6 is the US's
  best-selling physical game of 2026 after one week (Circana, 2 Dec; NOT used: sales numbers are worn out, F28).
  No reliable 48 h numbers for other channels' GTA 6 Shorts were found. Change: 4 Dec uses downgrade, settings, Jimmy,
  plus Rockstar's own Lucia/Jason and Cal pages.

- F52 Bold mode, first full 24 h read (4 Dec; Instagram reach / YouTube views at 24 h / sends per 1,000 reached):
  2 Dec batch: jaw-drop older GTA (belville-house) 1,175 / 1,197 / 0.9; playing it wrong (eat-first) 1,092 / 1,352 /
  0.0; Rockstar vs fans (first-person) 1,091 / 1,165 / 0.0; brain-breaking number (billboard-no1) 1,198 / 1,234 / 4.2
  (35.9 likes per 1,000, the best of the week). All inside the wall; 0 breakouts. 3 Dec previews (11-18 h): real crime
  (bonnie-clyde, the real outlaw couple behind Jason and Lucia) 1,688 reach at 14 h - the best bold-mode reach so far,
  21.7 % skip, 1.8 sends; myth test (lucia-first) 1,178 reach, 1,417 YouTube (the best bold-mode YouTube); POV (pov-jason)
  728 at 5 h; hot take (music-best) 141 reach at 11 h with 0 likes - Instagram held it back like Lucia Files #1 (F37),
  cause unknown (no words on the list; two club/party crowd shots, extended_look_12606 and 12735). Change: the 5 Dec batch
  doubles down on real people (4 of 5 are the actors behind Jason and Lucia or Rockstar's own words on the couple; the
  people videos and bonnie-clyde lead every measure); club/party crowd shots are left out until music-best's 24 h read.
  First kill/double-down decisions on 5 Dec (3 runs: jaw-drop, playing it wrong, Rockstar vs fans).
- F53 What GTA 6 players talk about now (web, 4 Dec): Manni L. Perez's Thanksgiving post "almost a decade" bringing Lucia
  to life (Vice, 30 Nov); The Game Awards on 10 Dec (GTA 6 in 8 categories, Perez up for Best Performance vs 007 First
  Light's Bond, Wolverine, Resident Evil Requiem, Saros; Dexerto); Game Informer's "Behind the romance" interview with 4
  Rockstar leads; Rob Nelson wanting Jason and Lucia to land like Red Dead 2's Arthur (GamesRadar). NOT used: fans think
  the two actors are dating (rumour about private lives); a "baby" story twist (story spoiler); a "subversive love" quote
  found only on a pen-name site (no primary source). No reliable 48 h numbers for other channels' GTA 6 Shorts were found.
  Change: all five 5 Dec Shorts come from this list.
- F54 Analytics ran once in 23 h (4 Dec): its 6-hourly schedule fired only at 3 Dec 08:10 UTC, so the run started with
  3 Dec numbers missing; dispatched by hand at 07:12 UTC. Change: the daily run dispatches analytics.yml first and waits
  for it (~2 min) before reading numbers.
- F55 Three catalogue stills show something else in the 9:16 crop (shotframes, 4 Dec): vi_Jason_Duval_04 = a stranger,
  vi_Jason_Duval_08 = Jason with a pistol, vi_Lucia_Caminos_14 = the back of Lucia's head. Descriptions fixed; 08 and 14
  marked avoid. Also extended_look_09026 renders dark in the storyboard (fine as a cover frame at f 0.5).
- F56 The real ceiling is the format, not the topic (4 Dec, owner: "pathetic ... we seem to have gotten worse ... be
  ruthless"). F39-F55 compared videos inside one narrow band (1,000-1,500) and changed topics and titles; nothing
  broke out (0 of 88 past 3,000 reach). The gap to viral GTA 6 Shorts is 10-20x on engagement, not 20 %: viral ones get
  likes of 10-17 % of views and shares of 1-3 %; ours ~1.5 % likes per reach and ~0.16 % shares. What went viral at
  launch: gameplay moments, POV/comedy sketches (top Shorts 26-28M), relatable text memes (a 5 s clip + one line: 15.9M
  views, 204k shares), face-cam reactions. What we make: an AI voice explaining facts over trailer clips every GTA fan
  has already seen. Watching our own videos: captions small, the big logo covers the first 2 s, no line on screen that
  says what the video is about, FACT cards dark, cuts slow. Changes (all from 5 Dec): M1 memes and P1 packaging (below);
  H1 Hinglish stopped; owner asked about a gameplay source (the one thing viral GTA 6 Shorts have that we cannot make).
- M1 meme test (from 5 Dec): 2 of 5 daily Shorts are 7-9 s memes: one relatable line (black on a white box, top) over
  1-3 official clips that show it, music only, a loop; no fact claims. Test 5 Dec: meme-you-pick (14:00 UTC),
  meme-date-lucia (02:00 UTC). Control: the 3 narrated Shorts of the same days. Win = sends per 1,000 reached >= 5
  (narrated median ~1) OR Instagram reach >= 3,000 OR YouTube views >= 2x the day's narrated median, on 2 of the first
  4. Then memes go to 3-4 a day. Kill = all 4 below the narrated median on reach AND sends.
- P1 packaging (from 5 Dec, every narrated Short): `headline` = one short line (3-10 words) in a white box at the top
  for the whole video; the GTA VI logo small above it (no big logo for the first 1.8-2.6 s); captions 88 px (were 72).
  Control: the narrated Shorts 28 Nov - 4 Dec (YouTube median ~1,000, IG reach ~1,100-1,200, skip ~25-30 %). Win = skip
  rate down 5 points or YouTube 10 s hold up 5 points over 6 videos. Kill = worse on both.
- H1 STOPPED (4 Dec): Hinglish reached a quarter to a half of the English Shorts on both platforms (2 Dec 624 reach /
  438 YouTube; 3 Dec 263 / 243; same days' English 1,091-1,688 / 944-1,417). Not worth 1 of 5 slots for 5 more days.
  cal-dost (4 Dec) is the last one; arthur-dil is dropped.

- F57 Real GTA 6 gameplay, free to use (4 Dec, owner: "use their videos for real clips"): YouTube creators publish
  GTA 6 gameplay for reuse (Orbital, Fox, Ftug, "GTA 6 No Copyright Gameplay", PressStartPlay, Jason D PlayZ, Stoic GTA,
  FusionRix; 19 vetted in assets/free/sources.json with their own words). YouTube refuses downloads from GitHub's
  servers, so: (1) a creator's own direct link works on GitHub (Ftug: 8 min in, 88 shots, 23 catalogued as
  free_95zY2c2IKxg_*); (2) the owner's Mac downloads the rest (scripts/mac_fetch_free.sh -> ~/Movies/gta-free), Claude
  puts them in the draft release "free-src", freeclips.yml fetch ingests them. Every Short that uses one credits the
  creator (shorts/free_clips.credit_line); never game audio; never a long stretch re-uploaded. First use: meme
  five-minutes (Lucia trying on sunglasses), 6 Dec 02:00 UTC. Shots can set "x" (0-1) to centre the 9:16 crop.

- F58 Formats vs the viral benchmark (5 Dec, 88 of 93 with 24 h numbers; IG reach / YouTube / sends per 1,000 /
  likes per 1,000). Viral GTA 6 Shorts: likes 100-170 per 1,000, shares 10-30 per 1,000. Our best narrated ever:
  billboard-no1 36 likes, 4.2 sends (3-7x below). 4 Dec batch: couple drama (lucia-using) 1,243 / 1,228 / 0.8 / 11.3;
  Rockstar vs fans (downgrade) 1,177 / 1,000 / 0.0; older-GTA jaw-drop (jimmy-door) 130 at 14 h (Instagram held it back)
  / 1,230 / 0.0; playing it wrong (settings-stop, 5 h) 1,251 / 977 / 1.6, 42.5 % skip (the worst skip of the week, but
  26 saves per 1,000). Hinglish final (cal-dost): 110 reach, 9.9 s watch, 46 % skip, 76 YouTube.
  KILLED for a week (R10 rule + ruthless reset): Rockstar vs fans (2 runs, 0 sends both), playing it wrong (0 and 1.6
  sends, 35-42 % skip), older-GTA jaw-drop (0.8 and 0.0 sends, one held back by Instagram), hot take on music (146
  reach). DOUBLED: real people / real crime behind Jason and Lucia (bonnie-clyde 1,700 reach, the best of bold mode) ->
  6 Dec movie-couples; myth test keeps a 2nd run (lucia-first 1,439 YouTube, the best bold-mode YouTube) ->
  wrong-actress. Narrated slots now hold only: people behind Jason/Lucia, real crime behind them, couple series (E9),
  myth test. Memes and P1 have no numbers yet (first meme 5 Dec 14:00 UTC, first P1 Short 5 Dec 12:00 UTC).
- F59 Instagram held back 3 Reels in 4 days while YouTube treated them normally: music-best 146 reach (YouTube 1,075),
  cal-dost 110 (76), jimmy-door 130 at 14 h (1,230). Earlier: lucia-files-1 (3). Cause unknown (no shared topic or
  word; 2 of 3 used club/party shots, jimmy-door is set at a club door). Change: no club or party crowd shots in Shorts
  until a 4th case shows the cause; the 6 Dec scripts have none.
- F60 What players and viral Shorts do now (web, 5 Dec): top GTA 6 Shorts this week are "dumb NPCs" gameplay clips and
  relatable text memes ("When GTA 6 is more important than your job", "everyone is playing GTA 6 except me"): one line
  over 5-15 s of gameplay. No reliable view or share counts were found for them. News: Rob Nelson told Slate GTA 6
  nearly had three heroes again, then one, then "What if we had a couple? And that was the a-ha moment" (GamesRadar,
  3 Dec); older 2022-leak versions of Jason and Lucia appear as car thieves (BroBible, 30 Nov; NOT used: no footage);
  fans think the two actors are dating (NOT used: private lives). Change: 6 Dec E9 part 2 uses Nelson + Game
  Informer; the 2nd 6 Dec meme is a gamer-life line ("me at 3am after 'just one more mission'") on gameplay.
- F61 Free gameplay library (5 Dec): discover found 140 GTA 6 candidates; 7 new sources added with the uploader's own
  free-to-use words; Fox #20 (Ri94O2FlMGw) has the creator's own direct download link, so GitHub can fetch it (the
  first source since Ftug). The rest need the owner's Mac (scripts/mac_fetch_free.sh). Ftug's shots so far are all one
  shopping trip: the library needs chases, driving, NPC moments and Jason.

- F62 First meme numbers (6 Dec 07:15 UTC; M1 not judged, 2 of 4): meme you-pick (5 Dec 14:00) Instagram reach 118 at
  17 h, 0 sends, 0 likes; YouTube 900 at 17 h. meme five-minutes (gameplay, 6 Dec 02:00) reach 116 at 5 h, 8.6 likes per
  1,000; YouTube 851 at 5 h - the fastest YouTube start of any Short this week (~170 views an hour vs ~70-110 for the
  same day's narrated: manni-decade 1,322 at 19 h, dylan-bro 1,247 at 11 h, just-friends 1,025 at 14 h; median 1,247).
  Viral benchmark (likes 100-170, shares 10-30 per 1,000) not reached; YouTube 2x bar (2,494) not reached yet. So far:
  memes look normal or better on YouTube and get no Instagram push. Change: none until 2 more memes have 24 h numbers
  (date-lucia 6 Dec 14:00, shark 7 Dec 02:00); the 7 Dec batch keeps 2 memes (cop "me vs", one-more gameplay).
- F63 Instagram stopped pushing half our Reels (6 Dec): since 3 Dec 20:00 UTC, 6 of 12 Reels stopped at 114-146 reach
  (music-best 146, cal-dost 114, jimmy-door 131, meme you-pick 118, dylan-bro 139, meme five-minutes 116) while the
  other 6 reached 1,008-1,331 and every one of them got a normal ~850-1,350 on YouTube. Before 3 Dec: 2 such cases in
  ~70 Reels. Checked and ruled out: music track (held and normal Reels share all 6 tracks), slot (held at 14:00, 17:00,
  20:00, 02:00; normal at the same slots), P1 headline (held before and after P1), voice (both memes have no voice).
  A ~120 ceiling looks like "not eligible for recommendation" (only followers, profile and hashtag views). Likely
  causes (untested): Instagram's unoriginal-content rule (clips of trailers everyone has posted, text on top), or an
  account-level flag after repeated posts of the same official footage. Only the owner can see the reason: Instagram
  app -> Settings -> Account Status -> "Content that can't be recommended". Change: every narrated Short keeps original
  voice + our own edit; memes lean on free gameplay shots no one else has posted yet; read the 6-7 Dec Reels before
  moving more slots.
- F64 What players and viral Shorts do now (web, 6 Dec): the top GTA 6 Shorts on viralgta6.com (views per hour) are
  gameplay experiments ("What Happens If You Crouch in a Pool in GTA 6?" 19.6M), comedy skits with family/relatable
  setups ("Bete Ko GTA 6 Wala Tiffin..." 30.7M), "gameplay gone wrong" 21.7M and gameplay-series episodes 6.7-9.7M; no
  likes/shares or upload dates are shown, so no 48 h numbers. Pattern: real gameplay + a "what if / gone wrong" hook in
  the title, no narration explaining facts. News: carving J+L into the Old Goliath tree in Ambrosia "will heavily
  increase your relationship status" (Gfinity, 3 Dec); Rockstar's VP of Animation Mark Tennant on making the couple's
  relationship progress with "investment" (TechRadar, 1 Dec); Lucia's main stunt double Victoria Lee (Complex, 19 Nov);
  Rob Nelson's 33,000 NPCs / 1,000+ buildings (Washington Post via VGTimes; NOT used: numbers, F28); fans think the
  actors are dating (NOT used: private lives); Cal's actor Bobby Moynihan (NOT used: identified by a writer, not
  confirmed). Change: 7 Dec uses the stunt double (12:00), Tennant + the relationship score (E9 part 1, the tree pays
  off on 8 Dec) and a "me vs" police meme; the dads-boat reserve meme is a "gone wrong" gameplay joke.
- F65 Free gameplay library (6 Dec): discover found 209 candidates; 10 new sources added with the uploader's own words
  (GTA 6 No Copyright Gameplay x5 incl. a Jason and Lucia reunion and a robbery mission; Fox #6 and Ftug #8, both
  "Creative Commons"; PressStartPlay part 7; Minko live; Gift Entertainment). None has a direct download link in the
  text we can read, YouTube refuses GitHub's servers, and nothing new is staged in "free-src", so the library stays at
  39 gameplay shots (all Ftug shopping + Fox diving). The fastest way to real Jason/Lucia gameplay is the owner's Mac
  script on the 5 "GTA 6 No Copyright Gameplay" videos.

- F58 What actually breaks out (6 Dec, owner: memes "clearly not working"; "why are videos like these gaining so much
  view"): Kuza's Moves (75k subs, new) - "GTA 6 Gym Bro Is NOT Giving Up" 4.5M views / 94k likes / 1,758 comments in 4
  days; 5 of its last 20 Shorts passed 1M ("Jason Took the Invitation Too Seriously" 4M, "Jason Tried to Cheat on Lucia
  and Got Humbled" 3.8M, "What If Lucia Robs the SAME Bank Again" 2.3M), its weakest 15-30k. Pattern: REAL GAMEPLAY of a
  tiny story (Jason/Lucia does something -> it escalates -> absurd or bad ending), the game's own moments, emoji titles
  (skull/crying), no facts. Ours: meme you-pick 638 views in 6 h vs narrated 1.2k in 8 h - no breakout -> M1 STOPPED.
- G1 gameplay stories (from 7 Dec): narrated (Mark) tiny stories cut from creators' free-to-use gameplay; every line
  says only what the clip shows; headline; 90-110 words; title "<Jason/Lucia> <did X> ... <CAPS word> 💀". First:
  tank-army (7 Dec 07:30 IST), lucia-robbery (7 Dec 19:30 IST). Win = YouTube >= 3x the narrated median in 48 h or IG
  reach >= 3,000; then G1 takes most slots. Footage path: owner's Mac (scripts/mac_fetch_free.sh -> "Phone SSD/gta-free")
  -> Claude stages it -> cuts ranges -> orphan branch `media` (free/free_<vid>_r<start>.mp4; owner approved, 6 Dec) ->
  official_clips.ensure_media() pulls it on any runner. YouTube blocked the Mac after 16 downloads ("confirm you're not a
  bot"); rerun the Mac command after some hours for the others (6 Dec: the script now pauses between videos and stops
  cleanly on that message; story missions download first).
  G1 queue (made in session 6 Dec): tank-army (7 Dec 02:00 UTC), lucia-robbery (moved to 6 Dec 15:00 UTC, YouTube
  18GX9NELcMU), jason-beach-trip (8 Dec 02:00), jason-prison-run (8 Dec 12:00). Staged but not cut yet: NvAj (Jason
  swims a swamp, takes a military truck), c7Oo (Jason & Lucia seaplane mission, with voices), qQ4Q (Lucia rescue),
  ehUA (2-star police chase), 95zY/rlluM/Orbital vertical free roam. Lessons from the 6 Dec dry renders: some sources
  burn the game's subtitles in, with swearing (OeD5 steal scenes) - never use those frames on a cover; check the
  cover crop on a real frame (`x`), the first frames are often a pole or half a face.

- F66 First G1 reads (7 Dec 07:13 UTC; not judged - win bar is 48 h, n=2 of 4). Narrated median YouTube at 24 h
  (5-6 Dec: manni-decade 1,393, just-friends 1,046, dylan-bro 1,682, wrong-actress 1,264, why-couple 1,172,
  movie-couples 1,210) = 1,237, so the G1 bar is 3,711 YouTube in 48 h or 3,000 IG reach.
  - lucia-robbery (6 Dec 15:00, 16 h): IG reach 1,049, skip 38.8 %, watched 10.0 s, 6.7 likes and 0 sends per 1,000;
    YouTube 1,057. Inside the old band, and the worst skip of any non-meme since 3 Dec (narrated P1: 17-28 %).
  - tank-army (7 Dec 02:00, 5 h): IG reach 1,059, skip 27.9 %, watched 22.2 s (the longest watch of any recent Short),
    10.4 likes per 1,000; YouTube only 116 - because the old shark meme (uploaded 6 Dec as private with the same
    02:00 publish time) also went public at 02:00 on YouTube and took 855 views in the same 5 h. A swapped-out upload
    still goes public: the YouTube login cannot unschedule it.
  - Why robbery skipped: its first line explains ("In GTA 6, you meet Lucia in an orange prison jumpsuit") over a
    still-looking cutscene; tank-army opens on Jason doing something ordinary and escalates at once. Kuza's titles and
    first seconds are the action itself.
  Change: (1) every G1 first line = the action + the absurd end in one breath ("Lucia went into a store for one jacket.
  It got out of hand."), never a setup line; (2) never a story-mission cutscene as beat 1; (3) a replaced upload is
  logged and its slot left empty (no double slot); (4) G1 decision moves to the 9 Dec run when 4 G1 have 24-48 h numbers
  (robbery, tank, beach 8 Dec 02:00, prison 8 Dec 12:00); one-jacket (8 Dec 14:00) is G1 #5.
- F67 What breaks out now (web, 7 Dec): a player's two-hero getaway - Lucia rides a bike into a parked truck, the
  player switches to Jason, who shuts the doors and drives off - recreating The Place Beyond the Pines; over 7 million
  views on one X repost (Notebookcheck, 30 Nov). Pattern: BOTH heroes in one clever, planned moment, framed as a movie
  scene. No like/share counts found. We cannot record our own gameplay, so: the next footage asks for the owner's Mac
  should be two-hero mission clips ("GTA 6 No Copyright Gameplay" Jason and Lucia reunion and robbery videos, F65).
- F68 Gameplay footage is the limit (7 Dec): of 102 catalogued free shots, every Jason/Lucia story moment on the media
  branch is now in a script (fIyX 15/17, OeD5 15/15, Rg-Az 11/11, 9FL 11/13). What is left: Ftug's shopping trip
  (used today for one-jacket) and Fox's diving trip (no Jason/Lucia face; the diver is not named). Without new Mac
  downloads, 9 Dec has no new G1 story. New cast facts found for people stories: the in-game credits list Stephen Root
  as Brian, Bobby Moynihan as Cal, Roselyn Sanchez as Mia Caminos, Taryn Manning as Vicki, Michael Jai White as
  Kordell Grant (GosuGamers). Change: 8 Dec uses Root (20:00) and Moynihan (02:00); Sanchez, Manning and White are the
  next people stories (official stills of Vicki exist; check the others before writing).

- F69 G1 read (8 Dec 07:20 UTC; 3 of 4 with numbers, verdict on the 9 Dec run). Narrated median YouTube at 24 h
  (6-7 Dec: wrong-actress 1,333, why-couple 1,194, movie-couples 1,633, stunt-double 1,049, love-score 891,
  jason-house 1,205) = ~1,200, so the bar stays ~3,600 YouTube in 48 h or 3,000 IG reach.
  - lucia-robbery (~40 h): IG reach 1,056, skip 38.9 %, watched 9.9 s, 6.6 likes and 0 sends per 1,000; YouTube 1,136.
  - tank-army (~29 h): IG reach 1,071, skip 28.1 %, watched 22.0 s, 10.3 likes, 0 sends; YouTube 539 (shark clash, F66).
  - jason-beach-trip (~5 h): IG reach 628, skip 30.1 %, watched 11.5 s, 3.2 likes, 0 sends; YouTube 443.
  - All three inside the old band (YouTube 0.4-0.95x narrated, IG ~1,050). Viral GTA 6 Shorts: 100-170 likes and
    10-30 shares per 1,000; G1 so far 3-10 likes, 0 sends. The format change alone did not break the wall.
  What differs from Kuza's Moves (and the launch-week top 10, F70): (1) theirs carry the game's own audio - NPCs
  talking back, the gym bro grunting, the old man calling Jason "a terrible person"; ours are muted (free footage rule)
  with a narrator retelling what you can already see; (2) theirs are one situation with one trait ("NOT giving up",
  "took the invitation too seriously"), ours are a chain of 10-15 cuts; (3) theirs end on a punchline moment, ours on
  a question to the viewer; (4) theirs run 15-25 s, ours 33-35 s.
  Changes for the next G1 (9 Dec): (a) one trait per video in the title and first line ("Jason keeps getting wasted"),
  (b) the hook moment inside 5 s (the shark is beat 3, ~6 s), (c) NPC lines shown as the game's own subtitles where
  the cut has them (the dive story uses Kenton's subtitled lines word for word), (d) the dive story ends on a person
  walking in (E9 part 1 cliffhanger) instead of a quiz, (e) the fail cut tests a compilation (three disasters, three
  Wasted screens). Still untested and blocked by the muted-footage rule: game audio (NPC voices) - ask the owner only
  if G1 stays in band after 9 Dec.
- F70 What breaks out (web, launch-week top 10 GTA 6 TikToks, TikFuel 21 Nov): 17.5M (an in-game influencer vlogging
  about ducks while a python waits in the grass; 23 s; 11 % likes, 1.9 % shares), 15.9M (5 s text meme), 14.9M (face cam:
  Jason finds a full airport security checkpoint), 9.0M (19 s: Jason takes an old man's pink scooter and the man calls
  him a terrible person; 24 % likes, 5 % shares), 5.7M (15 s Lucia selfie poses to a song). Pattern: 5 of the top 10
  hinge on an NPC reacting in the game's own voice, all are one moment, most are under 25 s. Steal: one moment, the
  reaction is the payoff, under 25 s. No newer (48 h) list was found.
- F71 Footage (8 Dec): Fox #20 is the Island Dreams mission, which Alucare's walkthrough says is played as Jason, so its
  diver is Jason; 8 new shots catalogued (Kenton's dive shop, Sir Todd Bancroft walking in, the Trinidad flag). Used:
  jason-dive (G1 + E9 part 1) and kenton-montano. Left for part 2 (10 Dec 17:00): Sir Todd's lines ("I swam two wrecks
  this week that were allegedly unexplored", "Not me. I am Sir Todd Bancroft", "I always find something", "You guys
  are so screwed", "Now I will find proof") - avoid 297-301 s (a swear word in the subtitle). After part 2 the media
  branch has no new Jason/Lucia story; the fail cut reuses old cuts. New Mac downloads are the one thing that limits
  growth.
- F72 New cast facts (8 Dec, checked): Roselyn Sanchez = Mia Caminos, Lucia's mother (VGC cast list, GTA Wiki; Rush
  Hour 2, Devious Maids per IMDb); Machel Montano = Kenton Rees (Ayther, Shacknews, VGC); Manny Perez = Raul Bautista
  (GoLocalProv, VGC); Krissy Celess = Roxy and Hood Brat = Bae-Luxe of the Real Dimez (HotNewHipHop) - not used yet (no
  clips of them, stills only). Kia Shine as Boobie is his own guess, not confirmed - never say it.

- F73 Footage (8 Dec, session): the owner's Mac finished the downloads (39 of 41 sources; 2 age-restricted ones dropped:
  they need a login, which we never use). All 39 were staged here and 15 story cuts pushed to the media branch (866 MB),
  with 90 shots catalogued. New Jason/Lucia moments ready for G1: Lucia's first robbery after the Taco Bomb drive-thru
  refuses her dirt bike (UpQ, the game's message on screen), Jason drives his SUV into the sea and swims to a boat
  (8HmN r0120), three-on-one beach fight (8HmN r0215), Jason fights a police officer and takes the police car (BrUk r0055;
  the officer is a woman: frame it neutrally or skip), Jason & Lucia at home - kitchen chat with her lines as subtitles,
  floorboard stash (UUAH r0008/r0145), Jason's pickup flies off a broken bridge then he steals an ATV (D6Kj), an alligator
  grabs Jason, he shoots it, and the game warns 'Extremely violent behavior will contribute toward a psycho criminal
  profile' (KGPh r0300), Jason finds a plane in an abandoned hangar (yQkb r0172) and another flight that ends Wasted in
  the sea (2od0N r0255), Jason knocks out a worker and takes an electric car (YUUq), Lucia sneaks into a scrapyard and
  steals a jeep (Zd2f). Burned-in swearing subtitles are blurred in the cuts (8HmN r0215, BrUk r0055). Not cut yet (raw
  files only in the 8 Dec session's workspace): cmbyet (Lucia's prologue cutscenes with voices), 9vjX (Chapter 1 boat
  cutscene; swearing subtitles at the end), e6in (impound lot), Urq3 (Ammu-Nation), TNGv, qJBh, 5C1f, v2UD, 6CKx (repeats
  the fIyX prison run). Scheduled from it: lucia-drive-thru (10 Dec 12:00), jason-car-sea (10 Dec 14:00, E9 part 1),
  jason-island-fight (11 Dec 14:00, part 2). Next G1 ideas: alligator (one moment + the game's own warning), bridge jump,
  hangar plane. Lesson from 3 dry renders: an in-game message in a screen corner is cropped out of 9:16 - show it as a
  FACT card with the game's exact words.

- F74 G1 verdict (9 Dec 07:20 UTC; 5 G1 with 17-64 h numbers). Bar: YouTube >= 3x the narrated median (~1,200 -> 3,600)
  in 48 h or IG reach >= 3,000. Result: LOST, all five inside the old band.
  - YouTube now: robbery 1,172 (64 h), tank 859 (53 h; shark clash), beach 977 (29 h), prison 1,001 (19 h), one-jacket
    1,395 (17 h, the best G1). IG reach: 1,056 / 1,071 / 675 / 1,054 / 121 (one-jacket held by Instagram).
  - YouTube stayed %: G1 24-42 % vs narrated people stories 57-67 % (wrong-actress 64.7, movie-couples 67.0, why-couple
    56.8). Viewers swipe G1 away more on YouTube. Likes 3-10 per 1,000, 0 sends (viral: 100-170 likes, 10-30 shares).
  - Same days, narrated people stories: YouTube 1,049-1,633, IG 1,100-1,324. The best engagement of the week is a
    narrated utility story: love-tree (E9 part 2) 30.7 likes, 38.3 saves and 7.7 sends per 1,000 reached at ~14 h, all
    three our best ever.
  - What still differs from Kuza's Moves (F69): game audio (theirs have NPC voices; ours are muted by the free-footage
    rule) and their creator's own fresh footage of one funny situation. Our G1s are retellings of other people's
    walkthrough footage.
  Decision: G1 stays at the 2-a-day minimum (not 3-5). The next G1s are only single moments with the game's own words
  (subtitles or messages) as the payoff, 70-85 words (~25 s): sir-todd (10 Dec 17:00) and the queued drive-thru, car-sea,
  island-fight. The narrated people stories keep 3 slots a day. Saves and sends come from useful, surprising facts about
  Jason and Lucia (love-tree), so narrated topics lean that way. The 9 Dec G1s (wasted = fail compilation, dive = E9
  cliffhanger) are read on the 10 Dec run; if both stay in band, G1 drops to 1 a day.
- F75 What breaks out (web, 9 Dec): Jason's solo stealth raid through a military hangar in a Ghost (Call of Duty) outfit,
  one quiet continuous sequence, passed 31 million views on X in a few days (VGTimes, 1 Dec; no like/share counts). A
  narrated Facebook video listing Jason's chores for Lucia (flowers, a necklace, groceries, a haircut, fixing the house),
  with the joke that men try harder for a game girlfriend; a related TikTok by Dallas Dwyer passed 838,000 views (IBTimes,
  23 Nov). Pattern: one competent or relatable moment framed as a joke about real life. Steal: the relatable couple
  angle for narrated Jason/Lucia stories; the hangar footage we hold (yQkb r0172) is a candidate one-moment G1.
- F76 Footage (9 Dec): 15 more Fox cutscene shots described (Sir Todd's visit, 321-440 s); the shirtless man in a cap and
  sunglasses in that cutscene is Jason. 404 s and up has a swearing subtitle (04150: avoid). The UUAH home cuts show Jason
  in boxers and the couple in bed, mostly from behind and dim: not used (Instagram suppression risk, no faces).
- F77 G1 second read (10 Dec 07:20 UTC). The two 9 Dec G1s also stayed in the old band: wasted (fail compilation,
  ~41 h) IG reach 1,266, skip 17.1 % (our lowest ever), 14.8 s watched, 6.3 likes and 0 sends per 1,000; YouTube 926.
  dive (E9 part 1 cliffhanger, ~38 h) IG reach 1,083, skip 33.2 %; YouTube 1,041. So 7 of 7 G1 are inside ~900-1,400.
  Same days, narrated people stories: Lucia's mom (Roselyn Sanchez, famous name) YouTube 1,767 at ~43 h, our best this
  week; Kenton (Machel Montano, little known outside Trinidad) 661 at ~35 h. Famous names beat obscure ones ~2.7x.
  Decision: G1 stays at the 2-a-day minimum (owner's mix), single moments only (gator, 12 Dec 02:00); the 3 narrated
  slots go to famous names tied to Jason and Lucia (Michael Jai White, Jeremy Irons/Keith Richards) and to big
  Jason/Lucia story facts (their secret son, 11 Dec 12:00). Obscure cast members are dropped as topics.
  - Instagram held 5 of the last 10 Reels at ~110-150 reach (one-jacket, boss-root, cal, mom, raul) while their skip
    rates were normal (18-23 %), so it is not the video. Account reach 6,082 (6 Dec) -> 2,538 (8 Dec) -> 3,690 (9 Dec);
    followers stuck at 20. Watch on the 11 Dec run: if 3 or more of the 10 Dec Reels are held again, test posting only
    3 Reels a day on Instagram (YouTube keeps 5) for 3 days.
- F78 What breaks out (web, 10 Dec): no new 48-hour GTA 6 breakout was reported. The biggest recent relatable video:
  @fope.og's TikTok listing Lucia's requests to Jason (haircut, groceries, necklace, flowers, a fixed car) asking if real
  relationships work like that: 3.2M views and 443,300 likes (13.9 % likes, inside the viral band) in about a day
  (Daily Dot, 20 Nov). The Mandy NPC clips went viral on Reddit as a thirst trap (Kotaku, 24 Nov): not usable (our
  no-sexual-topics limit). Steal: one surprising relationship fact about Jason and Lucia, told as real life ("Jason has
  a secret son" uses it on 11 Dec 12:00).
- F79 Bug found in today's safety pass: the daily shot sync bans any shot whose description contains "meth", and
  "I always find something" contains it. Sir Todd's shelf shot was banned after its script was checked, and the render
  silently swapped in a night motorbike ride under "Then he went through the shelves". Fixed: whole-word match
  (official_clips.py), the shot un-banned, sir-todd remade before upload (no extra quota) and approved. Lesson: a
  swapped shot only shows on match.jpg, so every match.jpg stays a required look before approving.

- F80 G1 third read + decisions due today (11 Dec 07:25 UTC). 10 G1 now, all inside the old band. New: drive-thru
  (~19 h) IG reach 1,195 / YouTube 1,119; car-sea (~17 h) IG 271 (held) / YouTube 1,402, the best G1 on YouTube so far;
  sir-todd (~14 h) IG 1,008 / YouTube 943. Narrated same day: jason-quiet (Rockstar's own words on Jason) IG 1,198 /
  YouTube 1,658 at ~11 h, the best of the day. G1 stays at 2 a day, single moments where the game's own words are the
  joke (gator, bridge-jump, flying-tip).
  - P1 decided: WIN -> rule R12. Narrated YouTube "stayed" median ~62 % on 12 P1 videos (5-10 Dec) vs ~51 % on the 6
    narrated before (30 Nov-1 Dec); Instagram skip median ~22.7 % vs 25-30 %. Both past the bar (5 points).
  - E9 decided: ENDS as a daily rule. Subscribers gained 5-8 Dec: 13 (6 lost) vs 1-4 Dec: 11 (1 lost); Instagram
    followers 20 since 8 Dec. Part 2 vs part 1 on YouTube: love-tree 1,321 vs 1,011, why-couple 1,202 vs 1,065, sir-todd
    943 vs 1,066: a small lift at best, no follows. Two-part stories only when the footage has two parts.
  - Instagram held 1-2 of the 10 Dec Reels (car-sea 271; real-dimez 110 at 5 h): under the 3-held bar, so all 5 Reels
    keep going.
  - Web (11 Dec): no new 48-hour GTA 6 breakout with numbers. The trend of the week is "im not leaving chapter 3"
    (Polygon via Cut.pro, 10 Dec): players refuse to advance the story; trackers say ~90 % had not finished chapter 4
    on 3 Dec (IBTimes, 174,208 profiles); one player spent 15-18 h before picking Lucia up from prison (Everything
    Edinburgh). Earlier TikTok "is dating Lucia cheating" videos passed 5M each (Kotaku, Sep). Pattern to steal: a
    relatable real-life habit told through Jason/Lucia (used: jason-fishing, 12 Dec 17:00).
- F81 Approval bug (11 Dec, this run): the 5 approvals sent without "publish_at" went to the old fallback slots
  (secret-son 11 Dec 13:30, island-fight 12 Dec 02:00, kordell 12 Dec 13:30, radio 13 Dec 02:00, gator 13 Dec 13:30)
  instead of 12:00/14:00/17:00/20:00/02:00. Same cause as F50; YouTube refused "reschedule" again (403, the login has
  only the upload scope) and there is no upload quota for re-uploads. Fixed in code: an approve without publish_at now
  uses the slot planned in the topic's notes. The 12 Dec plan was moved around the shifted videos (denzel 12:00,
  fishing 17:00, little-sam 20:00, bridge-jump 23:00) and hangar-plane went to 13 Dec as flying-tip (14:00).
  Footage: 2od0N (GTA6SHORTS) holds a full plane story (hangar, take-off, airport, the game's "fly lower" tip, the sea,
  Wasted, a bench) that footage_left.py did not count (few shots say "Jason"). footage_left.py = 5 cuts left -> LOW.
- F82 Fourth read (12 Dec 07:25 UTC). G1: 12 videos, all inside the old band. Best G1 on YouTube now car-sea 1,540 and
  one-jacket 1,455; prison-run 1,028, drive-thru 1,149, rival 1,021. Narrated famous people keep winning on YouTube:
  jason-quiet 2,462 (best of the week), Lucia's mom 2,393, real-dimez 1,562; secret-son 1,147 at ~18 h. So the mix
  stays: G1 at the 2-a-day minimum (single moments, two-part only when one video holds both parts: jason-quad is part 2
  of bridge-jump), narrated slots to famous real people tied to Jason and Lucia.
  - Instagram holds got worse: real-dimez 112, secret-son 115, island-fight 128 = 3 Reels in a row at ~115 reach (skip
    29-39 %, above the ~22 % median, so the opening may be part of it); account reach 11 Dec 1,019 (3,880 on 10 Dec). YouTube is not affected (same videos
    1,147-1,562). Bar from F77 met -> TEST I1 (12-15 Dec): Instagram gets 3 Reels a day, YouTube keeps 5. Held from
    Instagram: kordell + little-sam (12 Dec), radio-stars + gator (13 Dec); the 13 Dec run also holds flying-tip.
    Win = median Instagram reach of the 3 Reels >= 1,000 with at most 1 held per day; else back to 5.
  - YouTube channel: 5,300-7,900 views a day, 0-6 subscribers a day (101 total); Instagram 21 followers.
  - Web (12 Dec): no 48-hour GTA 6 Short/TikTok with published numbers. The GTA 6 story of the week is The Game Awards
    (10 Dec): GOTY plus Best Performance for Manni L. Perez, whose unplanned speech ("I'm gonna wing it ... Sorry,
    Rockstar ... Not just systems, not just AI, but people") was clipped and shared as a viral moment (The Big Lead,
    PC Gamer); Jason's actor Dylan Rourke was never nominated (Geeks + Gamers). Also r/GirlsGTA passed 450,000 members
    in ~3 weeks, mostly Lucia outfits (GTA BOOM, Altchar). Steal: a real person + one quotable line, said in their own
    words (perez-wins 13 Dec 12:00) and the fan-side twist (jason-snub 14 Dec 02:00); a relatable Lucia community
    story (girls-gta 13 Dec 17:00).

- F83 Fifth read (13 Dec 07:40 UTC). Test I1 day 1 (12 Dec, 3 Reels on Instagram): denzel reach 1,155, fishing 1,127,
  bridge-jump 1,093 = median 1,127 with 0 held (the bar: >= 1,000, at most 1 held). Account reach 3,612 on 12 Dec vs
  1,036 on 11 Dec (5 Reels, 3 held). One day is not a verdict (n = 3): I1 continues to 15 Dec; 13 Dec posts perez,
  girls-gta, quad (radio-stars, gator, flying-tip held off Instagram); 14 Dec must also hold 2 of its 5 (see AWAY_LOG).
  - Relatable "players do X" topics get liked: fishing 36.4 likes per 1,000 reached (best this week; love-tree 30.1;
    the other 12 Dec videos 0.9-12.1) and 22.8 s watched. Change: 14 Dec 17:00 is a second relatable players story
    (the "Lucia theory": players say strangers treat Lucia worse; 1.8M-view TikTok), with a side-taking last line.
  - G1: 14 videos, all still inside the old band (bridge-jump IG 1,093 / YouTube 1,037 at ~8 h). Narrated famous people
    stay ahead on YouTube (little-sam 1,354, kordell 1,181 at ~11-18 h). G1 stays at the 2-a-day minimum.
  - YouTube channel 10 Dec: 7,798 views, +6 subscribers (channel ~102-104 total). Instagram 21 followers.
  - Web (13 Dec): no 48-hour GTA 6 Short with published numbers. Biggest GTA 6 stories of the last 48 h are real people:
    Lucia's actress reportedly filming a Travis Scott music video for his GTA 6 album song (TMZ, 9 Dec; Beebom), fans'
    theory that Jason's and Lucia's actors are dating after their Game Awards moments (The Tab 11 Dec; Dexerto), and
    the "Lucia theory" TikTok (BuzzFeed, 9 Dec: 1.8M views, top comment 8,604 likes). GTA 6's 8 Game Awards wins is
    news/records (our worst type, F41): not used. Steal: a real person + one moment fans are arguing about, told with
    both sides and "pick a side" (all three used for 14 Dec).
  - Footage: the Ftug scrapyard cut (Zd2fl) is unusable for a story: its phone call has a drug joke and an ethnic remark
    on screen (56-88 s, marked avoid), and most shots are from behind. The EV cut's old description was wrong (Jason
    never drives the car off; he sits in it, gets out and walks away) and the cop cut hides a pistol at 32 s: both
    re-described from frames, 23 new shots. footage_left.py after tomorrow's scripts: see AWAY_LOG.

- F84 Sixth read (14 Dec 07:25 UTC). Test I1 day 2 FAILED: the 13 Dec Reels perez 119 and quad 123 were held (girls-gta
  1,103) = median 123 with 2 held (bar: >= 1,000, at most 1 held). Day 1 passed (median 1,127, 0 held). Account reach
  13 Dec 2,609 (12 Dec 3,618; 11 Dec 1,036). The held Reels again had the highest skip: perez 34.2 %, quad 31.4 % vs
  girls 26 % and 14 Dec snub 24.1 % (reach 1,155 at ~5 h). Pattern across 7 held Reels since 10 Dec: skip 29-39 %, every
  passed Reel 19-27 %. So the hold follows the first viewers' skip, not the count of Reels. Change: every opening now
  names the surprise in the first 3 words on a bright face (tomorrow: "When Jason and Lucia...", "Jason rode out...",
  "Jason and Lucia's actors...", "Jason and Lucia just got pardoned..."); the I1 call is due on the 15 Dec run (day 3 =
  14 Dec: travis, theory, dating on Instagram; cop-call and ev held off).
  - G1 now 17 videos, all inside the old band; gator (13:30 slot) YouTube 608, flying-tip 1,288, quad 895. Narrated
    real people lead YouTube again: jason-quiet 2,548, girls-gta 1,501, perez 1,368. Footage is
    out (footage_left.py = 2, both unusable: Zd2fl has a drug joke/ethnic remark on screen and mostly rear crouch
    shots; yQkb is used tomorrow). Decision: G1 drops to 1 on 15 Dec, 0 after until new footage; the freed slots go to
    real-people stories (R11), which beat G1 on YouTube this week (YouTube now, median 1,299 on 10 real-people videos vs 1,135 on 8 G1, 10-13 Dec).
  - Web (14 Dec): the biggest GTA 6 Shorts on viralgta6.com are tests and challenges: "What Happens If You Crouch in a
    Pool in GTA 6?" 20M, "GTA 6 Without Breaking Any Laws!" (MrBeast Gaming) 33M, "Robbing A Bank With Just Brews"
    20.8M. Pattern to steal: one clear test of the game's rules on real gameplay, answer at the end. We have no footage of
    such tests; ask for "what happens if" clips in the next footage batch. Also used: Lana Del Rey's husband as the swamp
    weatherman (WAFB), the actors' UTA signing (Variety), Miami's "Grand Theft Lechon" pig pardon (WUSF/WLRN), the
    Florida Joker in the credits (PC Gamer).
  - YouTube channel 105 subscribers (102 on 13 Dec); 10 Dec 7,798 views. Instagram 21 followers. Cost 24 h $0.26.

- F85 Seventh read (15 Dec 07:15 UTC). Best first day ever on YouTube: jason-snub ("GTA 6's Jason Actor Was LEFT OUT at the
  Game Awards") 2,907 views in ~24 h (median narrated ~1,300), 25.4 s watched on Instagram (reach 1,171). With dylan-bro
  3,069 and jason-quiet 2,554 that makes 3 of our top 6 GTA Shorts about Dylan Rourke / quiet Jason. Change: 2 of the 5
  Shorts on 16 Dec are Rourke stories (his wordless reply to Perez's award at 12:00; the wrong-Jason myth at 02:00, the
  slot snub won in). Expected: at least one >= 2,500 in 24 h; if both are under 1,500 the topic is worn out.
  - Test I1 (3 Reels a day on Instagram) LOST: day 3 (14 Dec) travis 604, theory 1,039, dating 119 (held) = median 604
    with 1 held; day 2 median 123; only day 1 passed. Over the 3 days 3 of 9 Reels were held. Back to 5 Reels a day from 15 Dec. The
    skip explanation (F84) is weaker too: dating was held with a 26 % skip and travis stopped at 604 with 19 %.
    Nothing we control explains the holds yet; YouTube treats the same videos normally (dating 1,048 at 5 h).
  - G1: 19 videos, none out of the old band; the last two are the weakest (cop-call 338 at 17 h, ev 187 at 11 h; also
    the two 14 Dec videos kept off Instagram). 0 G1 on 16 Dec: no fresh cut, and it loses to people stories.
  - P1 stays (R12). E9 stays closed (F80): followers 110 YouTube (+4 in a day), Instagram 21.
  - Picture check: a still whose face sits in the top fifth loses its eyes behind the headline box. Stills with the face
    below the box: vi_Jason_Duval_10, vi_Lucia_Caminos_10, vi_Jason_Duval_15. Headless in the 9:16 crop:
    vi_Jason_Duval_04 and vi_Jason_Duval_09 (both were in actors-uta: remade before upload, voice reused, $0). Fixed for good: stills
    with a high face now carry "drop" in catalogue.json (the picture moves down, blurred strip behind the headline), and
    headlines are one line (at most ~24 characters). Dry renders of 16 Dec show the faces clear.
  - Web (15 Dec): viralgta6.com (copy of 14 Dec; no length or date given): MrBeast Gaming "GTA 6 Without Breaking Any
    Laws!" 63.4M (33M a day earlier), "I did not expect things to escalate so quickly..." 14.5M, "Lucia's Perfect Revenge
    on Mandy in GTA 6" 11.1M, "Never Revive the Furry in GTA 6" 9.6M. Pattern: two named characters and one act of revenge or a
    warning ("never do X"), on real gameplay. No 48-hour numbers published. For the next footage batch: ask for clips with
    Mandy, Cal and Brian, and "what happens if you ..." clips. Used now without footage: conflict titles between two
    named people (Rourke/Lucia, Jessica Jones/Lucia, the fake couple).

- F86 Eighth read (16 Dec 07:17 UTC). Instagram holds depend on the slot: since 8 Dec, 6 of 8 Reels posted at 02:00 UTC
  stopped under 300 reach (median 124), against 1 of 7 at 17:00 (median 1,064), 3 of 7 at 12:00, 2 of 4 at 14:00 and 2 of 5
  at 20:00. All since 20 Nov: 02:00 7 of 26, 17:00 2 of 25. YouTube shows no such gap (24 h median at 02:00: 1,136). Small
  samples and different topics, so a lead, not proof. Change: from 17 Dec the strongest people story goes to 17:00 and the weakest for
  Instagram to 02:00. Win if the 17:00 Reels stay at most 1 in 5 held by 22 Dec; if 02:00 is still mostly held then, post
  that Reel at another hour than YouTube.
  - 15 Dec (first day back at 5 Reels): lana 121, uta 127 and joker 124 held; hangar 1,084 and pigs 1,046 passed. 3 of 5 held.
    uta had a 19.5 % skip, so the skip rate does not explain holds (F84 stays weak).
  - G1 vs narrated, YouTube first 24 h, 12-15 Dec: G1 median 896 (8 videos: 252-1,304), narrated median 1,209 (12 videos:
    931-2,907). 20 G1 in all, none broke out. hangar was the best G1 on Instagram in a week (1,084, 10 saves per 1,000).
    0 G1 on 17 Dec: no fresh footage.
  - jason-snub now 2,982 on YouTube. Its sequel (both leads on the BAFTA longlist) runs 17 Dec at 17:00. The two Rourke
    stories of 16 Dec (F85 test) are made but held (auto-publish ended 15 Dec), so that test is not read yet.
  - P1 stays (R12), E9 stays closed. Subscribers 114 on YouTube (+4 in a day), 21 on Instagram (no change).
  - Web (viralgta6.com, copy of 15 Dec, ranked by views per hour; no length, likes or dates): MrBeast Gaming "GTA 6 Without
    Breaking Any Laws!" 64.6M, "Jason Is Merciless" 16.1M, "I did not expect things to escalate so quickly..." 14.5M,
    "Special gift for the police station" 13.7M, "Lucia's Perfect Revenge on Mandy" 11.5M, "Never Revive the Furry" 11.4M.
    Pattern: a verdict on one named character, or a promise that something escalates. No 48-hour numbers published.
    Used now: two-person conflict (Jason vs Lucia for one award; Jason confessing to Lucia).
  - Pictures: an opening clip can hide the eyes behind the headline box too (trailer_2_00882 and extended_look_11609, both
    in 16 Dec videos, both replaced before upload). Clips have no "drop", so openings must use clips with a low face.

- F87 Ninth read (17 Dec 07:15 UTC). No new videos since 16 Dec 02:00 UTC (held for the owner's yes), so no test moved. Last
  five at 24 h (YouTube / Instagram reach): lana 1,153 / 121, hangar (G1) 1,151 / 1,085, uta 1,176 / 127, pigs 1,121 / 1,050,
  joker 1,113 / 124. All in the old band; 3 of 5 Reels held.
  - A day without posts: Instagram reach fell to 88 on 16 Dec (2,831 on 15 Dec). Old Reels bring almost nothing by themselves.
  - G1 vs narrated, YouTube first 24 h, 13 Dec 12:00 - 16 Dec 02:00 UTC: G1 median 852 (6 videos), narrated 1,209 (10).
  - jason-snub is now 3,142 on YouTube, our best GTA Short there. The others of 14-16 Dec sit at 1,113-1,434 in 24 h. The
    two Rourke tests (F85) and the 17:00 slot test (F86) wait for publishing; move the F86 read from 22 to 25 Dec.
  - P1 stays (R12), E9 stays closed. Subscribers 114 (no change), Instagram 21 (no change).
  - Web (viralgta6.com, copy of 17 Dec 03:41 UTC, ranked by the site; no likes, length or dates): "Jason Is Merciless" 17.2M (16.1M
    in the 15 Dec copy), "Special gift for the police station" 13.8M, "Never Revive the Furry" 11.9M, "Lucia's Perfect Revenge on
    Mandy" 11.7M, "I Called In SICK For GTA 6" 11.1M, "They Kept This 18 Year Old Meme ALIVE in GTA 6?!" 11M, "GTA 6's Most
    Disturbing Island" 7.8M. New to us: one place or old joke with a verdict ("most disturbing", "still alive"). virlo.ai says
    GTA 6 talk is cooling (its leading topic 7K views an hour on 15 Dec, against a 462K peak on 18 Nov).
    Change for the next scripts: one in five is a verdict on one named person or place we can show.
  - Time words cost us: "last week" (the 10 Dec awards) in lucia-marvel and lucia-regular goes stale after 20 Dec if they
    wait. Change: new scripts give the date or the event, never "last week".

- F88 Tenth read (18 Dec 07:15 UTC). Still nothing published since 16 Dec 02:00 UTC: 10 finished videos wait for the owner's
  yes. No test moved. Instagram reach 89 (16 Dec) and 110 (17 Dec), down from 2,831 on 15 Dec: on this account reach comes
  only from new Reels. YouTube channel views by day stay at ~7,000 (back catalogue), subscribers +4 on 15 Dec, then flat.
  - Change for the next videos: when publishing restarts, the two "last week" videos (lucia-marvel, lucia-regular) go first
    (stale after ~20 Dec); then the rest in their planned order. No new scripts until the 10 are cleared.
  - Web, last 48 h: the GTA 6 Shorts in the news are AI-made fake "gameplay leaks" (NME, digit.in) - not usable (true claims
    only). No real new format with numbers found.
- F89 Eleventh read (19 Dec 07:15 UTC). Day 4 with nothing published; the 10 finished videos still wait for the owner's yes.
  Instagram reach 116 (17 Dec), 73 (18 Dec); 2,831 on 15 Dec. YouTube's newest daily row (16 Dec, may still fill in) shows
  1,243 channel views vs ~7,000 a day on 13-15 Dec: the back catalogue alone does not hold views. Followers 21, flat.
  - Change for the next videos: from 21 Dec the "last week" lines in lucia-marvel and lucia-regular are false. If publishing
    restarts after 20 Dec, change them to "on 10 December" and remake the voice (same media, ~$0.05 each) before approving.
  - Web, last 48 h: no new real GTA 6 Short format with numbers; the viral clips are still AI-made fake gameplay (not usable).

- F90 Twelfth read (20 Dec 07:20 UTC). Day 5 with nothing published; the 10 finished videos still wait for the owner's yes.
  First full YouTube day with no new Short (17 Dec): 421 channel views, 0 subscribers, 0 shares, vs 6,961-8,147 a day on
  12-15 Dec. So ~94 % of our daily views come from new uploads; the back catalogue holds only ~400 a day. Instagram reach 40
  (19 Dec), 2,831 on 15 Dec; followers 22 (+1).
  - Change for the next videos: every day without a new Short costs ~6,500 YouTube views. When publishing restarts, use all
    ~6 uploads a day until the 10 are cleared. F89 still applies (fix the "last week" lines from 21 Dec).
  - Web, last 48 h: no new real GTA 6 Short format with numbers; the reported viral clips are still AI-made fakes (not usable).
- F91 Thirteenth read (21 Dec 07:20 UTC). Day 6 with nothing published; the 10 finished videos still wait for the owner's yes.
  YouTube channel views by day: 1,240 (16 Dec), 421 (17 Dec), 239 (18 Dec), vs 6,961-8,147 on 12-15 Dec; 0 subscribers and
  0 shares since 15 Dec. Instagram reach 43 (19 Dec), 44 (20 Dec); followers 22. The back catalogue is decaying toward zero.
  - Change for the next videos: lucia-marvel and lucia-regular say "last week" about 10 Dec, which is now false. Do not
    approve them as they are; fix the line to "on 10 December" and remake the voice first (F89). The other 8 can go as they are.
  - Web, last 48 h: still no new real GTA 6 Short format with numbers; the viral clips in the news are AI-made fake gameplay.
- F92 Fourteenth read (22 Dec 07:20 UTC). Day 7 with nothing published; the 10 finished videos still wait for the owner's yes.
  YouTube channel views by day: 1,240 (16 Dec), 413 (17 Dec), 239 (18 Dec), 162 (19 Dec), vs ~7,000 on 12-15 Dec; 1 subscriber
  gained and 1 lost on 19 Dec. Instagram reach 50 (20 Dec), 49 (21 Dec); followers 22; 0 interactions. The catalogue now
  gives ~2 % of a normal publishing day.
  - Change for the next videos: none until publishing restarts. F89/F91 stand: fix lucia-marvel and lucia-regular
    ("last week" -> "on 10 December", new voice) before approving them; the other 8 go as they are, ~6 uploads a day.
  - Web, last 48 h: no new real GTA 6 Short format with numbers; the reported viral clips are still AI-made fakes.

## Long-form
- "Who Is Lucia?" (8:10, public 29 Nov 15:30 UTC): 23 YouTube views at ~14 h, 0 likes, 0 comments; no retention
  data yet. Shorts viewers are not clicking through to long videos on their own. Change: from 1 Dec, 2 Shorts a day
  after a long video are cuts that name it in the last lines (Lucia Files #3 and Lucia's actress, 1 Dec). Read the
  long video's views on the Friday run (4 Dec): if the cuts did not lift it, pin a comment link and add it to the
  Shorts' related-video link.

- 4 Dec (Friday read): "Who Is Lucia?" 252 YouTube views at 4.7 days, 37 % of the video watched on average (3:02 of
  8:10), 3 likes, 0 subscribers. 139 views came from subscribers' feeds, 24 from related videos. The two Shorts cuts on
  1 Dec did not lift it (174 on 2 Dec -> 252). Pinning a comment link and the Shorts related-video link cannot be set
  through the YouTube API, so they stay undone. Changes for the next long videos: (1) a person topic from the Shorts that
  win (the actors behind Jason and Lucia; Rockstar's own words on the couple), (2) the first 30 s must hold: retention
  fell to 70 % by 3 % of the video, (3) the long video is named in the Shorts' descriptions with its link, not only in
  their last line. old-gta-secrets-v2 confirmed scheduled for Sat 6 Dec 15:30 UTC (https://youtu.be/VcBEC-8DgnM).

- 1 Dec: "Who Is Lucia?" 119 YouTube views at ~36 h, 1 like, 0 comments; no retention data yet (YouTube Analytics
  lag). Its first two Shorts cuts go out today, so the Friday run reads the lift. Change for video 2: the topic with
  our best send numbers (older-GTA secrets, F41) instead of a character profile; a shouting number title ("Rockstar HID
  20 Old GTA Secrets Inside GTA 6") instead of a plain question; a cold open on the most surprising visual (Michael's
  boat + Los Santos GPS); 3-4 thumbnails compared before publishing. Public Wed 2 Dec 15:30 UTC.

- 8 Dec (Tuesday read): "Who Is Lucia?" 267 YouTube views in 9 days (201 from subscriber feeds, 28 related, 4 search);
  "Rockstar HID 20 Old GTA Secrets" 28 views in 2 days, 1 like. Two tries, both far under 500. No Wednesday long video
  this week: the people topic that wins in Shorts (the cast) has almost no long official clips of the side characters,
  and long-form cannot use the official stills, so a 10-minute version would be FACT cards over the same few Lucia shots
  (F38). Next long video = try 3, Sat 12 Dec 15:30 UTC, written on the Friday run: "The real people behind GTA 6" built
  on gameplay + trailer clips, or long-form gets official-still support first. If try 3 is also under 500 views in
  5 days, long-form goes to 1 a week (owner's rule).

- 11 Dec (Friday read): "Who Is Lucia?" 273 views in 12 days, "20 Old GTA Secrets" 59 in 5 days. Both topics had
  almost no long footage. Try 3, "Jason and Lucia's WORST Days in GTA 6" (Sat 12 Dec 15:30 UTC), is built only from
  free-to-use gameplay that shows every line (1,708 words, 7 chapters, 10 FACT cards in 200 beats, a verdict that takes
  Lucia's side). If it is under 500 views by Thu 17 Dec, long videos go to 1 a week.
  Bug found in its preview: every shot with an "x" crop (all gameplay shots, and official shots catalogued with
  "x" since 4 Dec) came out as a narrow 9:16 strip on black in the 16:9 video. Fixed (segment(vertical=False) for
  long videos). "20 Old GTA Secrets" v2 (6 Dec) did not have it (checked its sheet): 26 of its 36 sample frames
  are blurred FACT cards, which is the likelier cause of its 59 views. Try 3 has 10 FACT cards in 200 beats.

- 15 Dec (Tuesday read): "Who Is Lucia?" 288 views in 16 days, "20 Old GTA Secrets" 213 and 61, "WORST Days" 152 in
  under 3 days (17 % watched; 65 of its first 68 views from related videos, 1 from subscribers' feeds). All tries are under
  500, so long videos go to 1 a week (Saturday 15:30 UTC) from now; no Wednesday video. Saturday's is written on the
  Friday run. Change for it: a Dylan Rourke / Manni Perez topic (the only subject that beats our Shorts median), and the
  first 30 seconds must be tighter: "WORST Days" had lost 37 % of viewers by 5 % of the video.

## Adopted rules (proven on our GTA numbers)
- R12 (11 Dec): every narrated Short keeps P1 packaging (headline box all video, small logo, 88 px captions):
  YouTube stayed ~62 % vs ~51 %, Instagram skip ~22.7 % vs 25-30 % (F80).
- R1 (20 Nov): real GTA VI logo on the cover and first screen + story format (F1).
- R2 (20 Nov): favour character, "does this affect me" (price/console/storage) and record topics; avoid event and
  trailer-trivia topics (F3). Re-check when 10 more videos have numbers.
  Confirmed 21 Nov on 23 videos (F6): every daily batch has >= 3 of 5 from characters / records / real-world
  practical / "does it affect me"; at most 1 news/drama; no events, timelines or trailer trivia.
  22 Nov (F9): viewer/stream-count records count as events (stream record 152 IG views): avoid.
  Tightened 27 Nov (F28): sales / launch-number records (analyst estimates, platform records, "outsold") are out
  until an official new number (213-957 IG for the last two). Characters stay first (F29).
- R3 (21 Nov): cover picture = a clear Lucia or Jason face (or masked Lucia) from `faces` in
  `assets/official/attention_shots.json`; no faceless covers (cars, buildings, scenery, crowds). Never the same
  face shot two days running (F6).
  Re-checked 21 Nov 07:12 UTC: holds (faceless PC v3 739 vs face covers 1,267-1,647). The `faces` list now has
  16 checked shots (5 added 21 Nov), enough to rotate a full week without a repeat.
  Tightened 22 Nov (F9): the face must be big and clear (close or medium shot of Lucia or Jason); covers with a
  wide shot or a masked stranger got 152 and 340 vs 1,396-1,650 with a face.
  Re-checked 23 Nov (F15): holds (22 Nov face covers 1,223-1,602). 4 new checked face shots (19 in total; one wrong
  entry removed: trailer_2_00961 shows Lucia's back).
  Re-checked 25 Nov: holds (24 Nov face covers 1,578-1,838 IG). Tightened: a face shot is previewed with
  `shotframes` before its first use as a cover (25 Nov: 08816 at f 0.5 was too dark; 2 listed "Jason" shots were
  strangers). 4 new checked face shots; 08816 removed.
  Re-checked 24 Nov: holds (23 Nov face covers 1,315-2,252 IG). Tightened: the face must be lit and sit in the top
  ~40 % of the cover (the logo sits in the middle); 2 of 24 Nov's covers were fixed before going out (a dark face
  half under the logo; the back of Lucia's head at f 0.2). 9 new checked face shots (28 in total).
  Re-checked 26 Nov: holds (24 Nov face covers 1,423-1,868 IG at 24 h). Tightened (F27): every cover is looked at
  after rendering; a "preview" entry is not proof (2 of 5 failed). 2 entries removed (26 in the list).
  Re-checked 27 Nov: holds (26 Nov face covers 1,475-1,644 IG; the 213 was the topic, F28). Widened (F31): an
  official Jason/Lucia still with the face above the logo may be the cover (previewed with `shotframes`).
- R4 (21 Nov): the last beat asks a side-taking question that splits viewers ("PS5 or PC - which side are you
  on?"), never a neutral "what do you think?" (F6: 13 YT comments on the PC vs console video vs ~0 elsewhere).
- R5 (21 Nov): at least 1 of 5 daily videos is a practical / real-world fact viewers save or send (price in
  rupees/dollars, size, where places are in real life, what console you need) - these get all the shares (F6).
  Widened 22 Nov (F10): plus 1 video on one big hard number set against something famous (14 shares in 8 h).
  Dropped 27 Nov (F28): the "big number" video (957 and 213 IG for the last two).
  Tightened 25 Nov (F22): the practical videos are step-by-step how-tos with numbered callouts whenever the
  sources give steps (saves: how-to/find-it 11-48 vs 0-6 for the rest).
  Re-checked 26 Nov: holds (money glitch how-to 17 saves at 8 h vs 0-3 for the other 25 Nov videos).
  Re-checked 27 Nov: holds (26 Nov how-tos 8-31 saves vs 0 for the record video). Tightened (F30): max 3 steps, then
  a catch or pro move.
- R6 (23 Nov, F14): a secret video is ONE secret told as a story, never a list of finds (lists: 12.8-13.5 s
  watch vs 22-28 s).
  Re-checked 25 Nov: holds (one-secret Chiliad 26.0 s watch, 1,813 IG; egg tower 15.9 s, 25 saves).
- R7 (24 Nov, E3): no 23:00 UTC slot; slots 12:00, 14:00, 17:00, 20:00, 02:00 UTC. The 12:00 videos got 68-75 % of
  their IG views on YouTube (n=3) vs 5-36 % at 23:00 (n=7).
  Re-checked 26 Nov: 4 of 5 12:00 videos 68-82 %; the Xbox glitch (24 Nov) got 10 % at 24 h (304 now; F25). Holds.
- Length (24 Nov, E1 dropped): story videos stay 110-170 words (50-65 s); 40 s versions got no more views (+1 %)
  and fewer watch seconds (median 17.7 s vs 26.2 s).

- R8 (27 Nov, F32 + R7): the day's strongest Jason/Lucia character video goes in the 12:00 UTC slot (17:30 IST),
  the best YouTube slot (median 1,234 YT vs 705-1,122 for the others).
  Re-checked 28 Nov: holds (slot table: 12:00 median 1,590 IG / 1,183 YT, the best of all slots; n=6).
  Re-checked 29 Nov: holds (12:00 median 1,580 IG / 1,219 YT, n=7; 14:00 1,367 / 396; 02:00 1,470 / 345).
  Re-checked 30 Nov: holds (12:00 median 1,580 IG / 1,219 YT, n=9; 14:00 1,386 / 427; 20:00 1,321 / 621).
  Re-checked 1 Dec: holds (12:00 median 1,580 IG / 1,219 YT, n=9; next best 02:00 1,470 IG; 14:00 1,367 / 719).
  Re-checked 2 Dec: holds (12:00 median 1,590 IG / 1,183 YT, n=10; 02:00 1,463 / 514; 14:00 1,386 / 1,010).

- R9 (29 Nov, E5 + F35): 1-2 of the 5 daily videos hook on a link to an older GTA (a GTA 4/5/San Andreas character,
  place, object or myth found in GTA 6), shown with official GTA 5 images when GTA 5 is named (+18 % IG views, n=4 vs
  3; the best send rate since 21 Nov). Not a recap of the old game: one thing in GTA 6, told as a story.
  Re-checked 1 Dec: holds and grew (F41: Michael's boat 13.3 sends per 1,000, 47.5 likes per 1,000). Doubled to 2 a
  day on 2 Dec under R10.

- R10 BOLD MODE (owner, 30 Nov 2026: "growth is the ONLY priority ... I would rather test 10 bold ideas than settle
  for one safe, mediocre idea"). Replaces the "at most 2 experiments" rule for Shorts:
  - Every one of the 5 daily Shorts is a test of a bold format from this list (rotate; never 2 of one format a day
    unless it is a proven winner): 1 hot take / ranking ("Jason is GTA's worst hero? The case"), 2 "you're playing
    GTA 6 wrong" mistakes, 3 jaw-drop secrets (UFOs, Satan, cut content), 4 couple drama / debate, 5 the real crime
    or real place behind a mission, 6 Rockstar vs fans controversy (real quotes), 7 a number that breaks brains next
    to something everyone knows, 8 myth test with a verdict, 9 series cliffhanger (Lucia Files: ends on the next
    part's question), 10 POV storytelling ("POV: you're Lucia on day one").
  - Kill / double down at 3 runs per format: a format whose 3 runs are all below the day's median on sends+saves
    per 1,000 reached AND YouTube views is dropped for a week; a format with a breakout (IG reach >= 3,000 or YouTube
    >= 5,000) or >= 3x median sends gets 2 slots the next day.
  - Titles: shout. 1-2 power words in CAPS, a curiosity gap, under 60 characters, "GTA 6" somewhere (not
    necessarily first). Every promise is paid off in the video and true: false or misleading titles get videos
    pulled and the channel struck, which ends growth.
  - Covers: 3 lines; line 2 is the payoff word (rendered in the loud yellow block); a big, lit face or the wildest
    thing in the video (UFO, explosion, prison).
  - Format board (runs with 24 h numbers count toward the 3-run kill/double-down rule; first R10 day = 2 Dec):
    jaw-drop secret (older GTA) 2 Dec x2 [doubled: F41]; playing it wrong 2 Dec; Rockstar vs fans 2 Dec; brain-breaking
    number 3 Dec 02:00 (billboard-no1); myth test 3 Dec (lucia-first); real crime 3 Dec (bonnie-clyde); hot take 3 Dec
    (music-best); POV 3 Dec (pov-jason); Hinglish H1 daily at 14:00. 4 Dec: couple drama (lucia-using, 12:00, first run), jaw-drop older GTA (jimmy-door), Rockstar vs fans (downgrade), playing it wrong (settings-stop), Hinglish (cal-dost). 5 Dec: hot take (manni-decade, 12:00), Hinglish (arthur-dil), series cliffhanger (just-friends, E9 part 1),
    jaw-drop secret (dylan-bro), myth test (wrong-actress). Before R10: in-game secrets without footage (UFO, Satan, Bigfoot,
    30 Nov-1 Dec) reached 301-1,011 people vs ~1,200 (F45) - a secret is only told when the footage can show it.
    No R10 format has 24 h numbers yet (first R10 video published 2 Dec 12:00 UTC); first kill/double-down read 5 Dec. No nudity or sexual topics: Instagram stopped recommending Lucia
    Files #1 (strip club topic) - reach 2 people vs ~1,200 for every other Reel.

## Experiments log
<!-- 8 Dec: G1 3 of 4 in band (F69); verdict 9 Dec. 9 Dec batch: R11 lucia-mom (12:00), G1 fail cut jason-wasted (14:00), G1 + E9 part 1 jason-dive (17:00), R11 kenton-montano (20:00), R11 raul-perez (02:00). P1 + E9 decide 11 Dec. -->
<!-- 7 Dec: M1 ENDED (owner stopped memes 6 Dec; final 24 h: you-pick 118 reach / 900 YT, five-minutes 117 / 901, date-lucia 1,091 / 979, shark 855 YT at 5 h, no IG post; YouTube fine, Instagram no push, 0 sends; no breakout). G1 not judged (F66, 2 of 4). P1 interim (6 narrated with IG numbers): skip manni 22.7, just-friends 25.9, dylan 17.0, wrong-actress 20.8, why-couple 27.0, movie-couples 28.0 = median 24.3 % vs control ~25-30 %: about -3 points, bar is -5; YouTube 10 s hold still not in the data; decide 11 Dec. E9: YouTube subscribers 82 (4 Dec) -> 91 (7 Dec), +3 a day (before: +2.7 a day); per 1,000 views 0.46 (before 0.6); Instagram 14 -> 18. No follow lift so far; part 2 why-couple 1,320 reach / 1,172 YT vs part 1 just-friends 1,143 / 1,046 (+15 % / +12 %). 8 Dec batch: G1 prison-run (12:00), G1 one-jacket (14:00), E9 part 2 love-tree (17:00), R11 boss-root (20:00), R11 cal-moynihan (02:00). -->
<!-- 6 Dec: M1 not judged (2 of first 4 with numbers, F62). P1 interim (3 videos): IG skip manni-decade 22.6 %, just-friends 25.9 %, dylan-bro 17.0 % (held, F63) vs control ~25-30 %; YouTube 10 s hold not in the data yet; judge at 6. E9: YouTube subscribers 87 (5 Dec) -> 89, Instagram followers 14 -> 17 (6 Dec 07:15); part 1 just-friends 1,141 reach / 1,025 YouTube at 14 h; part 2 why-couple out today. 7 Dec batch: stunt-double (R11 real person, 12:00), meme-cop (M1 me-vs, 14:00), love-score (E9 part 1, 17:00), jason-house-michael (long-video cut, 20:00), meme-one-more (M1 gameplay, 02:00). -->
<!-- 5 Dec: M1 and P1 not judged (first meme 5 Dec 14:00 UTC, first P1 Short 5 Dec 12:00 UTC). 6 Dec batch: M1 test = meme-date-lucia (14:00), meme-shark (02:00, gameplay); narrated control + P1 = wrong-actress (12:00, myth test run 2), why-couple (17:00, E9 part 2), movie-couples (20:00, real crime doubled). Killed (F58): Rockstar vs fans, playing it wrong, older-GTA jaw-drop, music hot take. -->
<!-- 30 Nov: E7 + E8 running, no new experiment (max 2). E7 not judged (n=2 vs 2 with numbers; judge 2 Dec at n=6). E8: #1 got no Instagram reach (F37); #2 today, #3 tomorrow. 1 Dec batch: E7 test = lucia-fear (14:00), love-lock (02:00); E7 control = lucia-files-3, ufo-trophy, hell-mission; E8 = lucia-files-3 (12:00). -->
<!-- 29 Nov: E5 ADOPTED (R9), E6 DROPPED. E7 + E8 running (first videos publish today; the first E7 video failed at the script stage - 7 beats, below the 8-beat minimum - fixed and remade). 30 Nov batch: E7 test = sheriff-truck (17:00), love-meter (20:00); E7 control = lucia-files-2, michael-boat, skunk-ape; E8 = lucia-files-2 (Lucia Files #2, 12:00). -->
<!-- 27 Nov: E4 DROPPED (+5 %, +11 %; bar +25 %). E5 extended (its first videos publish today). New: E6 (still covers). 28 Nov batch: E5 test = ages (12:00), four-heroes (14:00); E6 test = all five 28 Nov + 27 Nov lucia-svu, pc-port; E6 control = 27 Nov cut-tennis, black-friday, niko-cameo + the 26 Nov batch (clip-frame face covers). -->
<!-- 26 Nov: E4 extended (no 24 h numbers; preview below). New: E5 (older-GTA hook). 27 Nov batch: E4 test = lucia-svu (12:00); E5 test = cut-tennis (14:00), niko-cameo (20:00); E5 control = black-friday (17:00), pc-port (02:00). -->
<!-- 25 Nov: E4 not judged yet (its first video, lucia-liberty, publishes 25 Nov 12:00 UTC; remade this morning: the opening shot ran on into a stranger). No new experiment: no per-video follower number exists to test F20 fairly, and E5 (4 uploads a day) waits for the 24 Nov YouTube numbers (F23). 26 Nov batch: E4 test = lucia-looks (12:00); control = ps-record, steal-cars, mario-caps, lose-cash. -->
<!-- 24 Nov: E1 dropped, E3 adopted (R7). New: E4 (Lucia). 25 Nov batch: E4 test = lucia-liberty (12:00); control = money-glitch, jason-landlord, 44-million, fortnite-drop. -->
<!-- 23 Nov: E2 dropped (numbers below). E1 and E3 extended. No new experiment: 2 running. 24 Nov batch: E1 short = xbox-60fps (12:00), real-cheetah (17:00); long = jason-army, chiliad-secret, outsold-consoles; E3: xbox-60fps at 12:00 UTC. -->
<!-- 22 Nov: E1-E3 not judged yet - their first videos publish tonight (22 Nov batch, all 5 remade this morning after the script check). No new experiment: 3 are running (the max is 2; none is added until one ends). 23 Nov batch: E1 test = map-size (14:00), zelda-score (20:00); control = lucia-actor, online-when, egg-tower; E2: all five; E3: lucia-actor at 12:00 UTC. -->
<!-- 21 Nov: E1-E3 not judged yet - their first videos are the 22 Nov batch (E1 test: kodak-radio, true-fat-jason; control: console-best, dating-lucia, weird-secrets; E2: all five; E3: console-best at 12:00 UTC). No new experiment: 3 are running. -->
<!-- 28 Nov: E5 and E6 not judged (no 24 h numbers yet; their last test videos are today's 28 Nov batch, so neither takes new videos; both are judged on 29 Nov). E7 + E8 start with the 29 Nov batch (2 experiments taking videos). 29 Nov batch: E7 test = lucia-flowers (12:00), tourist-trap (20:00); E7 control = lucia-files-1, hunting, lose-cops; E8 = lucia-files-1 (Lucia Files #1, 14:00). -->
<!-- 1 Dec: E7 interim (not 3x): test sends per 1,000 flowers 4.9, tourist-trap 0.9, sheriff-truck 1.1, love-meter 0.9 (median 1.0) vs same-day control lucia-files-1 0, hunting 1.9, lose-cops 0, lucia-files-2 0.5, michael-boat 13.3 (median 0.5); YouTube test 1,061 / 322 / 1,027 / 538 vs control 1,087 / 671 / 997 / 1,119 / 1,176. Final read 2 Dec with lucia-fear + love-lock (both out today). open="motion" stays the default under R10 (no number says the card wins: IG views equal). E8: #2 reach 1,907 (F42); account read 2 Dec. 2 Dec batch = R10 formats only (no new E-experiment): belville-house + vice-portal (jaw-drop older GTA, doubled), eat-first (playing it wrong), first-person (Rockstar vs fans), billboard-no1 (number). -->
<!-- 2 Dec: E7 ENDED (no win: test sends per 1,000 flowers 4.9, tourist-trap 0.9, sheriff-truck 1.0, love-meter 0.9, lucia-fear 0.0, love-lock 1.6 = median 0.95 vs control median ~0.3 (lucia-files-1 0, hunting 1.9, lose-cops 0, lucia-files-2 0.5, michael-boat 13.3, skunk-ape 0, lucia-files-3 0, ufo 0, satan 1.0); bar was 3x 0.8 = 2.4 AND YouTube stayed >= 65 % (not reported); no breakout. open="motion" stays the default under R10 (YouTube 24 h median motion 990 vs card 694, n=4). E8 ENDED (no follower lift: YouTube subscribers +6 in the 4 series days (74 -> 80) vs +16 in the 4 days before (58 -> 74); Instagram 11 -> 14). No more Lucia Files; the series-cliffhanger format needs a new series. 3 Dec batch = R10 formats: lucia-first (myth test, 12:00), lucia-maa (H1 Hinglish, 14:00), bonnie-clyde (real crime, 17:00), music-best (hot take, 20:00), pov-jason (POV, 02:00). -->
<!-- 4 Dec: no experiment judged (E9 starts with the 5 Dec batch; H1 decision 9 Dec). 5 Dec batch: manni-decade (R10 hot take, 12:00), arthur-dil (H1, 14:00), just-friends (E9-part1, 17:00), dylan-bro (R10 jaw-drop, 20:00), wrong-actress (R10 myth test, 02:00). Motion scripts may now run 65-155 words (R11: 120-150 best); all five are 120-136. -->
<!-- newest first: E<n> | started | change | hypothesis | videos (test / control) | result with numbers | decision -->
- E8 | from 29 Nov (if E5 has ended; else the day E5 ends) | a numbered series for followers: "The Lucia Files #1, #2,
  #3..." (1 a day, Lucia only, each ends "Part 2 tomorrow" only if part 2 is really planned for tomorrow; title and
  cover say "LUCIA FILES #n") | Instagram followers per 1,000 reached rise from ~0.1 to >= 1 and YouTube subscribers
  per day rise | account-level: 3 series days vs the 3 days before | result: YT +6 subscribers in 4 series days vs +16 the 4 days before; IG 11 -> 14 | decision: DROPPED 2 Dec
  28 Nov: STARTED (E5 takes no more videos). #1 = lucia-files-1 (Vicki, Lucia's heist friend; 29 Nov 14:00 UTC).
  No "Part 2 tomorrow" line until part 2 is written. Read IG followers and YT subscribers on 2 Dec vs 26-28 Nov.
  29 Nov: #2 = lucia-files-2 (the missable Chapter 1 meditation; 30 Nov 12:00 UTC). Accounts: IG 11 followers, YT 74
  subscribers (28 Nov 20:33) - the baseline.
  30 Nov: #1 got IG reach 2 (F37; YouTube 985). Accounts IG 11, YT 76. #3 = lucia-files-3 (why Lucia went to prison,
  also a long-form cut; 1 Dec 12:00 UTC). Read 2 Dec; stop the series if #2 is also held back on Instagram.
- E7 | from 29 Nov (owner approved 27 Nov) | "send-first short": 65-95 words (25-35 s), `open="motion"` (no still
  title card: footage + spoken hook from frame 1, mid logo 2 s then small; the cover still goes to IG and YouTube as
  the cover/thumbnail), and a topic built to be SENT to a friend: a couple/character debate, "know this before you
  play", or a huge number vs something everyone knows | sends per 1,000 reached >= 3x the control's (control 0.8)
  AND YouTube stayed % >= 65 (control ~55); any IG breakout (reach >= 3,000) counts as a win | test: 2-3 of 5 a day
  (one in the 12:00 slot every other day); control: the same days' normal videos | result: pending | decision:
  ENDED 2 Dec: no win (median 0.95 sends per 1,000 vs bar 2.4; no breakout); motion open stays default under R10 (judge at n=6; read YouTube at 48 h)
  28 Nov: STARTED. Test: lucia-flowers (12:00, couple debate), tourist-trap (20:00, know before you play). Control:
  lucia-files-1, hunting, lose-cops. 2 a day -> judge on 2 Dec (n=6 test vs 9 control).
  29 Nov: no numbers yet. lucia-flowers failed at the script stage (7 beats; the pipeline wanted >= 8): fixed (E7
  scripts may have 6-9 beats) and remade (v2, same slot). tourist-trap's first render opened on a porch and a
  stranger for 2.5 s (its shot keeps only the middle piece): remade on a Jason face; the checker now requires a clean
  Jason/Lucia face clip on E7 beat 1. 30 Nov test: sheriff-truck (17:00, know before you play), love-meter (20:00,
  couple debate); control: lucia-files-2, michael-boat, skunk-ape.
  30 Nov: not judged (F39: flowers 4.9 sends per 1,000 vs control 0-1.9; tourist-trap 0.9). The no-title-card opening
  of sheriff-truck and love-meter looked right (footage + caption from frame 1, mid logo, no card). 1 Dec test:
  lucia-fear (14:00, character debate + long-form cut), love-lock (02:00, know before you play).
- E6 | from 27 Nov | cover = an official Jason/Lucia character still (big, sharp face above the logo) instead of a
  trailer frame | still-cover videos get >= 10 % more IG views at 24 h than clip-frame face covers | test: 27 Nov
  lucia-svu, pc-port; 28 Nov ages, four-heroes, snap-gun, break-up, patch-fix | control: 27 Nov cut-tennis,
  black-friday, niko-cameo; 26 Nov batch excluding ps-record (topic flop, F28) | result: pending | decision: pending
  (judge on 29 Nov with n=7 vs 7; adopt if the median gap is >= 10 % and no still cover is under 1,200 IG)
  28 Nov: not judged (only 1 test video has any number: lucia-svu 1,482 IG at 10 h; pc-port none). Today's 5 covers
  (all stills) were looked at: big lit faces, real logo, 3 lines. Last test videos publish today -> judge 29 Nov.
  Note (F32): the bar (+10 % IG views) sits inside the 1,200-1,900 noise band, so a "win" also needs better
  sends/likes per 1,000 or YouTube stayed %.
  29 Nov (judged): test lucia-svu 1,493, pc-port 1,499, ages 1,992, four-heroes 1,738, snap-gun 1,453 (median
  1,499; break-up and patch-fix too young) vs control cut-tennis 1,684, black-friday 1,135, niko-cameo 1,271,
  lucia-looks 1,656, steal-cars 1,537, mario-caps 1,487, lose-cash 1,504 (median 1,504): 0 % (bar +10 %). -> DROP.
  Stills stay as extra cover supply (F36).
- E5 | from 27 Nov | the video's hook is a link to an older GTA (a GTA 4/5 character, place, activity or mystery in
  GTA 6) | E5 videos get >= 15 % more IG views at 24 h than the same day's non-E5, non-E4 videos (F26: 1,836-2,259 vs
  median 1,457) | test: 27 Nov cut-tennis, niko-cameo; control: black-friday, pc-port | result: pending | decision:
  pending (2 more test videos on 28 Nov; adopt at n=4 if the median gap is >= 15 %)
  27 Nov: no numbers yet (test videos publish 27 Nov 14:00 and 20:00 UTC) -> EXTEND. 28 Nov test: ages (Lucia's
  licence from GTA 4's Liberty City), four-heroes (GTA 5's three); control: snap-gun, break-up, patch-fix.
  28 Nov: no 24 h numbers yet. Early read: cut-tennis 1,679 IG views at 8 h (reach 1,349); niko-cameo 1,177 at 2 h
  with 14.8 saves and 2.5 sends per 1,000 (both far above the medians 2.2 / 0.7); control black-friday 955 at 5 h,
  pc-port none. -> EXTEND; no more test videos (n=4 is complete with today's two); judge 29 Nov on IG views AND
  saves/sends per 1,000 (F32).
  29 Nov (judged): test cut-tennis 1,684 (30 h), niko-cameo 1,271 (25 h), ages 1,992 (8.6 h), four-heroes 1,738
  (6.6 h) - median 1,711; control black-friday 1,135, pc-port 1,499, snap-gun 1,453 (3.6 h) - median 1,453: +18 %
  (bar +15 %). Sends per 1,000: ages 9.6, niko 2.7 vs control 0-2.3. -> ADOPTED (rule R9).
- E4 | from 25 Nov | Lucia's name in the title + a clear Lucia face on the cover, 1 video a day | the Lucia video gets
  >= 25 % more IG views at 24 h than the median of the same day's other 4 videos (F17: Lucia actress 2,252 vs
  1,315-1,694) | test: 25 Nov lucia-liberty (then 1 a day on 26-27 Nov); control: the same day's other videos |
  result: pending | decision: pending (adopt at n=3 if all 3 beat their day by >= 25 %)
  25 Nov: no 24 h numbers yet (first test video publishes 25 Nov 12:00 UTC) -> EXTEND. 26 Nov test: lucia-looks
  (Lucia in the title, Lucia prison-orange face cover); 27 Nov: one more, then judge on 28 Nov.
  26 Nov: still no 24 h numbers. Preview: lucia-liberty 1,592 IG at 10 h vs same-day Jason's landlord 1,797 at 5 h
  and money glitch 1,533 at 8 h - not ahead so far. -> EXTEND. 27 Nov test: lucia-svu (Lucia's actress on Law &
  Order); judge all 3 on 28 Nov.
  27 Nov (judged a day early: adopting needs all 3 at +25 % and 2 of 2 already missed): lucia-liberty 1,599 IG vs
  the 25 Nov median 1,518 (+5 %); lucia-looks 1,644 vs the 26 Nov median 1,489 (+11 %; ps-record 213, steal-cars
  1,536, mario-caps 1,475, lose-cash 1,489). Watch 22.2 / 17.7 s vs 21-39 s. -> DROP. Kept (F29): Lucia videos are
  steady (never under 1,599) and win YouTube (1,234 / 1,783 YT), so characters stay first in R2.
- E3 | from 22 Nov | slots 12:00, 14:00, 17:00, 20:00, 02:00 UTC (the 23:00 slot moves to 12:00 = 17:30 IST; config
  gta_slots) | the 12:00 video gets >= 50 % of its Instagram views on YouTube at 24 h, like the other slots, while the
  23:00 videos got 5-36 % | 22-24 Nov 12:00 videos vs 19-21 Nov 23:00 videos, same metric | result: pending |
  decision: pending (if adopted, keep 23:00 out; if not, go back)
  23 Nov: 12:00 videos so far: India price 1,147 YT / 1,532 IG (75 %), console-best 980 / 1,434 (68 %) vs 23:00
  videos 5-36 %. n=2 -> EXTEND 2 more days (lucia-actor 23 Nov, xbox-60fps 24 Nov), then adopt if >= 50 % holds.
  24 Nov: lucia-actor (12:00, 23 Nov) 1,632 YT / 2,252 IG = 72 % at 12 h. n=3, all >= 68 % vs 5-36 % at 23:00 ->
  ADOPTED (rule R7). gta_slots unchanged.
- E2 | from 22 Nov scripts | every video's last beat ends with a follow line after the comment question, e.g.
  "Follow for more GTA 6 secrets." (22 Nov: "every day" dropped, the script check called it an unsourced promise) | Instagram followers per 1,000 Reel views rise from ~0.1 (19-21 Nov)
  to 1+ | all videos 22-24 Nov vs 19-21 Nov (account-level: daily follower and subscriber gain per 1,000 views) |
  result (23 Nov): IG followers 9 -> 10 on 22 Nov from 7,327 views = 0.14 per 1,000 (19-21 Nov: 0.15-0.31); the
  line was also behind 5 of 10 script-check holds on 22 Nov | decision: DROP (no lift). Follow lines removed from the
  24 Nov scripts; the last line is the side-taking question.
- E1 | from 22 Nov scripts | length: 2 of the 5 daily videos 100-115 words (~40 s), 3 at 140-165 words (~55 s);
  alternate which slots get the short ones each day | the short ones get >= 20 % more Instagram views at 24 h with
  a lower skip rate | test = short ones, control = long ones, same days | result: pending | decision: pending
  23 Nov (22 Nov videos, most not yet 24 h): short Kodak 1,426 / fat Jason 1,602 IG (median 1,514) vs long 1,434 /
  1,347 / 1,223 (median 1,347): +12 %, under the +20 % bar; skip short 36.5 / 28.0 % vs long 21.6-39 %. n=2 vs 3
  -> EXTEND (23 + 24 Nov add 4 short, 6 long); judge on 25 Nov.
  24 Nov (judged a day early: n=4 vs 5 is enough and the gap is tiny): short Kodak 1,435, fat Jason 1,635, map 1,454
  (10 h), Zelda 1,315 (4 h) - median 1,445; long console 1,434, dating 1,347, weird 1,229, Lucia actor 2,252 (12 h),
  online 1,694 (7 h) - median 1,434. +1 % (bar +20 %). Watch: short median 17.7 s vs long 26.2 s. -> DROP. Back to
  110-170 words for all; the 24 Nov short ones are already made.

## Numbers

<!-- AUTO:START -->
_Numbers updated 2026-12-22 07:18 UTC by scripts/gta_learn.py (GTA videos only; no API cost)._

**Accounts:** youtube 113 (first seen 15); instagram 22 (first seen 1)

| published (UTC) | video | cat | open | s | IG 24h | IG reach | IG watch s | IG skip % | sends/1k | likes/1k | saves/1k | YT 24h | YT now | YT stayed % | YT % viewed | exp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11-16T17:00 | GTA 6 still isn't on PC. Here's why | tech | card | 29.2 | 1401 | 1098 | 13.0 | 33.5 | 0.0 | 6.4 | 0.9 | - | 5 | 60.0 | 72 |  |
| 11-16T20:00 | GTA 6 at $80 is cheaper than GTA 5 was | money | card | - | 242 | 213 | 15.3 | 33.5 | 0.0 | 18.8 | 0.0 | - | 10 | 30.0 | 96 |  |
| 11-16T23:00 | GTA 6's wildest scenes match real Florida videos | real world | card | 31.6 | 174 | 146 | 11.5 | 39.7 | 0.0 | - | 0.0 | - | 35 | 57.1 | 54 |  |
| 11-17T02:00 | The GTA 6 trailer that broke YouTube | other | card | 34.7 | 133 | 120 | 11.4 | 42.5 | 0.0 | - | 0.0 | - | 1159 | 51.6 | 74 |  |
| 11-17T17:00 | 27 minutes of GTA 6 gameplay: what nobody notice | other | card | 27.5 | 426 | 365 | 9.0 | 37.1 | 2.7 | 13.7 | 0.0 | - | 45 | 40.0 | 69 |  |
| 11-17T20:00 | GTA 6 took 13 years. Here's what happened | other | card | 42.2 | 191 | 161 | 11.1 | 43.5 | 0.0 | 12.4 | 0.0 | - | 243 | 53.9 | 46 |  |
| 11-17T23:00 | Will GTA 6 even fit on your PS5? | tech | card | 34.4 | 1354 | 1103 | 16.4 | 26.6 | 0.0 | 7.3 | 0.0 | - | 152 | 44.7 | 52 |  |
| 11-18T02:00 | Lucia is the GTA hero we waited 29 years for | characters | card | 31.6 | 1470 | 1316 | 14.3 | 30.9 | 0.0 | 12.9 | 2.3 | - | 1305 | 44.5 | 52 |  |
| 11-18T11:00 | Is the $100 GTA 6 Ultimate Edition worth it? | money | card | 38.4 | 307 | 305 | 14.8 | 44.8 | 0.0 | - | 0.0 | 1 | 186 | 48.4 | 58 |  |
| 11-18T14:00 | Why an NBA team becomes 'Vice City' tonight | real world | card | - | 171 | 169 | 13.2 | 31.4 | 0.0 | 11.8 | 0.0 | 2 | 339 | 59.3 | 105 |  |
| 11-18T17:00 | GTA 6 is already unlocked in these countries | tech | card | 57.1 | 183 | 164 | 16.1 | 31.3 | 0.0 | - | 0.0 | 1 | 173 | 60.1 | 48 |  |
| 11-18T23:00 | Why the GTA 6 box has no disc inside | tech | card | 47.2 | 557 | 454 | 18.7 | 32.2 | 0.0 | - | 0.0 | - | 201 | 43.3 | 62 |  |
| 11-19T14:00 | The GTA 5 record GTA 6 has to beat | records | card | - | 1386 | 1110 | 22.5 | 30.2 | 0.0 | 20.7 | 0.9 | 1077 | 1044 | 51.1 | 102 |  |
| 11-19T20:00 | GTA 6: Rockstar's war on the leakers | drama | card | - | 1339 | 1131 | 25.9 | 33.3 | 0.0 | 8.0 | 0.0 | 295 | 856 | 49.6 | 80 |  |
| 11-19T23:00 | GTA 6 is in America, but Tokyo nearly won, says  | real world | card | - | 1647 | 1210 | 27.9 | 27.9 | 3.3 | 21.5 | 2.5 | 73 | 780 | 54.9 | 53 |  |
| 11-20T02:00 | GTA 6's map: the real places it looks like | real world | card | - | 1470 | 1209 | 27.0 | 23.2 | 3.3 | 25.6 | 1.7 | 1040 | 1030 | 58.9 | 58 |  |
| 11-20T12:00 | GTA 6 costs double GTA 5 in India, but there's a | money | card | - | 1532 | 1249 | 28.5 | 21.2 | 2.4 | 14.4 | 0.0 | 1147 | 1257 | 58.3 | 64 |  |
| 11-20T14:00 | GTA 6's wildest scenes match real Florida videos | real world | card | - | 1278 | 1147 | 19.6 | 25.7 | 0.0 | 14.8 | 1.7 | 1132 | 1205 | 63.7 | 55 |  |
| 11-20T17:00 | GTA 6 still isn't on PC. Here's why | tech | card | - | 1219 | 1089 | 19.9 | 21.4 | 0.9 | 11.0 | 0.0 | 1147 | 1042 | 57.7 | 61 |  |
| 11-20T20:00 | GTA 6 tied the highest Metacritic score ever | records | card | 56.6 | 1484 | 1185 | 20.0 | 25.9 | 0.8 | 11.8 | 1.7 | 1129 | 1134 | 58.9 | 68 |  |
| 11-20T23:00 | GTA 6's characters in Rockstar's own words | characters | card | - | 1327 | 1202 | 25.5 | 27.9 | 0.0 | 13.3 | 0.0 | 485 | 953 | 59.1 | 54 |  |
| 11-21T02:00 | GTA 6 Trailer 2: 475 million views in a day? | records | card | - | 1292 | 1136 | 19.0 | 32.7 | 0.0 | 10.6 | 1.8 | 284 | 308 | 51.0 | 51 |  |
| 11-21T14:00 | GTA 6 launch: 7.9 million people watching at onc | records | card | - | 153 | 145 | 14.0 | 21.4 | 0.0 | 13.8 | 0.0 | 427 | 676 | 65.5 | 46 |  |
| 11-21T17:00 | GTA 6 fans found Dexter's apartment in Vice City | real world | card | - | 630 | 542 | 14.5 | 41.5 | 0.0 | 11.1 | 5.5 | 670 | 771 | 50.2 | 54 |  |
| 11-21T20:00 | GTA 6 is about 50 hours long, one review says | reviews | card | - | 1658 | 1243 | 29.1 | 27.6 | 0.0 | 14.5 | 0.0 | 1318 | 1363 | 53.8 | 75 |  |
| 11-21T23:00 | GTA 6 sold 19 million copies? Here's the catch | records | card | - | - | - | - | - | - | - | - | 240 | 412 | 60.4 | 44 |  |
| 11-21T23:00 | GTA 6 made $3.79 billion on day one, Rockstar sa | money | card | 60.2 | 1407 | 1196 | 29.4 | 30 | 11.7 | 34.3 | 0.8 | 263 | 436 | 57.6 | 54 |  |
| 11-22T02:00 | GTA 6 fans think we saw it back in 2021 | other | card | - | 1497 | 1300 | 30.1 | 22.2 | 0.0 | 11.5 | 1.5 | 1036 | 1124 | 58.3 | 64 |  |
| 11-22T12:00 | GTA 6 runs best on one console. Here's which | tech | card | 58.0 | 1434 | 1267 | 28.2 | 21.7 | 3.2 | 22.9 | 1.6 | 980 | 1016 | 64.2 | 61 | E1-long |
| 11-22T14:00 | Is dating Lucia in GTA 6 cheating? Couples disag | characters | card | - | 1347 | 1207 | 22.1 | 32.3 | 5.0 | 1.7 | 4.1 | 1891 | 2944 | 63.1 | 69 | E1-long |
| 11-22T17:00 | GTA 6 has a secret Kodak Black radio station | other | card | - | 1435 | 1290 | 12.5 | 37.8 | 1.6 | 24.0 | 37.2 | 1408 | 1540 | 53.4 | 86 | E1-short |
| 11-22T20:00 | GTA 6's weirdest secrets players found in week o | other | card | - | 1229 | 1129 | 13.4 | 39.3 | 2.7 | 13.3 | 6.2 | 717 | 980 | 56.5 | 62 | E1-long |
| 11-23T02:00 | GTA 6 players are trying to make Jason fat | characters | card | - | 1635 | 1438 | 23.1 | 28.1 | 0.7 | 16.7 | 1.4 | 811 | 1229 | 59.2 | 76 | E1-short |
| 11-23T12:00 | GTA 6's Lucia actress was in GTA 5 all along | characters | card | - | 2259 | 1912 | 30.6 | 21.6 | 1.6 | 27.2 | 6.8 | 1856 | 2497 | 58.6 | 64 | E1-long |
| 11-23T14:00 | GTA 6's map vs GTA 5: how big is it really? | real world | card | - | 1456 | 1232 | 17.2 | 26.4 | 1.6 | 19.5 | 1.6 | 62 | 246 | 50.4 | 62 | E1-short |
| 11-23T17:00 | GTA 6 has no online mode. When is it coming? | other | card | - | 1708 | 1503 | 26.0 | 27.5 | 0.0 | 20.0 | 0.0 | 616 | 976 | 62.9 | 67 | E1-long |
| 11-23T20:00 | GTA 6's Metacritic fight just dragged in Zelda | reviews | card | - | 1338 | 1184 | 18.0 | 34.9 | 0.8 | 11.0 | 1.7 | 459 | 629 | 61.4 | 56 | E1-short |
| 11-24T02:00 | GTA 6 hid a real Easter egg at the top of a towe | real world | card | - | 1262 | 1117 | 15.8 | 35.7 | 0.9 | 18.8 | 21.5 | 319 | 418 | 51.4 | 44 | E1-long |
| 11-24T12:00 | GTA 6's Xbox glitch breaks the 30 fps lock | tech | card | - | 1580 | 1231 | 18.2 | 33.8 | 1.6 | 11.4 | 2.4 | 156 | 530 | 46.6 | 73 | E1-short |
| 11-24T14:00 | GTA 6's Jason was in the Army. Rockstar explains | characters | card | - | 1706 | 1236 | 27.9 | 22 | 0.0 | 19.4 | 2.4 | 267 | 1113 | 56.2 | 103 | E1-long |
| 11-24T17:00 | GTA 6's Cheetah supercar is real. It costs £1 mi | money | card | - | 1868 | 1444 | 18.4 | 21.7 | 0.0 | 12.5 | 4.2 | 1160 | 1188 | 58.5 | 51 | E1-short |
| 11-24T20:00 | GTA 6 brought back GTA 5's Mount Chiliad mystery | other | card | - | 1836 | 1335 | 25.8 | 29.1 | 0.0 | 26.2 | 7.5 | 1418 | 2004 | 54.0 | 77 | E1-long |
| 11-25T02:00 | GTA 6 outsold three consoles before it even laun | records | card | - | 1423 | 1236 | 20.8 | 26.5 | 0.0 | 11.3 | 0.8 | 345 | 486 | 49.6 | 54 | E1-long |
| 11-25T12:00 | GTA 6's Lucia isn't from Vice City. Here's where | characters | card | - | 1599 | 1277 | 22.2 | 24.4 | 0.0 | 14.9 | 0.8 | 1219 | 1243 | 57.6 | 60 | E4-lucia |
| 11-25T14:00 | GTA 6's money glitch survived the new update | other | card | - | 1537 | 1328 | 25.9 | 30.1 | 1.5 | 18.8 | 12.0 | 364 | 999 | 60.6 | 70 |  |
| 11-25T17:00 | GTA 6's Jason lives rent-free. Here's the catch | characters | card | - | 1805 | 1343 | 39.3 | 21.2 | 0.7 | 22.3 | 1.5 | 1162 | 1173 | 55.8 | 65 |  |
| 11-25T20:00 | GTA 6 sold 44.9 million in four days, analyst sa | records | card | - | 957 | 811 | 25.4 | 34.7 | 3.7 | 19.7 | 2.5 | 109 | 148 | 45.9 | 48 |  |
| 11-26T02:00 | GTA 6 pulled players away from Fortnite, analyst | other | card | - | 1498 | 1198 | 21.3 | 23.8 | 3.3 | 25.0 | 1.7 | 567 | 977 | 62.5 | 57 |  |
| 11-26T12:00 | GTA 6: Lucia's hidden looks are in magazines. He | characters | card | - | 1646 | 1360 | 17.5 | 28.7 | 3.7 | 21.3 | 23.5 | 1847 | 2290 | 54.4 | 66 | E4-lucia |
| 11-26T14:00 | GTA 6 is PlayStation's biggest launch ever, Sony | records | card | - | 213 | 188 | 16.8 | 26.1 | 0.0 | 42.6 | 0.0 | 49 | 244 | 59.8 | 46 |  |
| 11-26T17:00 | GTA 6 won't let you steal every car. Here's how | other | card | - | 1537 | 1162 | 26.1 | 24.7 | 0.0 | 19.8 | 6.9 | 1431 | 1525 | 58.5 | 122 |  |
| 11-26T20:00 | GTA 6 hides Mario-style caps for Jason and Lucia | characters | card | - | 1484 | 1256 | 11.6 | 31.4 | 1.6 | 15.1 | 17.5 | 525 | 1002 | 60.5 | 95 |  |
| 11-27T02:00 | GTA 6 takes all your cash when you die. Keep it  | other | card | - | 1504 | 1166 | 22.9 | 30.4 | 0.0 | 9.4 | 5.1 | 194 | 460 | 51.7 | 83 |  |
| 11-27T12:00 | GTA 6's Lucia actress played a boxer on Law & Or | characters | card | - | 1492 | 1273 | 17.8 | 25.2 | 0.0 | 12.6 | 1.6 | 1663 | 2796 | 51.8 | 48 | E4-lucia |
| 11-27T14:00 | GTA 6 cut tennis, a GTA 5 favourite. Rockstar sa | other | card | - | 1683 | 1364 | 19.9 | 25.3 | 0.7 | 16.9 | 1.5 | 1282 | 1421 | 55.4 | 63 | E5-gta5-callback |
| 11-27T17:00 | GTA 6 on Black Friday: where it's actually cheap | money | card | - | 1135 | 1044 | 13.8 | 42.7 | 0.0 | 5.7 | 0.0 | 307 | 339 | 40.1 | 42 |  |
| 11-27T20:00 | GTA 6 hides a GTA 4 legend near the end. Rocksta | other | card | - | 1271 | 1105 | 17.5 | 34.6 | 2.7 | 19.9 | 10.9 | 227 | 436 | 47.1 | 53 | E5-gta5-callback |
| 11-28T02:00 | GTA 6 fan PC ports hit 5 fps. Take-Two shut one  | tech | card | - | 1499 | 1266 | 23.5 | 20 | 0.0 | 7.1 | 0.8 | 303 | 1009 | 60.6 | 59 |  |
| 11-28T12:00 | GTA 6 fans found Jason and Lucia's ages. Lucia's | characters | card | - | 2016 | 1621 | 24.1 | 20.7 | 9.3 | 26.5 | 4.9 | 1323 | 1408 | 56.2 | 68 | E5-older-gta+E6-still-cover |
| 11-28T14:00 | GTA 6 nearly had four heroes. Rockstar explains  | other | card | - | 1754 | 1390 | 29.7 | 21.2 | 0.7 | 23.0 | 1.4 | 1220 | 1243 | 50.8 | 62 | E5-older-gta+E6-still-cover |
| 11-28T17:00 | GTA 6's snap gun opens locked doors quietly. Get | other | card | - | 1464 | 1311 | 15.3 | 33.9 | 2.3 | 19.1 | 24.4 | 989 | 1155 | 51.4 | 55 | E6-still-cover |
| 11-28T20:00 | GTA 6: can Jason and Lucia break up? Rockstar an | characters | card | - | 1303 | 1137 | 21.5 | 33.5 | 0.0 | 11.4 | 0.0 | 1300 | 1357 | 54.9 | 101 | E6-still-cover |
| 11-29T02:00 | GTA 6's first update fixed the cops you couldn't | other | card | - | 1455 | 1301 | 17.0 | 33.5 | 0.0 | 7.7 | 0.0 | 476 | 650 | 52.9 | 86 | E6-still-cover |
| 11-29T12:00 | GTA 6 is making real men buy flowers. Here's why | money | motion | - | 1400 | 1229 | 15.1 | 24.2 | 4.9 | 18.7 | 0.0 | 1054 | 1070 | 60.9 | 52 | E7-send-first |
| 11-29T14:00 | GTA 6 Lucia Files #1: Lucia's heist friend Vicki | characters | card | - | 6 | 4 | 12.0 | 50 | 0.0 | - | 0.0 | 1010 | 1164 | 44.0 | 49 | E8-lucia-files |
| 11-29T17:00 | GTA 6 pays Jason $2,500 for one boar. Here's how | money | card | - | 1231 | 1072 | 17.4 | 31.5 | 1.9 | 14.9 | 12.1 | 671 | 761 | 60.8 | 39 |  |
| 11-29T20:00 | GTA 6 wipes your cash after Chapter 1. Save $5,0 | money | motion | - | 1320 | 1127 | 13.9 | 36.1 | 0.9 | 11.5 | 16.0 | 322 | 372 | 49.7 | 64 | E7-send-first |
| 11-30T02:00 | GTA 6 cops remember your car. Here's how to vani | other | card | - | 1392 | 1143 | 15.3 | 32.7 | 0.0 | 11.4 | 1.7 | 997 | 1040 | 47.8 | 62 |  |
| 11-30T12:00 | GTA 6 Lucia Files #2: the Lucia scene you can mi | characters | card | - | 2415 | 2033 | 23.4 | 25.6 | 0.5 | 11.8 | 3.4 | 1135 | 1152 | 52.1 | 61 | E8-lucia-files |
| 11-30T14:00 | GTA 6 hides Michael's boat from GTA 5 at Jason's | characters | card | - | 1582 | 1200 | 24.5 | 19.6 | 13.3 | 47.5 | 4.2 | 1203 | 1313 | 54.5 | 98 | R9-older-gta |
| 11-30T17:00 | GTA 6 lets you keep a sheriff's truck. Here's ho | other | motion | - | 1189 | 1034 | 15.4 | 34.1 | 1.0 | 12.6 | 3.9 | 1104 | 1129 | 50.1 | 86 | E7-send-first |
| 11-30T20:00 | GTA 6 punishes you for leaving your partner alon | other | motion | - | 1237 | 1098 | 13.8 | 28.7 | 0.9 | 15.5 | 1.8 | 926 | 999 | 55.0 | 66 | E7-send-first |
| 12-01T02:00 | GTA 6 has a Bigfoot hunter. Here's what he finds | other | card | - | 334 | 301 | 9.8 | 43.3 | 0.0 | 6.6 | 3.3 | 552 | 717 | 45.6 | 49 | R9-older-gta |
| 12-01T12:00 | GTA 6 Starts With Lucia in PRISON. Here's What S | characters | card | - | - | 1183 | 19.7 | 27.9 | 0.0 | 11.8 | 0.0 | - | 1045 | 50.0 | 70 | E8-lucia-files+cut |
| 12-01T14:00 | Lucia's Actress Had ONE Fear. Did GTA 6 Make It  | characters | motion | - | - | 2753 | 13.5 | 26 | 0.7 | 13.8 | 2.5 | - | 1621 | 68.6 | 59 | E7-send-first+cut |
| 12-01T17:00 | A UFO ABDUCTS You in GTA 6 for 3 Days. Here's Wh | other | card | - | 1015 | 928 | 13.0 | 41.2 | 5.4 | 24.8 | 24.8 | 952 | 1025 | 52.8 | 55 | R9-older-gta |
| 12-01T20:00 | You Can FIGHT SATAN in GTA 6. Here's the Secret  | other | card | - | 1152 | 1033 | 9.6 | 49.2 | 1.0 | 22.3 | 32.9 | 2 | 3 | 33.3 | 30 |  |
| 12-02T02:00 | The HIDDEN GTA 6 Trick That Stops Lucia Falling  | characters | motion | - | 1686 | 1378 | 18.2 | 28.1 | 2.9 | 16.0 | 10.9 | 1285 | 1353 | 53.6 | 73 | E7-send-first |
| 12-02T12:00 | This GTA 6 House Was HIDDEN in San Andreas Since | other | motion | - | 1493 | 1185 | 16.5 | 27.5 | 0.8 | 21.9 | 7.6 | 1179 | 1214 | 57.5 | 58 | R10-jaw-drop-secret |
| 12-02T14:00 | GTA 6 Mein CHHUPA Hai 2002 Vice City Ka SECRET P | real world | motion | - | 672 | 624 | 9.6 | 36.6 | 1.6 | 17.6 | 11.2 | 115 | 466 | 56.9 | 39 | H1-hinglish |
| 12-02T17:00 | You're Playing GTA 6 WRONG If You Skip Meals | other | motion | - | 1285 | 1096 | 22.8 | 35.2 | 0.0 | 6.4 | 0.9 | 1352 | 1375 | 52.8 | 54 | R10-playing-wrong |
| 12-02T20:00 | Rockstar Just KILLED GTA 6's First-Person Trick | other | motion | - | 1302 | 1092 | 12.7 | 27.7 | 0.0 | 6.4 | 1.8 | 1165 | 1187 | 58.2 | 59 | R10-rockstar-vs-fans |
| 12-03T02:00 | GTA 6's Album Just BEAT Olivia Rodrigo to No. 1 | other | motion | - | 1358 | 1198 | 13.2 | 22 | 4.2 | 35.9 | 3.3 | 1234 | 1226 | 63.5 | 48 | R10-brain-number |
| 12-03T13:30 | Is Lucia GTA's FIRST Woman Hero? GTA 6 Myth BUST | characters | motion | - | 1447 | 1180 | 20.5 | 24.2 | 0.0 | 12.7 | 0.0 | 1439 | 1887 | 57.2 | 64 | R10-myth-test |
| 12-03T14:00 | GTA 6 Ki Lucia Ka SAPNA Asal Mein Uski MAA Ka Ha | characters | motion | - | 308 | 309 | 11.0 | 37.3 | 0.0 | 12.9 | 0.0 | 243 | 566 | 48.2 | 40 | H1-hinglish |
| 12-03T17:00 | The REAL Outlaw Couple Behind GTA 6's Jason and  | characters | motion | - | 2224 | 1704 | 17.0 | 21.9 | 1.8 | 12.3 | 2.9 | 983 | 1019 | 52.8 | 46 | R10-real-crime |
| 12-03T20:00 | GTA 6 Has the BEST Music in Gaming History? The  | other | motion | - | 169 | 147 | 10.0 | 26.5 | 0.0 | - | 0.0 | 1054 | 1097 | 53.0 | 47 | R10-hot-take |
| 12-04T02:00 | POV: You're Jason in GTA 6. Then You Meet LUCIA | characters | motion | - | 1306 | 1010 | 12.4 | 31.6 | 0.0 | 6.9 | 5.0 | 953 | 1094 | 46.0 | 55 | R10-pov |
| 12-04T12:00 | Lucia Might Be USING Jason in GTA 6. Rockstar's  | characters | motion | - | 1605 | 1247 | 18.3 | 28.9 | 0.8 | 11.2 | 0.0 | 1238 | 1265 | 51.8 | 71 | R10-couple-drama |
| 12-04T14:00 | Har Group Mein Ek Aisa DOST Hota Hai: GTA 6 Ka C | characters | motion | - | 132 | 115 | 9.7 | 47.8 | 0.0 | - | 0.0 | 99 | 376 | 46.0 | 40 | H1-hinglish |
| 12-04T17:00 | Michael's SON Is in GTA 6. You Can Turn Him AWAY | other | motion | - | 173 | 132 | 14.8 | 29.5 | 0.0 | - | 0.0 | 1298 | 1373 | 53.2 | 114 | R10-jaw-drop-older-gta |
| 12-04T20:00 | GTA 6's 'DOWNGRADE' Was Just the Weather. Digita | other | motion | - | 1465 | 1187 | 16.2 | 22.3 | 0.0 | 16.0 | 0.8 | 1053 | 1088 | 58.6 | 53 | R10-rockstar-vs-fans |
| 12-05T02:00 | STOP Playing GTA 6 Until You Change These SETTIN | other | motion | - | 1533 | 1260 | 12.6 | 43.6 | 1.6 | 15.1 | 26.2 | 1035 | 1072 | 47.2 | 68 | R10-playing-it-wrong |
| 12-05T12:00 | Lucia's Actress Gave GTA 6 Nearly a DECADE. Now  | characters | motion | - | 1467 | 1355 | 16.9 | 22.7 | 0.0 | 25.1 | 2.2 | 1344 | 1439 | 67.6 | 45 | R10-hot-take |
| 12-05T14:00 | Jason and Lucia Picking a Place to Eat in GTA 6 | characters | motion | - | 138 | 120 | 3.8 | 43.8 | 0.0 | - | 0.0 | 897 | 1020 | 27.7 | 83 | M1-meme |
| 12-05T17:00 | Jason and Lucia Can Stay JUST FRIENDS in GTA 6 | characters | motion | - | 1389 | 1148 | 19.1 | 25.9 | 0.9 | 15.7 | 2.6 | 1040 | 1070 | 58.4 | 54 | E9-part1 |
| 12-05T20:00 | GTA 6's JASON Started as a Nameless BRO on TV | characters | motion | - | 154 | 142 | 11.6 | 17.4 | 0.0 | - | 7.0 | 1530 | 3076 | 66.0 | 40 | R10-jaw-drop-secret |
| 12-06T02:00 | Lucia Picking Sunglasses in GTA 6 Is Literally M | characters | motion | - | 125 | 119 | 4.0 | 37 | 0.0 | 8.4 | 0.0 | 893 | 1055 | 35.7 | 80 | M1-meme-gameplay |
| 12-06T12:00 | Fans Named the WRONG Actress as GTA 6's Lucia | characters | motion | - | 1616 | 2101 | 19.4 | 25.9 | 0.0 | 5.7 | 0.0 | 1333 | 1503 | 63.5 | 57 | R10-myth-test |
| 12-06T14:00 | Your Man Is Just Playing GTA 6. Meanwhile, Lucia | characters | motion | - | 1351 | 1095 | 5.3 | 28.1 | 0.9 | 10.0 | 0.0 | 979 | 1046 | 40.3 | 98 | M1-meme |
| 12-06T15:00 | Lucia's Robbery in GTA 6 Went HORRIBLY Wrong 💀 | characters | motion | - | 1271 | 1056 | 9.9 | 39 | 0.0 | 6.6 | 0.0 | 1057 | 1191 | 41.6 | 60 | G1-gameplay-story |
| 12-06T17:00 | The REAL Reason GTA 6 Is Built Around Jason and  | characters | motion | - | 1708 | 1326 | 24.2 | 27 | 0.8 | 18.1 | 0.8 | 1194 | 1202 | 57.3 | 52 | E9-part2 |
| 12-06T20:00 | Rockstar Named the MOVIES Behind GTA 6's Jason a | characters | motion | - | 240 | 215 | 11.4 | 28.4 | 9.3 | 14.0 | 9.3 | 1633 | 1743 | 67.1 | 54 | R10-real-crime |
| 12-07T02:00 | Jason Stole a TANK From the Army in GTA 6 💀 | characters | motion | - | 1215 | 1071 | 22.0 | 28.2 | 0.0 | 10.3 | 0.9 | 508 | 862 | 37.2 | 57 | G1-gameplay-story |
| 12-07T12:00 | Lucia's SECRET Stunt Double in GTA 6 Finally Spo | characters | motion | - | 1456 | 1294 | 16.8 | 23.1 | 0.0 | 7.0 | 1.5 | 1049 | 1055 | 63.6 | 41 | R11-real-person |
| 12-07T17:00 | GTA 6 Keeps SCORE of Jason and Lucia's Love | characters | motion | - | 1285 | 1102 | 20.4 | 22.8 | 0.9 | 7.3 | 3.6 | 908 | 1010 | 58.0 | 44 | E9-part1 |
| 12-07T20:00 | Jason's House in GTA 6 Is Full of MICHAEL's Secr | characters | motion | - | 1456 | 1313 | 23.6 | 20.7 | 0.0 | 9.1 | 3.8 | 1346 | 1410 | 63.0 | 70 | cut-long |
| 12-08T02:00 | Jason's Beach Trip in GTA 6 Was a Total DISASTER | characters | motion | - | 760 | 675 | 12.1 | 30.5 | 0.0 | 3.0 | 0.0 | 977 | 1039 | 49.3 | 40 | G1-gameplay-story |
| 12-08T12:00 | Jason Ran Straight at a PRISON in GTA 6 💀 | characters | motion | - | 1216 | 1055 | 17.6 | 21.3 | 0.0 | 3.8 | 0.0 | 1012 | 1029 | 60.9 | 42 | G1-gameplay-story |
| 12-08T14:00 | Lucia Went Shopping for ONE Jacket in GTA 6 💀 | characters | motion | - | 143 | 122 | 11.2 | 22.1 | 0.0 | 8.2 | 8.2 | 1400 | 1485 | 59.1 | 45 | G1-gameplay-story |
| 12-08T17:00 | One Tree in GTA 6 Boosts Jason and Lucia's LOVE | characters | motion | - | 1195 | 1064 | 12.9 | 32.8 | 8.5 | 30.1 | 35.7 | 1243 | 1325 | 60.3 | 55 | E9-part2 |
| 12-08T20:00 | Jason's Boss in GTA 6 Is BILL From King of the H | characters | motion | - | 131 | 123 | 13.9 | 18 | 0.0 | - | 0.0 | 1171 | 1231 | 60.1 | 64 | R11-real-people |
| 12-09T02:00 | Jason's Friend Cal in GTA 6 Is SNL's DRUNK UNCLE | characters | motion | - | 117 | 106 | 10.9 | 22.4 | 0.0 | - | 0.0 | 1136 | 1228 | 60.4 | 48 | R11-real-people |
| 12-09T12:00 | Lucia's MOM in GTA 6 Is a Hollywood STAR | characters | motion | - | 148 | 366 | 14.8 | 25.6 | 0.0 | 21.9 | 2.7 | 1767 | 2580 | 59.5 | 62 | R11-real-people |
| 12-09T14:00 | Jason Keeps Getting WASTED in GTA 6 💀 | characters | motion | - | 1433 | 1269 | 14.8 | 17 | 0.0 | 5.5 | 0.0 | 926 | 1014 | 52.2 | 51 | G1-fail-cut |
| 12-09T17:00 | Jason Went Treasure Diving in GTA 6 With a SHARK | characters | motion | - | 1181 | 1088 | 13.1 | 33.5 | 0.0 | 6.4 | 0.0 | 1055 | 1094 | 54.9 | 52 | G1-E9-part1 |
| 12-09T20:00 | Jason's Dive Boss in GTA 6 Is a Real SOCA STAR | characters | motion | - | 1259 | 1084 | 14.9 | 22.1 | 0.0 | 8.3 | 2.8 | 930 | 1039 | 58.1 | 55 | R11-real-people |
| 12-10T02:00 | GTA 6's Bank Robber Raul Is a BLUE BLOODS Actor | other | motion | - | 115 | 110 | 9.9 | 33.6 | 0.0 | - | 0.0 | 991 | 1029 | 57.3 | 49 | R11-real-people |
| 12-10T12:00 | Lucia Tried a DRIVE-THRU on a Dirt Bike in GTA 6 | characters | motion | - | 1629 | 1197 | 14.6 | 22.8 | 0.0 | 2.5 | 0.0 | 1138 | 1159 | 44.4 | 75 | G1-gameplay-story |
| 12-10T14:00 | Jason Drove His Car Straight Into the SEA in GTA | characters | motion | - | 317 | 286 | 8.5 | 33.2 | 0.0 | 3.5 | 3.5 | 1443 | 1686 | 52.4 | 52 | G1-E9-part1 |
| 12-10T17:00 | Jason Met His Boss's RIVAL in GTA 6 💀 | characters | motion | - | 1275 | 1021 | 11.5 | 28 | 0.0 | 15.7 | 1.0 | 964 | 1120 | 53.5 | 48 | G1-E9-part2 |
| 12-10T20:00 | Jason Barely TALKS in GTA 6, and Rockstar Says W | characters | motion | - | 1613 | 1204 | 29.9 | 20 | 0.8 | 16.6 | 0.0 | 1988 | 2577 | 57.1 | 82 | R11-real-people |
| 12-11T02:00 | GTA 6's Real Dimez Are REAL Miami Rappers | real world | motion | - | 128 | 114 | 17.6 | 39.3 | 0.0 | 8.8 | 0.0 | 1562 | 2867 | 50.6 | 63 | R11-real-people |
| 12-11T13:30 | Jason Has a SECRET Son in GTA 6 | characters | motion | - | 143 | 118 | 12.0 | 34.5 | 0.0 | - | 0.0 | 1154 | 1216 | 54.6 | 68 | R11-real-people |
| 12-12T02:00 | Jason Picked the WRONG Beach in GTA 6 💀 | characters | motion | - | 146 | 131 | 7.0 | 29 | 0.0 | - | 0.0 | 889 | 945 | 42.4 | 60 | G1-E9-part2 |
| 12-12T12:00 | Lucia Takes Down a Rapper Played by DENZEL CURRY | characters | motion | - | 1347 | 1156 | 16.7 | 19.2 | 0.0 | 12.1 | 0.9 | 931 | 983 | 54.5 | 39 | R11-real-people |
| 12-12T13:30 | The Actor Who Played Mike TYSON Is in GTA 6 | other | motion | - | - | - | - | - | - | - | - | 1181 | 1248 | 57.0 | 53 | R11-real-people |
| 12-12T17:00 | Players Keep Jason FISHING Instead of Finishing  | characters | motion | - | 1430 | 1133 | 22.8 | 24.2 | 0.9 | 36.2 | 0.9 | 1138 | 1152 | 55.5 | 65 | R11-real-people |
| 12-12T20:00 | Rockstar Won't Say If SAM HOUSER Is in GTA 6 | other | motion | - | - | - | - | - | - | - | - | 1489 | 1648 | 59.7 | 52 | R11-real-people |
| 12-12T23:00 | Jason Jumped a BROKEN Bridge in GTA 6 💀 | characters | motion | - | 1277 | 1105 | 14.4 | 23 | 0.0 | 0.9 | 0.0 | 1146 | 1217 | 50.8 | 57 | G1-gameplay-story |
| 12-13T02:00 | Jeremy Irons, the Voice of SCAR, Is a GTA 6 DJ | other | motion | - | - | - | - | - | - | - | - | 1032 | 1109 | 50.7 | 47 | R11-real-people |
| 12-13T12:00 | GTA 6's Lucia BEAT James Bond at the Game Awards | characters | motion | - | 129 | 120 | 11.6 | 33.9 | 0.0 | 8.3 | 0.0 | 1427 | 1490 | 59.9 | 44 | R11-real-people |
| 12-13T13:30 | Jason Walked Right Up to an ALLIGATOR in GTA 6 💀 | characters | motion | - | - | - | - | - | - | - | - | 802 | 971 | 37.8 | 51 | G1-gameplay-story |
| 12-13T14:00 | Jason Took the Game's Flying Tip Too SERIOUSLY i | characters | motion | - | - | - | - | - | - | - | - | 1304 | 1363 | 50.4 | 56 | G1-gameplay-story |
| 12-13T17:00 | GTA 6's Lucia Made a Girls-Only Subreddit EXPLOD | characters | motion | - | 1375 | 1126 | 16.5 | 26.1 | 8.0 | 19.5 | 5.3 | 1619 | 1831 | 51.1 | 51 | R11-real-people |
| 12-13T20:00 | Jason Sank His Truck, Then STOLE a Quad in GTA 6 | characters | motion | - | 132 | 125 | 7.7 | 31.7 | 0.0 | - | 0.0 | 903 | 999 | 48.6 | 35 | G1-gameplay-story |
| 12-14T02:00 | GTA 6's Jason Actor Was LEFT OUT at the Game Awa | characters | motion | - | 1512 | 1171 | 25.4 | 24.7 | 0.0 | 30.7 | 0.9 | 2907 | 3197 | 55.9 | 72 | R11-real-people |
| 12-14T12:00 | GTA 6's Lucia Was Spotted Filming With TRAVIS SC | characters | motion | - | 1159 | 1044 | 13.7 | 18 | 0.0 | 23.0 | 5.7 | 1434 | 1500 | 62.1 | 51 | R11-real-people |
| 12-14T14:00 | Jason Took a Cop's Car MID-CALL in GTA 6 💀 | characters | motion | - | - | - | - | - | - | - | - | 531 | 997 | 46.9 | 44 | G1-gameplay-story |
| 12-14T17:00 | Players Say GTA 6 Treats Lucia WORSE Than Jason | characters | motion | - | 1290 | 1044 | 20.9 | 19.4 | 1.0 | 13.4 | 3.8 | 1220 | 1481 | 65.8 | 44 | R11-real-people |
| 12-14T20:00 | Jason Fought for This Car, Then Just LEFT in GTA | characters | motion | - | - | - | - | - | - | - | - | 252 | 492 | 36.2 | 53 | G1-gameplay-story |
| 12-15T02:00 | Fans Think GTA 6's Jason and Lucia Are DATING fo | characters | motion | - | 134 | 120 | 13.7 | 26.7 | 0.0 | 16.7 | 0.0 | 1198 | 1234 | 58.5 | 66 | R11-real-people |
| 12-15T12:00 | Lana Del Rey's REAL Husband Is in GTA 6 | real world | motion | - | 135 | 122 | 11.5 | 30.6 | 0.0 | 16.4 | 0.0 | 1153 | 1295 | 60.5 | 52 | R11-real-people |
| 12-15T14:00 | Jason Found a FORGOTTEN Plane in GTA 6 💀 | characters | motion | - | 1384 | 1087 | 14.2 | 27.5 | 0.0 | 15.6 | 10.1 | 1151 | 1186 | 56.6 | 51 | G1-gameplay-story |
| 12-15T17:00 | GTA 6's Jason and Lucia Actors Just Got HOLLYWOO | characters | motion | - | 144 | 129 | 16.1 | 20 | 0.0 | 23.3 | 0.0 | 1176 | 1243 | 57.7 | 44 | R11-real-people |
| 12-15T20:00 | Miami Pardoned Pigs Named After GTA 6's JASON an | characters | motion | - | 1167 | 1051 | 13.6 | 22.6 | 1.9 | 17.1 | 1.9 | 1121 | 1306 | 65.5 | 53 | R11-real-people |
| 12-16T02:00 | The Florida Joker Said GTA 6 STOLE His Face. Now | real world | motion | - | 148 | 124 | 20.5 | 22 | 0.0 | 8.1 | 0.0 | 1113 | 1207 | 61.5 | 62 | R11-real-people |

Videos with 24 h numbers: 145 of 147.

**By topic type** (median per video: IG views 24h / YT views 24h / IG avg watch s / n)
- reviews: 1498.0 / 888.5 / 23.6 / n=2
- tech: 1377.5 / 303 / 18.4 / n=8
- other: 1375.0 / 1035.5 / 15.3 / n=35
- drama: 1339 / 295 / 25.9 / n=1
- money: 1320 / 496.5 / 15.3 / n=9
- characters: 1316.5 / 1146 / 15.5 / n=70
- records: 1292 / 314.5 / 20.0 / n=8
- real world: 651.0 / 670 / 16.5 / n=12

**Logo on cover/first screen** (median per video: IG views 24h / YT views 24h / IG avg watch s / n)
- logo: 1338.5 / 1053.5 / 16.9 / n=132
- no logo: 307 / 1.5 / 14.3 / n=13

**By slot (UTC)** (median per video: IG views 24h / YT views 24h / IG avg watch s / n)
- 12:00: 1492.5 / 1199.0 / 17.6 / n=22
- 02:00: 1332.0 / 977 / 16.4 / n=29
- 23:00: 1327 / 263 / 18.7 / n=8
- 14:00: 1312.5 / 952.5 / 14.5 / n=24
- 17:00: 1285.0 / 1121.0 / 16.3 / n=28
- 15:00: 1271 / 1057 / 9.9 / n=1
- 20:00: 1265.0 / 1053.5 / 14.4 / n=28
- 13:30: 795.0 / 1167.5 / 16.2 / n=4
- 11:00: 307 / 1 / 14.8 / n=1

**By length** (median per video: IG views 24h / YT views 24h / IG avg watch s / n)
- >55 s: 1420.5 / 621.5 / 24.1 / n=4
- <45 s: 1313.0 / 1053.5 / 16.3 / n=140
- 45-55 s: 557 / None / 18.7 / n=1

**Format** (median per video: IG views 24h / YT views 24h / IG avg watch s / n)
- old format: 1333.0 / 764.0 / 18.9 / n=33
- story format: 1306 / 1056.0 / 16.2 / n=112

**Opening (E7: motion vs title card)** (median per video: IG views 24h / YT views 24h / IG avg watch s / n)
- card: 1415.0 / 694.0 / 18.9 / n=71
- motion: 1259 / 1137.0 / 14.2 / n=74

**Breakouts (IG reach >= 3,000, i.e. pushed past the first test group):** 0 of 137

**Top 3 (IG 24h):** GTA 6 Lucia Files #2: the Lucia scene yo (2415; hook: "") | GTA 6's Lucia actress was in GTA 5 all a (2259; hook: "") | The REAL Outlaw Couple Behind GTA 6's Ja (2224; hook: "")

**Bottom 3 (IG 24h):** Jason Took the Game's Flying Tip Too SER (None; hook: "") | Jason Took a Cop's Car MID-CALL in GTA 6 (None; hook: "") | Jason Fought for This Car, Then Just LEF (None; hook: "")
<!-- AUTO:END -->


## H1 - Hinglish commentary (started 1 Dec 2026)
- Why: no growth in views per video 21 Nov - 1 Dec (IG median ~1,300-1,500, YT ~1,000); India is a big GTA audience.
- Test: 2-8 Dec, the 14:00 UTC (19:30 IST) Short each day in Hinglish (voice Raunak M), same footage, covers and
  bold formats. Control: the 4 English Shorts of the same days, and the 14:00 slot's English results 22 Nov - 1 Dec.
- First: gta6-vice-portal (2 Dec), Vice City nostalgia. Checked 2 Dec: voice Raunak (job log), captions in Roman
  Hinglish, no "Hinglish captions" warning; cover re-made with a lit Jason face. Publishes 2 Dec 14:00 UTC - numbers from
  the 3 Dec run.
- 3 Dec: gta6-lucia-maa (Lucia's mother's dream, from Rockstar's own character text; family story for Indian viewers).
  Checked 3 Dec: voice Raunak (job log), Roman Hinglish captions on every beat, lit Lucia cover.
- 3 Dec first read (vice-portal, ~17 h): IG views 668, reach 559, watch 9.8 s, skip 35.8 %, 1.8 sends and 17.9 likes per
  1,000, YouTube 115. Same day's English Shorts: reach 1,083-1,159, watch 12.7-22.9 s, YouTube 712-1,260. So far the
  Hinglish Short reaches half as many people on Instagram and ~1/10 on YouTube (n=1; decision stays 9 Dec).
- 4 Dec: gta6-cal-dost ("har group mein ek aisa dost": Jason's conspiracy friend Cal, Rockstar's own lines; ends
  "apne group ke Cal ko bhejo" to test sends).
- 4 Dec read: vice-portal (2 Dec) 624 reach / 438 YouTube at ~41 h; lucia-maa (3 Dec) 263 reach / 243 YouTube at 17 h,
  11.1 s watched, 35.7 % skip, 0 sends. Same days' English Shorts: 1,091-1,688 reach, 944-1,417 YouTube. The Hinglish
  Short reaches about a quarter to a half of the English ones on both platforms (n=2). Unless cal-dost or arthur-dil
  break this, the 9 Dec decision is "stop".
- 5 Dec: gta6-arthur-dil (Rockstar wants Jason and Lucia to feel like Red Dead 2's Arthur; RDR2 is big with Indian
  players).
- Decide on 9 Dec with numbers: views, IG reach, sends per 1,000 reached, YT stayed %, subscribers gained.
- STOPPED 4 Dec (F56): the numbers already said "stop"; arthur-dil dropped, the 14:00 slot goes to M1 memes.


## F38 - pictures that don't show the words (1 Dec 2026, owner complaint)
- Beat-by-beat check of the 1 Dec Shorts (frame at each beat's real time vs its words): ufo-trophy 3/12 beats showed
  what was said; hell-mission ~3/12 and labelled an unrelated man "MEET BEELZEBUB"; lucia-fear 7/7 matched.
- Causes: (1) topics about in-game missions/secrets we have no footage of (only trailers + promo stills), so shots were
  picked for mood; (2) clips shorter than their line ran on into the next, unrelated shots; (3) no check of picture vs
  words before approval.
- Changes: FACT cards (max 3), no run-on, shot-length and name-label rules in the checker, storyboard sheets before
  writing is final, match.jpg after render. Topic choice: prefer what the footage can show.


## Full analysis of 83 GTA Shorts (3 Dec 2026, owner asked; report https://claude.ai/artifact/2Ub8RvrfCP5uPbhCmVUmQk)
Window for comparisons: 70 Shorts published 18 Nov - 1 Dec. Spearman r.
- F39 The wall: 56 of 76 Reels reached 1,000-1,500; only 4 passed 1,500. YouTube median 998; 8 of 77 passed 1,500.
  Daily totals flat since 20 Nov (YouTube 4,500-6,600 views/day, Instagram 4,500-6,800 reach/day) with 5 videos/day.
- F40 Openings: Instagram reach vs skip rate r=-0.53, vs share of the video watched r=+0.62; YouTube views vs
  share still watching at 10 s r=+0.38 (top 10: 89 %, bottom 10: 73 %). First sentence naming Lucia/Jason/the
  actress/Michael/Niko: skip 25 % vs 30 %, YouTube median 1,302 vs 952. Worst: series label first (56 % skip), "GTA 6
  has a secret ..." (39-49 %).
- F41 Titles/slots/length: number in title YouTube median 717 vs 1,040 (18 vs 52 videos); question 694 vs 1,022
  (8 vs 62). 12:00 UTC best (1,243 YouTube, 1,271 Instagram; Lucia videos alone 1,315). 120-150 words best on
  Instagram (1,243); over 150 words YouTube % watched falls to 57 %.
- F42 Topics: Lucia/Jason people videos YouTube median 1,232 (20 videos), real people behind Lucia (actress, real
  couples) 2,367 (5); older-GTA callbacks 1,175 (6); tips 988; hidden secrets 954; real world 904; price/platform 672;
  business/records/reviews 486 (11). All 4 YouTube videos over 2,000 are about Lucia. Search: 14 % of Lucia/Jason
  YouTube views come from search (actress video 54 %), business 2 %. Secrets: 19.7 saves per 1,000 reached (people
  4.2) but 39 % skip, 13 s watched: saves do not buy reach.
- F43 Followers: 70,554 YouTube views -> 39 subscribers (0.6 per 1,000); Instagram 96,421 views -> +9 followers;
  profile link taps 0. "Follow for more GTA 6 secrets" lines: 0.56 vs 0.55 subs per 1,000 (no effect). Likely
  causes (untested): profile says "everyday things" with old non-GTA videos on the grid; no reason to come back.
- R11 (from 4 Dec scripts): 3 of 5 daily Shorts about Lucia/Jason as people (actors, relationship, past, choices); at
  least 1 a week about a real person behind a character; no business/price/sales/records unless huge and about a
  person; no secrets we have no footage of. First sentence names the person and the surprise. Titles are statements
  with a name: no numbers, no questions (checker refuses both for new scripts). Strongest Lucia video at 12:00 UTC.
  120-150 words. Judge by skip rate + share watched (Instagram) and 10-second hold (YouTube), not saves.
- E9 status (4 Dec): part 1 = gta6-just-friends (5 Dec 17:00 UTC); part 2 on 6 Dec 17:00 UTC pays it off with Rupert
  Humphries' answer (Game Informer). Baseline before E9: YouTube subscribers 82 (4 Dec; +8 since 1 Dec, ~0.6 per 1,000
  views), Instagram followers 14 (+0 since 2 Dec). Control: the other 4 Shorts of each day.
- E9 "Part 2 tomorrow" (from 4 Dec run, 7 days): 1 Short a day is part 1 or part 2 of a Lucia/Jason story. Part 1
  ends on the open question + "Part 2 tomorrow, same time"; part 2 opens by naming part 1 in its first sentence (no
  series label first). Measure: subscribers + Instagram followers gained per 1,000 views on E9 days vs before, and
  part 2 views vs part 1. Control: the other 4 Shorts.
