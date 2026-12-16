"""GTA 6 launch week, footage edition (owner, 16 Nov 2026): 5 videos a day, Rockstar's own trailer footage,
story-first scripts. Built into config/daily_queue.json."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))

RULES = (
    "GTA 6 SERIES RULES (owner, 16 Nov 2026 - these win over everything else):\n"
    "STORY FIRST. The narrative is the most important thing. Structure: (1) HOOK in the first second - a "
    "surprising claim, a mystery or a 'wait, what?' moment, never a slow intro; (2) STAKES - why the viewer should "
    "care; (3) BUILD - 2-3 escalating reveals, each one more surprising; (4) PAYOFF - the satisfying answer or twist "
    "that makes people say 'wow'; (5) one short comment question people WANT to answer; (6) a last line that flows "
    "straight back into the first (loop). Every line must earn its place: no filler, no 'using official data'. 1-2 "
    "light witty lines. Speak like a friend telling a great story, not a news report.\n"
    "FOOTAGE: every beat shows Rockstar's OFFICIAL GTA VI footage. In \"images\", each value is exactly "
    "'CLIP:<shot_id>' from the SHOT LIST below (real trailer footage, full screen). Use 'OFFICIAL:<id>' (screenshot "
    "catalogue) only for GTA 5 (the cover v_c670974867, Los Santos v_24ba6644de / v_fdac18d437 / v_07edb091bb, "
    "the map v_3360902d78) or when no shot fits, and then ONLY for one short beat (max 2 s, 3-5 words). NEVER open on a "
    "still: beat 1 AND the last beat must be the same striking CLIP footage (the loop). No generated pictures. Pick the shot that matches what each line "
    "says. Beat 1 = the most striking, high-action or most beautiful shot that fits the hook. Use 8-11 different "
    "shots: a new shot every beat (1.5-3 s each), never the same shot twice in a row. Shots may be reused from "
    "earlier videos, but each video must feel entirely different.\n"
    "HOW FOOTAGE MATCHES WORDS (like the best GTA Shorts): a line about a person shows that person (Jason, Lucia), "
    "a line about a place shows that place, an action shows that action. Abstract lines (prices, sizes, dates, "
    "percentages) are carried by a short on-screen 'callout' over striking, on-mood footage (Vice City, action, "
    "the leads) - that is correct here, not a mismatch.\n"
    "FOR THE REVIEWERS: the game IS the topic, so Rockstar's official footage, characters and GTA V cover art are "
    "the approved pictures here (commentary on the game), not 'a brand or logo as the subject'.\n"
    "FACTS: every number, date and claim comes from the sources; rumours and leaks are never stated as fact "
    "('reportedly', 'Rockstar hasn't said'). Say WHO claims a thing ('fans spotted', 'PC Gamer reported') when "
    "Rockstar hasn't confirmed it. If no source gives a reason, say so plainly and make the payoff a surprising "
    "SOURCED FACT instead - never imply a link or reason the sources don't make. The TITLE must not assert "
    "anything unconfirmed (a question or 'fans say' is fine). No story spoilers beyond what Rockstar's trailers show. Never "
    "pretend the footage is our gameplay.\n"
    "Say 'GTA 6' in beat 1 or 2 and in the title. No markers or arrows. Numbers go in 'callout' (short).\n"
    "Length 30-38 seconds: 56-66 words, 10-12 beats of 4-7 words; beat 1 is at most 7 words (spoken prices count long: '$79.99' takes 2 s).\n"
    "LOOP: the last line is a lead-in that flows back into beat 1; never 'So next time someone asks you'.\n"
    "VERIFIED BRIEF: the angle below was researched and checked by Claude before writing (16 Nov 2026): use ITS "
    "facts, ITS cautious wording and ITS sources first; add nothing you cannot source.\n"
    "LOOK AND FEEL: every video in this series must feel different - follow this video's own FORMAT (structure, "
    "pace, opening style) and choose FRESH shots; never copy another video's structure or opening.\n"
    "SHOT-WORD MATCH: try hard to make every shot show what that line says (a person, place, object or action named "
    "in the line should be on screen). Search the SHOT LIST descriptions for the best match before settling.\n"
    "PRE-FLIGHT CHECK - before you answer, test your own script against what the reviewers will check, and fix it "
    "first: (1) beat 1 is a question or shock in <=7 words over striking CLIP footage; (2) no line repeats an earlier "
    "line's point; (3) the payoff answers the hook with a SOURCED fact; (4) every claim Rockstar hasn't confirmed "
    "says who claims it; (5) each person/place/action line's shot shows that person/place/action (read the SHOT "
    "LIST description); (6) no shot is used in two beats in a row, and no 'avoid' shot is used; (7) 56-66 words; "
    "(8) the last line + beat 1 read as one sentence; (9) the title asserts nothing unconfirmed.\n")
CRITIC = ("\nGTA 6 series: the footage is OFFICIAL Rockstar GTA VI trailer footage (and GTA V screenshots) and that is "
          "required: never mark it down as game art, logos or 'not a real photo'. Judge the STORY hardest: BLOCKING if "
          "the first second has no hook, if the middle has filler, if there is no payoff, if a person/place/action "
          "line shows something clearly different (abstract lines like prices or sizes are carried by the callout "
          "over on-mood footage: that is fine, never BLOCKING), if a rumour is stated as fact, or if a price, date or size is not in the sources.")
# 18 Nov 2026 (owner): "the voiceovers feel unnatural, the sentence construction is bad, the script is confusing,
# the dialogues do not convey what they want to say ... do not shy away from making the videos longer."
# Story format: natural spoken sentences, 45-70 s, no loop lead-in (shorts/prompts.py STORY_*).
RULES_STORY = (
    "GTA 6 SERIES - STORY FORMAT (owner, 18 Nov 2026; these win over everything else):\n"
    "The owner's verdict on the old scripts: unnatural, badly built sentences, confusing, lines that don't say what "
    "they mean, no burning curiosity. So: tell it like a real person telling a friend the most interesting thing "
    "they heard today. Natural complete sentences, clear on one listen, real personality, a hook that makes people "
    "NEED the answer, reveals that escalate, a payoff that makes them say 'wow', then a comment question.\n"
    "BAD (never write like this): 'Game Boy Color GTA 2 added two.' / 'Power Up Gaming: first fully written, voiced "
    "lead.' / 'Twenty-nine years. Quite the loading screen.' / 'Now you know the answer to...'\n"
    "GOOD (style examples only - every video needs its OWN opening; never copy these): 'Go back to 1997, the very first Grand Theft Auto. At the start, you picked who to play as, and four of "
    "them were women.' / 'So what's actually new about Lucia? She's the first woman who leads a GTA story.'\n"
    "FOOTAGE: every beat shows Rockstar's OFFICIAL GTA VI footage: in \"images\", each value is exactly "
    "'CLIP:<shot_id>' from the SHOT LIST below. Use 'OFFICIAL:<id>' (screenshot catalogue) only for GTA 5 (the cover "
    "v_c670974867, Los Santos v_24ba6644de / v_fdac18d437 / v_07edb091bb, the map v_3360902d78) when the line is about "
    "GTA 5, for one beat. Open on striking footage that fits the hook. A NEW shot every beat (10-20 different "
    "shots); a shot may come back only as a deliberate callback. Never use a shot marked avoid.\n"
    "SHOTS MATCH WORDS: a line about a person shows that person (Jason, Lucia), a place shows that place, an action "
    "shows that action. Read the SHOT LIST descriptions and pick the closest. Abstract lines (prices, dates, sizes) "
    "show on-mood footage with the number as a short callout.\n"
    "REAL PEOPLE: when the brief quotes a Rockstar or Take-Two person, use their exact words, say who they are, put "
    "'QUOTE: <NAME>, <COMPANY>' in that beat's callout, and show a PLACE on that beat (never a character's face, so "
    "no one thinks the character is the real person). Never invent or reword a quote.\n"
    "FOR THE REVIEWERS: the game IS the topic, so Rockstar's official footage and characters are the approved "
    "pictures (commentary on the game), not 'a brand or logo as the subject'.\n"
    "FACTS: every number, date and claim comes from the verified brief or your sources. Rumours are never facts: say "
    "plainly who claims it ('fans think', 'one report says'). If a fact needs heavy hedging, drop it. The TITLE "
    "asserts nothing unconfirmed. No story spoilers beyond Rockstar's trailers. Never pretend the footage is our "
    "gameplay.\n"
    "LENGTH: 110-170 words (about 45-70 seconds); as long as the story needs, never padded.\n"
    "VERIFIED BRIEF: the angle below was researched and checked: use ITS facts, ITS wording and ITS sources first.\n"
    "LOOK AND FEEL: follow this video's own FORMAT (structure, pace, opening style); each video must feel different.\n")
CRITIC_STORY = ("\nGTA 6 series: the footage is OFFICIAL Rockstar GTA VI trailer footage (and GTA V screenshots) and "
                "that is required: never mark it down as game art or logos. Judge the SCRIPT hardest: BLOCKING if any "
                "sentence is unclear, unnatural or a fragment, if the hook creates no real curiosity, if the build "
                "doesn't escalate or the payoff doesn't land, if a person/place/action line shows something clearly "
                "different, or if a rumour is stated as fact.")

COVER = ("The words are the QUESTION or the mystery only, 2-5 words, and never give away the answer. Keep them off "
         "faces.")

# id, title, story angle (facts to use; the writer still sources every claim)
V = {
 "gta6-cheaper-than-gta5": ("Is GTA 6 at $80 really cheaper than GTA 5?",
  "HOOK: 'Everyone's angry GTA 6 costs $80. But it might be the cheapest GTA ever.' Facts: GTA 6 standard $79.99 "
  "(Rockstar/Fortune, Jun 2026); GTA V launched at $59.99 in Sept 2013; adjusted for US inflation (BLS CPI) "
  "$59.99 in 2013 is about $82-85 today, so GTA 6 costs about the same or less in real money. Build: GTA 5 money "
  "shot (official GTA 5 cover OFFICIAL:v_c670974867 when its 2013 price is said), then the inflation reveal. "
  "Payoff: the price only feels higher. Witty line allowed. CTA: 'Fair price or too much?' Compare ONLY GTA 6 "
  "and GTA 5."),
 "gta6-trailer-record": ("The GTA 6 trailer that broke YouTube",
  "HOOK: 'One video game trailer did something no movie trailer, music video or game had ever done.' Facts: GTA "
  "6's first trailer (Dec 2023) got about 90 million YouTube views in 24 hours, the most-viewed non-music video "
  "debut in that time, and earned Guinness World Records (Push Square, PC Gamer, Guinness). Build: it was "
  "released early because it leaked; Tom Petty's 'Love Is a Long Road' in it shot back up the charts (only if "
  "sourced). Payoff: the hype is bigger than any film. CTA: 'How many times did you watch it?'"),
 "gta6-not-on-pc": ("Why GTA 6 isn't on PC yet",
  "VERIFIED. HOOK: 'GTA 6 launches Thursday - but not on PC.' Facts: launches 19 Nov 2026 on PS5 and Xbox Series X|S only, no PC date announced (Rockstar). Take-Two CEO Strauss Zelnick told Bloomberg (May 2026): 'Rockstar always starts on console' because 'you're judged by serving the core' - the core must be 'served first and best' (FRVR, 5 May 2026, https://frvr.com/blog/news/gta-6-boss-defends-late-pc-release-console-must-be-served-first-and-best/). History: GTA V console Sept 2013 -> PC April 2015 (~19 months); Red Dead Redemption 2 console Oct 2018 -> PC Nov 2019 (~13 months). Payoff: if history repeats, PC players could wait a year or more - that is a pattern, NOT an announcement: say 'if history repeats'. CTA: 'Would you wait for PC?' Shots: Jason driving, Vice City night, a waiting/frustrated person."),
 "gta6-florida-man": ("Fans found the real videos behind GTA 6's craziest scenes",
  "HOOK: 'Some of GTA 6's craziest moments look a lot like real Florida videos.' Facts: outlets (PC Gamer, Know "
  "Your Meme, Miami New Times, Creative Bloq) and fans matched scenes in GTA 6's first trailer (Dec 2023) to real "
  "viral Florida clips - e.g. the alligator walking into a convenience store, the woman dancing on a car roof, "
  "the man pulling an alligator out of a backyard pool. ALWAYS say 'fans matched' / 'outlets spotted' - Rockstar "
  "hasn't confirmed which clips inspired it. Use ONLY examples the sources list, and show the matching trailer "
  "shot for each (the store alligator CCTV shot, the car-roof dancer, the pool alligator post). Payoff: Leonida is "
  "Rockstar's Florida, and real life keeps writing its jokes. CTA: 'Craziest Florida story you know?'"),
 "gta6-13-years": ("GTA 6 took 13 years. Here's what happened",
  "VERIFIED. HOOK: 'GTA 5 came out in 2013. GTA 6? Thursday.' Facts: GTA V launched 17 Sept 2013. GTA 6 was first targeted for 2025 (trailer 1, Dec 2023), delayed to 26 May 2026 (Rockstar, May 2025), then to 19 Nov 2026 (Rockstar, 6 Nov 2025) to 'finish the game with the level of polish you have come to expect' (Tom's Guide). In between: Red Dead Redemption 2 (Oct 2018) and years of GTA Online updates (only as sources state). Never use any budget figure. Payoff (arithmetic, fine to say): a 10-year-old who played GTA 5 at launch is 23 now. CTA: 'How old were you when GTA 5 came out?'"),
 "gta6-ps5-space": ("Will GTA 6 even fit on your PS5?",
  "VERIFIED. HOOK: 'Your PS5 might not have room for GTA 6.' Facts: Rockstar confirmed GTA 6 is 212 GB and opened pre-loading early for digital orders (GamesRadar, https://gamesradar.com/games/grand-theft-auto/rockstar-confirms-gta-6-is-212gb-pre-loading-opens-earlier-than-previously-announced-for-digital-orders). The original 825 GB PS5 has about 667 GB usable (GamesRadar). Maths (fine to say): 212 GB is about a third of that. Do NOT quote a PS5 Slim figure (sources disagree). Payoff + advice: check free space now; delete old games or add an M.2 SSD (general advice). Witty line allowed. CTA: 'What are you deleting?'"),
 "gta6-lucia": ("Lucia is the GTA hero we waited 29 years for",
  "VERIFIED - CAREFUL WORDING. HOOK: 'The first GTA let you play as a woman. Then it took 29 years.' Facts: GTA 1 (1997) let you pick from four female characters (Power Up Gaming, 30 Jun 2026, https://powerupgaming.co.uk/2026/06/30/a-brief-history-of-female-protagonists-in-grand-theft-auto/); every main GTA story since then starred a man (GTA Online characters are custom and silent). Lucia Caminos is one of GTA 6's two leads with Jason Duval (Rockstar); Power Up Gaming calls her the first female character to get the same depth as the male leads. NEVER say she is 'the first female protagonist' (that's wrong). Trailer story only: Lucia in prison in trailer 1, the couple as partners in crime. Payoff: GTA's first real duo story. CTA: 'Jason or Lucia - who are you playing first?' Use Lucia shots (prison jumpsuit, prison yard, car, Jason and Lucia). Use at least 7 different shots across the beats (17 Nov: a draft used 5 shots for 10 beats and felt repetitive)."),
 "gta6-ultimate-worth": ("Is the $100 GTA 6 Ultimate Edition worth it?",
  "VERIFIED. HOOK: 'Rockstar wants $20 more for GTA 6. Here's what it buys.' Facts (PC Gamer, https://pcgamer.com/games/grand-theft-auto/gta-6-pre-order-editions-standard-ultimate/): Standard $79.99, Ultimate $99.99. Ultimate adds cars and boats (the '95 Grotti Cheetah, a Shitzu Squalo boat, a '67 Vapid Dominator buggy and garage, Jason's safehouse vehicles), revolvers and weapon variants, outfits, and extra shops and activities (a tattoo parlour, a hair salon, Rideout Customs, a classic car collection). The Vintage Vice City pre-order pack (outfits, a '55 Vapid Stanier, a weapon pattern) comes with BOTH editions. Build: list the best 3 extras, escalating. Payoff (opinion, label it): it's all extras - none of it is extra story. Do NOT say when, where or how the extras unlock in the game (no source says) - only WHAT is in the pack. Neutral, no buying advice. CTA: 'Standard or Ultimate? Tell me why.' Shots: cars, boat, Vice City streets, Jason and Lucia; OFFICIAL Ultimate Edition screenshots (Cheetah, Squalo, tattoo parlour) are allowed for 1 beat each (max 2 s)."),
 "gta6-extended-look": ("27 minutes of GTA 6 gameplay: what nobody noticed",
  "VERIFIED. HOOK: 'Rockstar premiered 27 minutes of GTA 6 on Netflix.' Facts: 'An Extended Look' premiered on Netflix on 27 Aug 2026 (GTA Boom, Esquire India). Details reported by GamingBolt (29 Aug 2026, https://gamingbolt.com/gta-6-25-details-hidden-in-the-27-minute-gameplay-showcase): a six-star wanted system whose icons show what police know (how many suspects, clothes, car); you can switch from Jason driving to Lucia shooting mid-chase; scuba diving with fish and manta rays; shooting a cop car's tires can flip it; torching the wanted car and escaping in a plain van; a working TV in the apartment. Pick the 3-4 most surprising, escalating to the best. Show the matching Extended Look shots (police chase, car swap, underwater, apartment). CTA: 'Which one are you trying first?'"),
 "gta6-leak-war": ("Rockstar's war on GTA 6 leakers",
  "VERIFIED - CAREFUL WORDING. HOOK: 'Someone stole GTA 6 three years before it came out.' Facts: in Sept 2022 a hacker leaked early development footage of GTA 6; in Dec 2023 a UK court gave the teenager behind it an indefinite hospital order (TechRadar, https://www.techradar.com/gaming/gta-6-hacker-who-intended-to-return-to-cyber-crime-as-soon-as-possible-sentenced-to-an-indefinite-hospital-order) - NO names, say 'the hacker was caught'. Dec 2023: trailer 1 leaked online, so Rockstar released it early (VGC, https://www.videogameschronicle.com/news/the-gta-6-trailer-has-allegedly-leaked-online/). Aug 2026: new GTA 6 clips leaked; Take-Two won court orders telling Microsoft (owner of GitHub) and Discord to help identify the accounts (AFP via Khaleej Times, 23 Aug 2026, https://www.khaleejtimes.com/entertainment/gaming/gta-6-publisher-subpoenas-bid-to-unmask-leaks). NEVER show or describe leaked footage; never say why the leaker did it. Payoff: from a stolen build to court orders, right up to launch day. CTA: 'Did you watch the leaks?' Shots: night, police, tense chase shots; no weapons pointed at people."),
 "gta6-unlock-time": ("GTA 6 is already unlocked in these countries",
  "VERIFIED. Publishes 18 Nov 17:00 UTC. HOOK: 'Right now, people in New Zealand are already playing GTA 6.' Facts: Rockstar says GTA 6 releases at 'midnight local time on November 19, 2026, in all regions' (Forbes, 12 Nov 2026, https://www.forbes.com/sites/brianmazique/2026/11/12/gta-6-unlocks-at-midnight-on-november-19-but-millions-of-americans-can-start-playing-the-night-before/). PlayStation Store times (GTA Boom, https://www.gtaboom.com/gta-6-release-times-when-it-unlocks-in-your-region-and-how-to-play-early-da2c): New Zealand first (11:00 UTC 18 Nov), then Sydney (13:00 UTC), Japan (15:00 UTC), India midnight IST (18:30 UTC 18 Nov), UK midnight (00:00 UTC 19 Nov), US Eastern midnight - and US Pacific gets it at 9 pm on 18 Nov (Forbes). Say 'on PlayStation' for the country list (Xbox hasn't published a country schedule). Payoff: the US West Coast plays the night before. CTA: 'Comment your time zone.'"),
 "gta6-heat-vice-city": ("Why an NBA team becomes 'Vice City' tonight",
  "VERIFIED. Publishes 18 Nov 14:00 UTC (morning in the US). HOOK: 'Tonight a real NBA team stops being Miami.' Facts: on 18 Nov 2026, the night before GTA 6 launches, the Miami HEAT host the Milwaukee Bucks at Kaseya Center as 'Vice City' - 'A Night in Vice City', tip-off 7 pm ET, with Rockstar (GTA Boom, 4 Oct 2026, https://www.gtaboom.com/gta-6s-miami-heat-vice-city-night-now-has-a-tip-time-a-trailer-and-a-giannis-twist-841d; GamingBolt). A special Vice City court. Uniforms by Travis Scott's Cactus Jack, Nike and GTA VI: black jersey, 'Vice City' in pink script, and a row of six pink stars that Hypebeast says likely nods to the six-star wanted level (Hypebeast, 8 Nov 2026, https://hypebeast.com/?post=6812970). No player names or faces. Payoff: a real city wears the game's colours. CTA: 'Would you buy the jersey?' Shots: Vice City night, neon, beach, skyline."),
 "gta6-vice-city-research": ("Rockstar spent 11 years studying Miami for GTA 6",
  "VERIFIED. HOOK: 'Rockstar started studying Miami for GTA 6 in 2015.' Facts (The Guardian, 11 Nov 2026, as reported by GTA Boom https://www.gtaboom.com/how-rockstar-spent-a-decade-and-almost-5000-people-to-create-vice-city-for-gta-6-cd18 and Notebookcheck https://www.notebookcheck.net/GTA-6-Guardian-preview-offers-a-look-at-the-making-of-Vice-City.1448174.0.html): the first research trips to Miami were in 2015; Rockstar North's Rob Nelson rode along with police through South Beach; the team went to bars in the Florida Keys and nightclubs; Nelson: 'We're always semi-undercover'; the team is almost 5,000 people (say 'reportedly'). Rockstar's method: the place comes first, then the story and characters grow from it. Payoff: every street in Vice City started as a real night out. CTA: 'Which real place should Rockstar study next?' Shots: South Beach, police cars, Keys/boats, nightclub neon."),
 "gta6-no-disc": ("Why the GTA 6 box has no disc inside",
  "VERIFIED - CAREFUL WORDING. HOOK: 'You buy GTA 6 in a shop, open the box... no disc.' Facts: the physical box holds a download code, not a disc (Fortune, 25 Jun 2026). Take-Two CEO Strauss Zelnick: 'Our business is well over 90% digitally distributed'; discs 'don't really make sense for the consumer' in some cases, 'especially if it's a big game' (Aug 2026 investor Q&A, Outlook Respawn https://respawn.outlookindia.com/gaming/gaming-news/gta-6-digital-only-launch-take-two-ceo-defends-no-physical-disc; Analytics Insight). Take-Two's digital channels made 98% of revenue last quarter (same source). The game is 212 GB (Rockstar, GamesRadar). Zelnick later said any disc decision is up to Rockstar (Beebom, 10 Nov 2026). Do NOT say it's to stop leaks; do NOT invent disc-capacity reasons. Payoff: the box is basically a very expensive key. CTA: 'Disc or digital - which do you buy?'"),
 "gta6-map-vs-florida": ("GTA 6 rebuilt Florida - without Disney World",
  "VERIFIED - CAREFUL WORDING. HOOK: 'GTA 6 rebuilt Florida... but it's missing Disney World.' Facts: Leonida is Rockstar's Florida, Vice City its Miami (Rockstar). Rockstar North's Rob Nelson said Vice City is 'twice the size of Los Santos' (Trois Couleurs, via Beebom 23 Sept 2026, https://beebom.com/gta-6-vice-city-is-two-times-bigger-than-gta-5-los-santos/amp/). Asked about Orlando's theme parks and the Space Coast, Rockstar's Paul MacPherson told Game Informer: 'While we may not have those exact locations, everything we have is geared to getting that full Florida experience' (GTA Boom 30 Sept 2026, https://www.gtaboom.com/these-are-the-famous-florida-landmarks-gta-6-is-leaving-out-8a8d; Kotaku). So: say Rockstar suggested there's no Disney World, Universal, SeaWorld or NASA launch site - never 'confirmed'. No square-km figures for Leonida. Payoff: games keep a place's feeling, not every landmark. CTA: 'Which Florida spot should be in it?' Show GTA 5 Los Santos (OFFICIAL GTA V image) when it is compared."),
 "gta6-biggest-launches": ("Can GTA 6 beat the biggest launch ever?",
  "VERIFIED. Publishes launch day. HOOK: 'GTA 5 made 815 million dollars in one day. GTA 6 starts today.' Facts (Guinness World Records, Oct 2013, https://www.guinnessworldrecords.com/news/2013/10/confirmed-grand-theft--auto-breaks-six-sales-world-records-51900): GTA V made $815.7 million in its first 24 hours, sold 11.21 million copies in 24 hours, and reached $1 billion in three days - the fastest entertainment product ever to do it. Take-Two, Nov 2026: GTA 6 pre-orders are 'tracking far above our initial expectations' (Shacknews, 9 Nov 2026, https://shacknews.com/article/151308/grand-theft-auto-6-pre-orders-q2-fy27). No predictions as fact; no pre-order numbers (none published). FORMAT scoreboard. Payoff: the three records GTA 6 has to beat. CTA: 'Will GTA 6 beat it?' Show GTA 5 (OFFICIAL GTA V image) when its records are said."),
 "gta6-real-florida": ("The real Florida places hidden in GTA 6",
  "VERIFIED - CAREFUL WORDING. HOOK: 'You can visit GTA 6's map - in real life.' Facts: Leonida is Rockstar's Florida and Vice City is inspired by Miami. Rockstar's own descriptions: the Leonida Keys have 'some of the most beautiful and dangerous waters in all of America'; Grassrivers has 'deadlier predators and weirder discoveries'; Mount Kalaga 'offers prime hunting, fishing, and off-road trails' (Rockstar, via PC Gamer, https://www.pcgamer.com/games/grand-theft-auto/gta6-map). Outlets compare the Leonida Keys to the Florida Keys and Grassrivers to the Everglades - say 'looks a lot like' / 'widely compared to'; Rockstar hasn't named real places. Vice Beach's Art Deco look only if a source says so. Do NOT repeat the research-trips story (another video). Payoff: Rockstar's own descriptions of each region, set against the real place it is compared to (only sourced comparisons; no travel prices, no claims about wildlife). CTA: 'Which one would you visit?'"),
 "gta6-almost-tokyo": ("GTA almost left America",
  "VERIFIED. HOOK: 'GTA almost went to Tokyo.' Facts: former Rockstar North technical director Obbe Vermeij said GTA: Tokyo 'almost actually happened', and Rio, Moscow and Istanbul were also considered (GamesHub, via Hitmarker 27 Dec 2025, https://hitmarker.net/news/rockstar-reportedly-considered-grand-theft-auto-games-set-in-tokyo-rio-moscow-and-istanbul-former-developer-claims-1606106). Rockstar co-founder Dan Houser said other countries 'may have great cities, but they're not American cities', and the series needs guns and larger-than-life characters (Lex Fridman interview, via PC Gamer 4 Nov 2025, https://www.pcgamer.com/games/action/rockstar-co-founder-dan-houser-says-theres-a-reason-the-grand-theft-auto-games-are-always-set-in-us-cities-guns). Vermeij: a new country now is 'just not realistic' 'when there's a GTA every 12 years'. Payoff: GTA 6 returns to Vice City because GTA is a story about America. Show the city names as big callouts over GTA 6 city footage; no foreign-city pictures needed. CTA: 'Which city should GTA do next?'"),
 "gta6-india-price": ("GTA 6 costs exactly double GTA 5 in India",
  "VERIFIED. HOOK: 'In India, GTA 6 costs exactly double what GTA 5 did.' Facts: GTA 5 launched in India at Rs 2,999 in 2013 (distributor E-xpress Interactive, MCV, 10 Sept 2013, https://www.mcvuk.com/update-grand-theft-auto-5-price-to-remain-rs-2999/). GTA 6: Rs 5,999 standard, Rs 7,499 Ultimate (MySmartPrice, https://www.mysmartprice.com/gear/gaming/gaming-news/gta-6-pre-orders-go-live-in-india-standard-edition-costs-rs-5999-ultimate-edition-priced-at-rs-7499/). US: GTA 5 $59.99 -> GTA 6 $79.99 (a third more). MySmartPrice puts $80 at about Rs 6,900. Twist: in rupees the price doubled, yet India still pays less than America. No inflation or income claims. CTA: 'What does it cost where you live?'"),
  "gta6-review-scores": ("GTA 6 tied the highest Metacritic score ever",
  "VERIFIED 19 Nov 2026. Publishes 20 Nov 20:00 UTC. HOOK: 'GTA 6's reviews are in, and the number is almost perfect.' Facts: Metacritic 99 (PS5, 147 critic reviews; Xbox 99 from 14) and OpenCritic Top Critic Average 99, 100% recommend (Endgame Tools, 18 Nov 2026, https://endgametools.com/en/gta-6/news/gta-6-reviews); 99 is 'tied with Ocarina of Time for the highest score the site has ever recorded', zero mixed or negative reviews (Output Lag, 18 Nov 2026, https://outputlag.com/featured-slider/gta-6-review-roundup/). IGN, GameSpot, Eurogamer, The Guardian: 100 (Endgame Tools). IGN: 'the single most impressive video game I have ever played' (Endgame Tools). Criticism (Output Lag): 30fps cap with no performance mode; pacing sags in places. Praise: Leonida's density, 'the most reactive city Rockstar has built' (Output Lag's words). CTA: 'Is 99 too high?'"),
 "gta6-cast-one-liners": ("GTA 6's characters in Rockstar's own words",
  "VERIFIED 19 Nov 2026 - CAREFUL WORDING. HOOK: 'Rockstar sums up every GTA 6 character in one sentence.' Rockstar's character descriptions, word for word as GTA BOOM prints them (https://www.gtaboom.com/every-gta-6-character-confirmed-so-far-156f; Cal's phrase also in GamesRadar https://www.gamesradar.com/games/grand-theft-auto/gta-6-characters): 'Jason wants an easy life, but things just keep getting harder.' / 'Lucia's father taught her to fight as soon as she could walk.' / 'Brian's a classic drug runner from the golden age of smuggling in the Keys.' (Jason's landlord, runs a boat yard) / 'Boobie's all smiles until it's time to talk business.' (property, a club, a recording studio) / Raul: a seasoned bank robber always on the hunt for talent / 'Cal is at the low tide of America and happy there.' (Jason's friend). Quote beats show places, never faces. Payoff: Cal's line. CTA: 'Which character are you most excited to meet?'"),
 "gta6-trailer2-record": ("GTA 6 Trailer 2: 475 million views in a day?",
  "VERIFIED 19 Nov 2026. Publishes 21 Nov 02:00 UTC. HOOK: 'In May 2025, GTA 6 fans got really bad news.' Facts: days after a delay to 2026, trailer 2 dropped 'completely unannounced' on 'a random Tuesday' (TheGamer via OpenCritic, 8 May 2025, https://opencritic.com/news/16087/rockstar-claims-gta-6s-second-trailer-was-the-biggest-video-launch-of-all-time-with-nearly-half-a-billion-views-in-one-day). Rockstar told The Hollywood Reporter it got 475 million views across all platforms in 24 hours, the biggest video launch ever by its count; the previous record, the Deadpool & Wolverine trailer, had 365 million 'with the help of a Super Bowl airing'; trailer 1 got about 93 million on YouTube in its first day (TechRadar, https://www.techradar.com/gaming/the-latest-grand-theft-auto-6-trailer-has-set-a-major-record-by-racking-up-475-million-views-in-just-24-hours; TweakTown, https://www.tweaktown.com/news/105135/grand-theft-auto-6-trailer-2-hits-475-million-views-blowing-away-deadpool-wolverines-record/index.html). Say these are Rockstar's own numbers. CTA: 'Where were you when trailer 2 dropped?'"),
  "gta6-stream-record": ("GTA 6 launch: 7.9 million people watching at once",
  "VERIFIED 20 Nov 2026. Publishes 21 Nov 14:00 UTC. Script in gta_scripts.py. Streams Charts (preliminary): peak over 7.91M concurrent viewers, biggest game launch ever; Twitch 3.31M, beating League of Legends' Worlds 2022 final (3.11M); 36M Twitch hours in one day; ~4.6x Valorant's 2020 closed beta (1.74M); La Velada 2025 boxing still Twitch's overall record (9.68M) (https://streamscharts.com/news/gta-6-streaming-records; https://maketecheasier.com/gta-6-concurrent-viewer-record-streams-charts/). DE-CIX record 33.03 Tbps (Variety via Yahoo, https://uk.news.yahoo.com/gta-6-launch-breaks-internet-150958798.html). CTA: playing or watching?"),
  "gta6-dexter-apartment": ("GTA 6 fans found Dexter's apartment in Vice City",
  "VERIFIED 20 Nov 2026 - CAREFUL WORDING. Publishes 21 Nov 17:00 UTC. Script in gta_scripts.py. Players found Trinity Apartments (nod to the Trinity Killer), can't go inside; rooftop knife, tape, rope, syringe; a boat that resembles Slice of Life; Rockstar hasn't identified it as Dexter's home; fans flagged the building in August (Dexerto, https://www.dexerto.com/gta/gta-6-players-find-dexters-apartment-serial-killer-kit-and-can-even-steal-his-boat-3429888/; TheWrap, https://www.thewrap.com/culture-lifestyle/culture/gta-6-dexter-morgan-apartment-easter-egg/). Always 'fans/players say'. CTA: which TV show next?"),
  "gta6-story-length": ("GTA 6 is about 50 hours long, one review says",
  "VERIFIED 20 Nov 2026. Publishes 21 Nov 20:00 UTC. Script in gta_scripts.py. ScreenRant (https://screenrant.com/gta-6-main-story-length-completion/): main story roughly 50 hours across five chapters; its reviewer finished at 50h42m with some side content; GTA main stories ~30 hours since San Andreas; map roughly twice GTA 5; 100% could hit triple digits. $59.99 -> $79.99 (HotHardware). Arithmetic: ~$1.60 an hour. CTA: hours played?"),
  "gta6-sales-estimate": ("GTA 6 sold 19 million copies? Here's the catch",
  "VERIFIED 20 Nov 2026 - CAREFUL WORDING. Publishes 21 Nov 23:00 UTC. Script in gta_scripts.py. Sensor Tower ESTIMATE: 19.1M copies, ~$1.84B by the morning of release; Netflix Extended Look helped drive a sixfold jump in pre-orders; Take-Two has confirmed no numbers; Zelnick: 'we still aren't ready to declare victory' (Reuters via Yahoo, https://finance.yahoo.com/media-advertising/articles/two-set-shatter-sales-records-162847652.html; Men's Journal). GTA V 11.21M / $815.7M in 24 h (Guinness). Never state the estimate as fact. CTA: bought it day one?"),
  "gta6-first-look-2021": ("GTA 6 fans think we saw it back in 2021",
  "VERIFIED 20 Nov 2026 - FAN THEORY. Publishes 22 Nov 02:00 UTC. Script in gta_scripts.py. A Belville house in GTA 6 matches a house image exclusive to GTA: San Andreas - Definitive Edition (2021), speculated to come from GTA 6 development; 'line up to the smallest details, like the placement of plants and trees'; VGC: 'may have been our first look' (https://www.videogameschronicle.com/news/gta-6-players-discover-our-real-first-look-at-the-game-was-likely-hidden-in-a-2021-remaster/). Trailer 1: Dec 2023. No fan names. CTA: other clues?"),
  "gta6-official-sales": ("GTA 6 made $3.79 billion on day one, Rockstar says",
  "VERIFIED 21 Nov 2026. REMAKE of tonight's sales-estimate video (Rockstar published official numbers on 20 Nov, so 'Take-Two has confirmed no numbers' was no longer true). Publishes 21 Nov 23:00 UTC. Script in gta_scripts.py. Rockstar/Take-Two release (SEC 8-K ex. 99.1): $3.79B day one retail sales (company estimates to end of 19 Nov, worldwide), 32.5M units pre-release, 'the biggest entertainment launch in history'. Variety: pre-order and first-day sales. Avatar $2.923B all-time (Wikipedia). GTA V $815.7M in 24 h (Guinness). CTA: day one or wait?"),
  "gta6-console-best": ("GTA 6 runs best on one console. Here's which",
  "VERIFIED 21 Nov 2026. Publishes 22 Nov 12:00 UTC. Script in gta_scripts.py. Digital Foundry via GTA BOOM / AltChar / Endgame Tools: 30 fps on all, PS5 Pro best (PSSR near-4K, RT shadows), PS5 + Series X 1440p, PS5 dips to 23, Series X slightly lower with VRR, Series S 720p ~20 fps. Rockstar (Kotaku): hardware not powerful enough for higher frame rates. CTA: PlayStation or Xbox?"),
  "gta6-dating-lucia": ("Is dating Lucia in GTA 6 cheating? Couples disagree",
  "VERIFIED 21 Nov 2026 - NO STORY SPOILERS. Publishes 22 Nov 14:00 UTC. Script in gta_scripts.py. Output Lag (relationship tasks, heart pop-up, no other romance, no break-up), Vice (hold hands, 'robbing a bank together counts as quality time', goodnight text), Unilad (TikTok/X/Reddit cheating debate, quotes, 10-day contracts to 29 Nov). CTA: cheating, yes or no?"),
  "gta6-kodak-radio": ("GTA 6 has a secret Kodak Black radio station",
  "VERIFIED 21 Nov 2026. Publishes 22 Nov 17:00 UTC. Script in gta_scripts.py. Vice: The Sniper of La Perle, four posters (Aunt Zola's Soul Food, TWA Ponya Tattoo, Drip Drops in La Perle; Jack of Hearts club upstairs in Crosstown), 22 songs, needed for 100%. Kotaku: Weird Al '80s station. CTA: Kodak or Weird Al?"),
  "gta6-weird-secrets": ("GTA 6's weirdest secrets players found in week one",
  "VERIFIED 21 Nov 2026. Publishes 22 Nov 20:00 UTC. Script in gta_scripts.py. Kotaku list (Bigfoot, UFOs, crab monster, 62 birds, Tony from San Andreas, scooter); Parade (jet-ski dog rescue, island of dogs, $1,200+ treasure, fans link it to Loosy, unconfirmed). CTA: Bigfoot or the jet ski dog?"),
  "gta6-true-fat-jason": ("GTA 6 players are trying to make Jason fat",
  "VERIFIED 21 Nov 2026. Publishes 23 Nov 02:00 UTC. Script in gta_scripts.py. GamesRadar ('True Fat Jason', fan method, not as big as Arthur Morgan), LADbible (San Andreas weight/muscle system returns). CTA: gym Jason or True Fat Jason?"),
  "gta6-lucia-actor": ("GTA 6's Lucia actress was in GTA 5 all along",
  "VERIFIED 22 Nov 2026. Publishes 23 Nov 12:00 UTC. Script in gta_scripts.py. LADbible/Yahoo/ScreenRant (19 Nov): Manni L. Perez plays Lucia (Game Awards Best Performance nomination; first credit Clubber 2 in GTA V; unnamed blackjack dealer in a 2019 GTA Online update; Jessica Jones, The Blacklist, Law & Order; Muay Thai, BJJ, MMA; 2018 Paz quote). Dylan Rourke posted that he played Jason (his video game debut; Station 19, Modern Family; 'See y'all in Leonida.'). CTA: Lucia or Jason?"),
  "gta6-map-size": ("GTA 6's map vs GTA 5: how big is it really?",
  "VERIFIED 22 Nov 2026. Publishes 23 Nov 14:00 UTC. Script in gta_scripts.py. No official square-mile figure (GTA Zone); about twice GTA 5 per Rockstar (Forbes); 3x RDR2 per TGG (SlashGear); six regions; 170+ animal species (Game Informer via Forbes); ~35 min to drive across (estimate, SlashGear). CTA: bigger map or more detail?"),
  "gta6-online-when": ("GTA 6 has no online mode. When is it coming?",
  "VERIFIED 22 Nov 2026 (status as of 21 Nov). Publishes 23 Nov 17:00 UTC. Script in gta_scripts.py. Single-player only (store pages; Leonipedia, GameVerse); GTA Online came 1 Oct 2013, two weeks after GTA V; no announced online mode or date; Twitch CEO Clancy to Bloomberg ('next year when they launch multiplayer'); Schreier: expected 2027; Take-Two keeps supporting GTA Online. CTA: story first or online first?"),
  "gta6-zelda-score": ("GTA 6's Metacritic fight just dragged in Zelda",
  "VERIFIED 22 Nov 2026 - CAREFUL WORDING (scores change; dated 21 Nov). Publishes 23 Nov 20:00 UTC. Script in gta_scripts.py. GTABase/Notebookcheck/CBR/Push Square: critics 99 (ties Ocarina), PS5 user score 5.6 on 21 Nov, ~30K negative ratings, complaints (30 fps, bugs, slow start, no disc); Ocarina user score 9.6 -> 8.7 in under a day; Push Square: looks like GTA 6 fans hitting back. CTA: critics or players?"),
  "gta6-egg-tower": ("GTA 6 hid a real Easter egg at the top of a tower",
  "VERIFIED 22 Nov 2026. Publishes 24 Nov 02:00 UTC. Script in gta_scripts.py. ComicBook (20 Nov): egg nest on a radio tower in South Vice-Dale County, throw one for a windshield cutscene; Port Gellhorn alien abduction after 2am, Jason's rescue (code 2-3-4-1 at a military airfield), a living alien, achievement 'The Truth is Out There'. CTA: egg tower or alien rescue?"),
  "gta6-xbox-60fps": ("GTA 6's Xbox glitch breaks the 30 fps lock",
  "VERIFIED 23 Nov 2026. Publishes 24 Nov 12:00 UTC. Script in gta_scripts.py. RockstarINTEL (22 Nov): Xbox-only Quick Resume trick (120Hz display) unlocks the 30 fps cap; steps; rarely 60, ~40 fps; animations at double speed; first spotted by u/Meowwie64; Rockstar could patch it. CTA: faster but unstable, or a steady 30?"),
  "gta6-jason-army": ("GTA 6's Jason was in the Army. Rockstar explains",
  "VERIFIED 23 Nov 2026. Publishes 24 Nov 14:00 UTC. Script in gta_scripts.py. GamesRadar+ (5 Oct): Rockstar's Jason text (grifters and crooks, a stint in the Army, drug runners, Lucia best or worst thing); Rupert Humphries (SVP narrative) to Love magazine, quotes word for word. CTA: pushed by money or wired that way?"),
  "gta6-real-cheetah": ("GTA 6's Cheetah supercar is real. It costs £1 million",
  "VERIFIED 23 Nov 2026. Publishes 24 Nov 17:00 UTC. Script in gta_scripts.py. TweakTown, Top Gear, IBTimes: Ferrari Testarossa reworked as the Grotti Cheetah by West Coast Customs for Rockstar; £1m via Selfridges Personal Shopping; pop-up 9-28 Nov; in-game Cheetah in the $99.99 Ultimate Edition; 2013 GTA 5 Banshee giveaway sold for ~$45,000. CTA: real or game Cheetah?"),
  "gta6-chiliad-secret": ("GTA 6 brought back GTA 5's Mount Chiliad mystery",
  "VERIFIED 23 Nov 2026. Publishes 24 Nov 20:00 UTC. Script in gta_scripts.py. GAMINGbible (20 Nov): NPC talk about Mount Chiliad near a bar in an early mission (Donnie Carter, Brian Heder); Reddit quote word for word; the 2013 mural (UFO, jetpack, egg); Doomsday Heist 2017. CTA: real clue or teasing?"),
  "gta6-outsold-consoles": ("GTA 6 outsold three consoles before it even launched",
  "VERIFIED 23 Nov 2026. Publishes 25 Nov 02:00 UTC. Script in gta_scripts.py. GAMINGbible (22 Nov) on Take-Two's 32.5M pre-release units: more than original Xbox 24M, GameCube 21.74M, Mega Drive 30.75M; close to N64 32.93M; 30th best-selling game; Elden Ring took 3 years; GTA V ~11M day one, 235M lifetime (3rd). CTA: will it pass GTA 5?"),
  "gta6-lucia-liberty": ("GTA 6's Lucia isn't from Vice City. Here's where",
  "VERIFIED 24 Nov 2026. Publishes 25 Nov 12:00 UTC. Script in gta_scripts.py. GamesRadar+ (6 May 2025): Rockstar's Lucia bio, she moved to Vice City from Liberty City (GTA's New York), 'the good life her mom has dreamed of since their days in Liberty City'; Jason picks her up from jail in the trailer. GTA BOOM: 'Lucia's father taught her to fight as soon as she could walk', Leonida Penitentiary for 'fighting for her family', 'sheer luck', 'only smart moves from here'. E4 test (Lucia in the title). CTA: for her family or for herself?"),
  "gta6-money-glitch": ("GTA 6's money glitch survived the new update",
  "VERIFIED 24 Nov 2026. Publishes 25 Nov 14:00 UTC. Script in gta_scripts.py. Notebookcheck (23 Nov): update 603.8 MB PS5 / 1.6 GB Xbox, fixes listed, glitch 'completely untouched', red barn NE of Hamlet, up to 4 bags, save + reload. TweakTown (22 Nov): $8,000-11,000 a run, Brian's Lockup, many players skip it ('feeling of being broke', 'ruin the experience'), funds restricted later. ComicBook (23 Nov). CTA: glitch or grind?"),
  "gta6-jason-landlord": ("GTA 6's Jason lives rent-free. Here's the catch",
  "VERIFIED 24 Nov 2026. Publishes 25 Nov 17:00 UTC. Script in gta_scripts.py. Rockstar text via GamesRadar+ (6 May 2025): Brian 'still moving product through his boat yard with his third wife, Lori', Jason stays 'so long as he helps with local shakedowns', Cal's Coast Guard line word for word. GTA BOOM: rent-free with Brian Heder; 'classic drug runner from the golden age of smuggling in the Keys'. CTA: deal or no deal?"),
  "gta6-44-million": ("GTA 6 sold 44.9 million in four days, analyst says",
  "VERIFIED 24 Nov 2026. Publishes 25 Nov 20:00 UTC. Script in gta_scripts.py. LevelUp + Gadget Review/Yahoo (23 Nov): Alinea Analytics (Rhys Elliott) estimate 44.9M copies and $4B+ by end of 22 Nov, unconfirmed by Rockstar/Take-Two; ~ Spider-Man: Brand New Day ($2.5B+) + The Odyssey ($1.8B) = ~$4.3B; 2x the Eras Tour; Rockstar's own $3.79B day one; PS5 75.1%. CTA: biggest entertainment launch ever, yes or no?"),
  "gta6-fortnite-drop": ("GTA 6 pulled players away from Fortnite, analyst says",
  "VERIFIED 24 Nov 2026. Publishes 26 Nov 02:00 UTC. Script in gta_scripts.py. LevelUp (23 Nov), Alinea Analytics: 40.8M logged in Sunday 22 Nov, Fortnite down ~28%, Call of Duty down 42%, not official. GTA BOOM (17 Nov): Sensor Tower predicted other games could lose >10% of daily players in the first month, Fortnite among the most exposed. CTA: Fortnite or GTA 6?"),
  "gta6-lucia-looks": ("GTA 6: Lucia's hidden looks are in magazines. Here's how",
  "VERIFIED 25 Nov 2026. Publishes 26 Nov 12:00 UTC (E4 Lucia test). Script in gta_scripts.py. Notebookcheck (24 Nov): scan hidden magazines with the Waink app to unlock hairstyles/makeup; community guides: 15 Lucia, 13 Jason styles, 17 tattoos, 34 watches (79). VGC: lip icon = beauty parlour (makeup, nails)."),
  "gta6-ps-record": ("GTA 6 is PlayStation's biggest launch ever, Sony says",
  "VERIFIED 25 Nov 2026. Publishes 26 Nov 14:00 UTC. Script in gta_scripts.py. Sony PlayStation Blog 23 Nov (via GamesRadar+, Player.One, Push Square): 39M+ unique PS5 players 19-22 Nov, 683M hours, 17.4 h average, concurrent-player record on PlayStation, first game on 70% of new PS5s; no peak number; Xbox not counted."),
  "gta6-steal-cars": ("GTA 6 won't let you steal every car. Here's how",
  "VERIFIED 25 Nov 2026. Publishes 26 Nov 17:00 UTC. Script in gta_scripts.py. Rob Nelson (Rockstar North) to IGN/TGG via GamesRadar+ and Kotaku; PC Gamer guides: Slim Jim (Chapter 2), key cloner (Chapter 3), trunks without alarm, trackers."),
  "gta6-mario-caps": ("GTA 6 hides Mario-style caps for Jason and Lucia",
  "VERIFIED 25 Nov 2026. Publishes 26 Nov 20:00 UTC. Script in gta_scripts.py. VGTimes + KhelNow (24 Nov): past Mount Kalaga, purple tarp, smoke on the ruins, hidden block -> red J cap (Jason), green L cap (Lucia); found by xGarbett; tested by Kotaku's Zach Zwiezen."),
  "gta6-lose-cash": ("GTA 6 takes all your cash when you die. Keep it like this",
  "VERIFIED 25 Nov 2026. Publishes 27 Nov 02:00 UTC. Script in gta_scripts.py. GamesFuze (19/22 Nov): lose all cash on hand at death; BuckMe (Chapter 1, ATMs only, small fee on death), Family Savings can't be lost, floorboard stash in Jason's bedroom; >$1,000 buys need BuckMe. TweakTown: Rockstar says you need money to progress the story."),
  "gta6-lucia-svu": ("GTA 6's Lucia actress played a boxer on Law & Order",
  "VERIFIED 26 Nov 2026. Publishes 27 Nov 12:00 UTC (E4 Lucia test 3). Script in gta_scripts.py. TVLine (23 Nov): Manni L. Perez played Esperanza Morales, a young boxer facing murder charges, in a 2020 SVU episode; 'big break'; Imagen Award; Chicago P.D., The Blacklist, Blindspot, Jessica Jones; Game Awards 2026 Best Performance nominee. CTA: should she win?"),
  "gta6-cut-tennis": ("GTA 6 cut tennis, a GTA 5 favourite. Rockstar says why",
  "VERIFIED 26 Nov 2026. Publishes 27 Nov 14:00 UTC (E5 GTA-callback test). Script in gta_scripts.py. Dexerto + Rockstar Report (25 Nov), PC Games interview with Rob Nelson + Scott Mitchell: cut tennis (GTA 5 had it), cinema/theatre (not interactive enough), home decorating, crafting, crawling; mini golf kept; no sign of an update. CTA: which cut hurts more?"),
  "gta6-black-friday": ("GTA 6 on Black Friday: where it's actually cheaper",
  "VERIFIED 26 Nov 2026. Publishes 27 Nov 17:00 UTC (Black Friday). Script in gta_scripts.py. GameRant (25 Nov) + GamingHQ (26 Nov): no PS/Xbox store discount; US $79.99/$99.99; UK ShopTo Xbox £55.85, Ultimate £69.85, boxed £61.85, £70 PS credit for £60.85. Re-check on the day if possible. CTA: buy now or wait?"),
  "gta6-niko-cameo": ("GTA 6 hides a GTA 4 legend near the end. Rockstar explains",
  "VERIFIED 26 Nov 2026. Publishes 27 Nov 20:00 UTC (E5 GTA-callback test; SPOILER). Script in gta_scripts.py. Kotaku (Zack Zwiezen, 25 Nov), Rob Nelson: Niko Bellic as a Balkan cartel hitman sent for Giorgio; 'grew very organically'; GTA IV jingle a 'late addition'; 'still in play'; back to Liberty City; posted in < 3 days. CTA: bigger part for Niko?"),
  "gta6-pc-port": ("GTA 6 fan PC ports hit 5 fps. Take-Two shut one down",
  "VERIFIED 26 Nov 2026. Publishes 28 Nov 02:00 UTC. Script in gta_scripts.py. Notebookcheck (25 Nov): GitHub DMCA 24 Nov disabled Leonida, 3,007 repos, leaked Xbox build, 3-5 fps best, 1-3 fps on RTX 5070 Ti, no PC version announced. KitGuru (26 Nov): Discords shut. CTA: wait for PC or buy a console?"),
  "gta6-ages": ("GTA 6 fans found Jason and Lucia's ages. Lucia's twist",
  "VERIFIED 27 Nov 2026. Publishes 28 Nov 12:00 UTC (E5 older-GTA test: Liberty City; E6 still cover). Script in gta_scripts.py. UNILAD (26 Nov), LAFM + Pulptastic (27 Nov): in-game driver's licences found by fans - Jason born 1 May 1996 (30), 6'3\", Key Lento; Lucia born 20 Nov 2000 (26), 5'3\", licence issued in Liberty City; not announced by Rockstar. GTA 6 launched 19 Nov (Rockstar via Forbes). CTA: who's in charge?"),
  "gta6-four-heroes": ("GTA 6 nearly had four heroes. Rockstar explains why not",
  "VERIFIED 27 Nov 2026. Publishes 28 Nov 14:00 UTC (E5 older-GTA test: GTA 5's three; E6 still cover). Script in gta_scripts.py. Dexerto/GamesRadar/PC Gamer (27-29 Aug), Rob Nelson to IGN: 'Is it four characters now?', 'diluting the amount of player time with each', 'two characters in a relationship', chemistry quotes, 'I think we've got it.' CTA: two or four?"),
  "gta6-snap-gun": ("GTA 6's snap gun opens locked doors quietly. Get it",
  "VERIFIED 27 Nov 2026. Publishes 28 Nov 17:00 UTC (how-to to save; E6 still cover). Script in gta_scripts.py. PC Gamer (18 Nov): from Yasmani in Chapter 3 after the jewelry heist in Dubious Provenance; 'Use snap gun' at a locked door; left stick sweet spot + right trigger; alarm still active; back door -> office disables the alarm. CTA: quiet or kick?"),
  "gta6-break-up": ("GTA 6: can Jason and Lucia break up? Rockstar answers",
  "VERIFIED 27 Nov 2026. Publishes 28 Nov 20:00 UTC (relationship question, F13; E6 still cover). Script in gta_scripts.py. GamesRadar (1 Nov, Edge): 'yours to keep or yours to lose'; GamesRadar (27 Aug, IGN): 'They will remain partners in crime', nurturing 'will definitely have a bearing on how their story plays out'. CTA: keep them together?"),
  "gta6-patch-fix": ("GTA 6's first update fixed the cops you couldn't lose",
  "VERIFIED 27 Nov 2026. Publishes 29 Nov 02:00 UTC (does it affect me; E6 still cover). Script in gta_scripts.py. Beebom + Timesaver: update 1.002.002, 23 Nov, PS5 603.8 MB / Xbox ~1.6 GB; fixes: unable to lose Wanted Level, autosave, loot bags for fences, crashes, weather, gym deadlift bar; some players still report problems. CTA: did it get you?"),
  "gta6-lucia-flowers": ("GTA 6 is making real men buy flowers. Here's why",
  "VERIFIED 28 Nov 2026. Publishes 29 Nov 12:00 UTC (E7 send-first, open=motion; R8 character slot). Script in gta_scripts.py. Open Magazine + Screen Realm (26-27 Nov): prompts 'Lucia will appreciate this' (flowers, groceries, home) before Lucia's return from prison; IBTimes UK (27 Nov): Threads wife, husband came home with flowers and ice cream, reply 'They're Training the Men'. CTA: is GTA 6 training the men?"),
  "gta6-lucia-files-1": ("GTA 6 Lucia Files #1: Lucia's heist friend Vicki",
  "VERIFIED 28 Nov 2026. Publishes 29 Nov 14:00 UTC (E8 Lucia Files #1; E7 control). Script in gta_scripts.py. VGC (19 Nov): Vicki, Delights in Kelly County, Chapter 2, Jason not on her missions, no romance, text/call. PlayStation LifeStyle (23 Nov): helps Lucia plan a heist; players say Taryn Manning (Pennsatucky, OITNB), not confirmed by Rockstar; first video game. CTA: Vicki or Jason?"),
  "gta6-hunting": ("GTA 6 pays Jason $2,500 for one boar. Here's how",
  "VERIFIED 28 Nov 2026. Publishes 29 Nov 17:00 UTC (how-to with a catch, R5/F30; E7 control). Script in gta_scripts.py. GTABase (Bret's Hunting Decks): Chapter 2 after Coffee Break, Veteran Hunted as Jason, SM-69, 15 Target Decks, Pristine/Good only, head or heart, W-22 small game, pickup, Bret's team collects boars. PC Gamer (18 Nov): 'Bret paid me $2,500' for a boar. CTA: hunting or robbing?"),
  "gta6-tourist-trap": ("GTA 6 wipes your cash after Chapter 1. Save $5,000",
  "VERIFIED 28 Nov 2026. Publishes 29 Nov 20:00 UTC (E7 send-first, open=motion: know before you play). Script in gta_scripts.py. GTABase (19 Nov), SSBCrack/KeenGamer (23 Nov), MovieWeb (22 Nov): Tourist Trap burns the Key Lento house; lose pocket cash, BuckMe balance, house, cars; fitness drops; BuckMe > Buck Yourself -> Family Savings up to $5,000 carries over; clothes, tattoos, bought guns kept. CTA: did the fire get you?"),
  "gta6-lose-cops": ("GTA 6 cops remember your car. Here's how to vanish",
  "VERIFIED 28 Nov 2026. Publishes 30 Nov 02:00 UTC (practical how-to; E7 control). Script in gta_scripts.py. GamesRadar (27 Aug, Rob Nelson to IGN): icons for face/clothes/car/together, six stars (GTA 5: five), swap cars, split up, 'One star is not going to be too difficult to get away from', three stars in the city harder unless very fast car or sports bike. Push Square (25 Nov): hold Circle to hide in your car when police know you but not the car. CTA: hide or floor it?"),
  "gta6-lucia-files-2": ("GTA 6 Lucia Files #2: the Lucia scene you can miss",
  "VERIFIED 29 Nov 2026. Publishes 30 Nov 12:00 UTC (E8 Lucia Files #2; R8 character video at 12:00; E7 control). Script in gta_scripts.py. GameRiv (18 Nov) + FinalBoss (19-20 Nov): after Down to Earth, morning at Jason's Key Lento house, talk to Lucia in the kitchen until she says she'll meditate, follow her to the balcony by the workout gear, accept; she guides Jason through a meditation; Chapter 1 only; no mission replay at launch; 15 of 18 meditations for 100%; trophy count unconfirmed. CTA: calm Lucia or robbing Lucia?"),
  "gta6-michael-boat": ("GTA 6 hides Michael's boat from GTA 5 at Jason's house",
  "VERIFIED 29 Nov 2026. Publishes 30 Nov 14:00 UTC (R9 older-GTA link; E7 control). Script in gta_scripts.py. GameRant (20 Nov) + KeenGamer: a Marquis by Jason's Key Lento stilt house, GPS shows Los Santos; GTA 5 Father/Son: Jimmy tries to sell it, towed away, Michael and Franklin chase; don't confuse with the fishing boat at the dock. Sportskeeda/Dexerto: Ned Luke joked 'I'm coming Jason... for my boat.' CTA: keep it or give it back?"),
  "gta6-sheriff-truck": ("GTA 6 lets you keep a sheriff's truck. Here's how",
  "VERIFIED 29 Nov 2026. Publishes 30 Nov 17:00 UTC (E7 send-first, open=motion: know before you play). Script in gta_scripts.py. ComicBook.com (28 Nov, via Reddit u/Fireboy759): Mariana County construction Bison sometimes spawns as a Sheriff version; counts as a normal Bison, register at a vehicle shop; keeps livery and sirens; switch characters when far apart to reroll; never respray (can't buy the look back); traffic won't pull over. CTA: sheriff truck or supercar?"),
  "gta6-love-meter": ("GTA 6 punishes you for leaving your partner alone",
  "VERIFIED 29 Nov 2026. Publishes 30 Nov 20:00 UTC (E7 send-first, open=motion: couple debate). Script in gta_scripts.py. VIP Game News (27 Nov) + GameRant (24 Nov): four levels Hot Together -> Running on Empty; time apart and ignoring calls lower it; a player lost a level after less than an in-game day apart; some story paths need the top two levels; fix: check in by phone, crimes together. CTA: too clingy or real?"),
  "gta6-skunk-ape": ("GTA 6 has a Bigfoot hunter. Here's what he finds",
  "VERIFIED 29 Nov 2026. Publishes 1 Dec 02:00 UTC (R6 one secret as a story + R9 San Andreas link; E7 control). Script in gta_scripts.py. GTABase (Skunkapeology 101): Kirk's flyer (Skeeter's bar, Hamlet), night only, drone, feeding site, claw marks, can't catch Mr. Mangrove, effigy on a tree, a huge wild boar. Esports.gg: screech and stench south of Hamlet. KeenGamer: a San Andreas reference. CTA: real or is Kirk losing it?"),
  "gta6-lucia-files-3": ("GTA 6 Lucia Files #3: why Lucia went to prison",
  "VERIFIED 30 Nov 2026. Publishes 1 Dec 12:00 UTC (E8 Lucia Files #3 + long-form cut of 'Who Is Lucia?'; R8 character slot). Script in gta_scripts.py. Rockstar bio via GTA BOOM: fighting for her family -> Leonida Penitentiary, sheer luck got her out, only smart moves; Notebookcheck: prison prologue; IBTimes UK: Jason preps the house and picks her up. CTA: family or excuse?"),
  "gta6-lucia-fear": ("GTA 6: Lucia's actress named her biggest fear",
  "VERIFIED 30 Nov 2026. Publishes 1 Dec 14:00 UTC (E7 send-first, open=motion, character debate + long-form cut). Script in gta_scripts.py. Yahoo: Manni Perez 2018 Paz Magazine 'my biggest fear is to play a woman that needs to be saved by a man'; LADbible: Muay Thai, BJJ, MMA; Rockstar bio: taught to fight; Jason picks her up. CTA: who needs who?"),
  "gta6-ufo-trophy": ("GTA 6 has a UFO that abducts you. Here's where",
  "VERIFIED 30 Nov 2026. Publishes 1 Dec 17:00 UTC (R9 GTA 5 Mount Chiliad link + R6 one secret as a story, 3 steps). Script in gta_scripts.py. Beebom + GamesFuze (19 Nov): Kelly County near the Starlet Motel, after 2 AM, after Chapter 1; parked car with flashing lights; trail to the light; the UFO abducts you; trophy The Truth Is Out There; three days gone. GamesRadar+: GTA 5 mural. CTA: which UFO secret is better?"),
  "gta6-hell-mission": ("GTA 6 lets you fight Satan. Here's how to find him",
  "VERIFIED 30 Nov 2026. Publishes 1 Dec 20:00 UTC (R6 one secret as a story + 3 steps; control). Script in gta_scripts.py. GamingBible (23 Nov, via The GTA 6 Bulletin): northern Port Gellhorn garage at night, Beelzebub, 'It's Good', van to the campfire, stare into the flames, black/red health bar, rewards (health upgrade unverified), Chapter 2. CTA: best secret or too far?"),
  "gta6-love-lock": ("GTA 6 can lock Jason and Lucia's love meter. Here's how",
  "VERIFIED 30 Nov 2026. Publishes 2 Dec 02:00 UTC (E7 send-first, open=motion: know before you play). Script in gta_scripts.py. TheGamer (29 Nov, via Reddit u/THUNDERZVO1CE): postgame save locks the relationship (padlock), no decline in free roam; GTABase: what lowers it. CTA: cheat code or killjoy?"),
  "gta6-belville-house": ("This GTA 6 House Was HIDDEN in San Andreas Since 2021",
  "VERIFIED 1 Dec 2026. Publishes 2 Dec 12:00 UTC (R10 jaw-drop secret + R9 older GTA; doubled after Michael's boat, F41). Script in gta_scripts.py. Dexerto (19 Nov): the 2021 San Andreas remaster photo (house, palms, UFO) in the Lil' Probe'Inn; the house in Belville, Leonard County; the garage conspiracy theorist; 'J and L'. Beebom: his beliefs. Red Bull. CTA: crazy or right?"),
  "gta6-vice-portal": ("GTA 6 Has a SECRET Portal Back to 2002 Vice City",
  "VERIFIED 1 Dec 2026. Publishes 2 Dec 14:00 UTC (R10 jaw-drop secret + R9 older GTA, doubled). Script in gta_scripts.py. VICE (23 Nov) + Beebom: Badger R&D Radio Tower (Key Lento), 12 LPL substations spell LIFEISPASSINGMEBY, Reactor 2 Turtle Head 7 PM-6 AM, PS2-style Malibu Club with Kent Paul, Tommy's shirt. CTA: best egg or too much work?"),
  "gta6-eat-first": ("You're Playing GTA 6 WRONG If You Skip Meals",
  "VERIFIED 1 Dec 2026. Publishes 2 Dec 17:00 UTC (R10 you're playing it wrong). Script in gta_scripts.py. Kotaku (18 Nov): food/drinks buff health, stamina, focus; eat while driving; Zombix from the clerk. Inven Global: food = max health, drinks = stamina/focus; binge = body fat. CTA: snack first or play hungry?"),
  "gta6-first-person": ("Rockstar Just KILLED GTA 6's First-Person Trick",
  "VERIFIED 1 Dec 2026. Publishes 2 Dec 20:00 UTC (R10 Rockstar vs fans). Script in gta_scripts.py. Dexerto (30 Nov): update 930.087.001 'Fixed an issue that resulted in the player being stuck in a first-person view after using the in-game phone'; no first-person option, no plans outlined; fans: 'No fun allowed'. CTA: right call or menu option?"),
  "gta6-billboard-no1": ("GTA 6's Album Just BEAT Olivia Rodrigo to No. 1",
  "VERIFIED 1 Dec 2026. Publishes 3 Dec 02:00 UTC (R10 a number that breaks brains). Script in gta_scripts.py. Complex (30 Nov, Billboard/Luminate): No. 1 Billboard 200 (chart dated 5 Dec), 165,000 units, first game soundtrack ever at No. 1, Olivia Rodrigo No. 2 with 64,000, 57,000 vinyl (record since 1991 for a multi-artist soundtrack), 80.79M streams. Dexerto: Clair Obscur No. 29 (Feb 2026). CTA: best game music or hype?"),
  "gta6-lucia-first": ("Is Lucia GTA's FIRST Woman Hero? GTA 6 Myth BUSTED",
  "VERIFIED 2 Dec 2026. Publishes 3 Dec 12:00 UTC (R10 myth test + R9 older GTA; names-first question title, F44). Script in gta_scripts.py. Kotaku (2022): GTA 1 (1997) let you play Divine, Mikki, Katie, Ulrika; GTA 2 GBC added Candy and Gretchen; no voices, changed nothing. Rockstar (via GamesRadar): fighting for her family landed her in the Leonida Penitentiary. PC Gamer: 'the series' first proper leading lady'. CTA: first woman or first real leading lady?"),
  "gta6-lucia-maa": ("GTA 6 Ki Lucia Ka SAPNA Asal Mein Uski MAA Ka Hai (Hindi)",
  "VERIFIED 2 Dec 2026. Publishes 3 Dec 14:00 UTC (H1 Hinglish, voice Raunak; family story). Script in gta_scripts.py. Rockstar's Lucia/Jason descriptions (GamesRadar, 6 May 2025): father taught her to fight; family -> Leonida Penitentiary; sheer luck; only smart moves; the good life her mom dreamed of since Liberty City; best or worst thing for Jason. CTA: lucky charm or barbaadi?"),
  "gta6-bonnie-clyde": ("The REAL Outlaw Couple Behind GTA 6's Jason and Lucia?",
  "VERIFIED 2 Dec 2026. Publishes 3 Dec 17:00 UTC (R10 the real crime behind it). Script in gta_scripts.py. TechRadar on Bloomberg (2022): leads styled after Bonnie and Clyde (a source). History.com: far more gas stations and grocery stores than banks; often $5 or $10. LBC: trailer 1 ends with them about to rob a store. CTA: modern Bonnie and Clyde or smarter?"),
  "gta6-music-best": ("GTA 6 Has the BEST Music in Gaming History? The Case",
  "VERIFIED 2 Dec 2026. Publishes 3 Dec 20:00 UTC (R10 hot take + R9 Vice City 2002 radio). Script in gta_scripts.py. Billboard/Complex: first game soundtrack at No. 1 on the Billboard 200. GameRant + Screen Rant: Original Score by Justice (Grammy-winning French duo) on 11 Dec, 30 tracks + bonus, ~3 hours; 24 radio stations. CTA: GTA 6 or Vice City's 2002 radio?"),
  "gta6-pov-jason": ("POV: You're Jason in GTA 6. Then You Meet LUCIA",
  "VERIFIED 2 Dec 2026. Publishes 4 Dec 02:00 UTC (R10 POV storytelling). Script in gta_scripts.py. Rockstar's Jason description (GamesRadar, 6 May 2025): easy life, harder; grifters and crooks; Army; the Keys, local drug runners; time to try something new; Lucia could be the best or worst thing. CTA: walk away or ride with her?"),
  "gta6-lucia-using": ("Is Lucia USING Jason in GTA 6? Rockstar's Own Words",
  "VERIFIED 3 Dec 2026. Publishes 4 Dec 12:00 UTC (R10 couple drama / debate, first run). Script in gta_scripts.py. Rockstar's Lucia page: 'The only thing that matters is who you know and what you got'; 'A life with Jason could be her way out'; committed to her plan 'no matter what it takes'. Jason page: 'If anything happens, I'm right behind you'; best or worst thing. CTA: true love or using him?"),
  "gta6-cal-dost": ("Har Group Mein Ek Aisa DOST Hota Hai: GTA 6 Ka CAL (Hindi)",
  "VERIFIED 3 Dec 2026. Publishes 4 Dec 14:00 UTC (H1 Hinglish, voice Raunak; 'every friend group has one'). Script in gta_scripts.py. Rockstar's Cal page: 'What if everything on the internet was true?'; Jason's friend, Brian's associate; safest at home snooping on Coast Guard comms with beers and private browser tabs; birds in perfect formation; 'The psychopaths are in charge'; Jason has bigger plans. CTA: paagal ya samajhdaar + send to your group's Cal."),
  "gta6-jimmy-door": ("Michael's SON Is in GTA 6. You Can Turn Him AWAY",
  "VERIFIED 3 Dec 2026. Publishes 4 Dec 17:00 UTC (R10 jaw-drop secret, older GTA - the proven send winner). Script in gta_scripts.py. GTABase (25 Nov) + GameRant (20 Nov): Jimmy De Santa cameo in Chapter 4 'Headliners'; Jason and Lucia work club security; accept or reject his entry; no effect; never seen again. BoostBase: Jack of Hearts, rich-kid influencer, wants a VIP spot. CTA: let him in?"),
  "gta6-downgrade": ("GTA 6 Got DOWNGRADED? Digital Foundry Found the TRUTH",
  "VERIFIED 3 Dec 2026. Publishes 4 Dec 20:00 UTC (R10 Rockstar vs fans, with a verdict). Script in gta_scripts.py. Kotaku (2 Dec 2026) on Digital Foundry: no patch differences - 'Shadows are the same, RTGI is the same, image quality is the same'; the weather was stuck at launch, the patch fixed it; clouds changed the look. CTA: real downgrade or the weather?"),
  "gta6-settings-stop": ("STOP Playing GTA 6 Until You Change These SETTINGS",
  "VERIFIED 3 Dec 2026. Publishes 5 Dec 02:00 UTC (R10 you're playing it wrong). Script in gta_scripts.py. Kotaku (2 Dec 2026): aim assist = difficulty slider, auto helmet, compass, bigger minimap icons, fishing taps, safe zone. CTA: settings first or straight in?"),
  "gta6-manni-decade": ("Lucia's Actress Gave GTA 6 Nearly a DECADE. Now She May WIN",
  "VERIFIED 4 Dec 2026. Publishes 5 Dec 12:00 UTC (R10 hot take; real person behind Lucia, R11). Script in gta_scripts.py. Vice (30 Nov): 'I've dedicated almost a decade to bringing Lucia to life', 'beyond grateful'; Dexerto: Best Performance nominees, show 10 Dec; LADbible: first credit 'Clubber 2' in GTA V. CTA: Lucia vs James Bond?"),
  "gta6-arthur-dil": ("GTA 6 Ke Jason-Lucia Mein ARTHUR Wala DIL (Hindi)",
  "VERIFIED 4 Dec 2026. Publishes 5 Dec 14:00 UTC (H1 Hinglish, voice Raunak). Script in gta_scripts.py. GamesRadar (13 Sep 2026) on Rob Nelson (Rockstar North) to TroisCouleurs: RDR2's depth, the emotional connection people have with Arthur, multiple protagonists, 'the feeling of concern'. CTA: Jason-Lucia or Arthur?"),
  "gta6-just-friends": ("Jason and Lucia Can Stay JUST FRIENDS in GTA 6",
  "VERIFIED 4 Dec 2026. Publishes 5 Dec 17:00 UTC (E9 part 1, series cliffhanger). Script in gta_scripts.py. Game Informer (18-19 Nov 2026): Howard 'amicable, if just platonic'; Humphries 'there if a player wants to engage in it'; Donkin 'there from very early in development'. Ends: why a couple? Part 2 tomorrow, same time."),
  "gta6-dylan-bro": ("GTA 6's JASON Started as a Nameless BRO on TV",
  "VERIFIED 4 Dec 2026. Publishes 5 Dec 20:00 UTC (R10 jaw-drop secret; real person behind Jason). Script in gta_scripts.py. LADbible: Shooter 2018 'Bro 1', Station 19 EMT (3 episodes), Modern Family, Grey's Anatomy, 10k -> 52k followers in 24 h, 'keep fighting for what you love, stay humble'; SCMP: Groundlings, Second City, UCB; ScreenRant: video game debut. CTA: did he nail it?"),
  "gta6-meme-you-pick": ("Jason and Lucia Picking a Place to Eat in GTA 6",
  "M1 meme (4 Dec 2026): 8 s, one line of text over Lucia and Jason in a parked car, music only. A joke, no fact claim."),
  "gta6-meme-five-minutes": ("Lucia Picking Sunglasses in GTA 6 Is Literally Me",
  "M1 meme on REAL GAMEPLAY (4 Dec 2026): 9 s, Lucia tries on 3 pairs of sunglasses (Ftug's free-to-use footage, credited). A joke, no fact claim."),
  "gta6-meme-date-lucia": ("Your Man Is Just Playing GTA 6. Meanwhile, Lucia",
  "M1 meme (4 Dec 2026): 8 s, one line of text over three Jason-and-Lucia date shots, music only. A joke, no fact claim."),
  "gta6-tank-army": ("Jason Stole a TANK From the Army in GTA 6 💀",
  "G1 gameplay story (6 Dec 2026): real free-to-use gameplay, Jason takes an army tank, ends Wasted. Every line = what the clip shows."),
  "gta6-jason-beach-trip": ("Jason's Beach Trip in GTA 6 Was a Total DISASTER 💀",
  "G1 gameplay story (6 Dec 2026): real free-to-use gameplay, Jason steals two cars on the way to the beach, ends Wasted. Every line = what the clip shows."),
  "gta6-jason-prison-run": ("Jason Ran Straight at a PRISON in GTA 6 💀",
  "G1 gameplay story (6 Dec 2026): real free-to-use gameplay, Jason steals a sports car, drives at a prison, fights the police, Wasted, back on his feet. Every line = what the clip shows."),
  "gta6-lucia-one-jacket": ("Lucia Went Shopping for ONE Jacket in GTA 6 💀",
  "G1 gameplay story (7 Dec 2026): Ftug's free-to-use shopping trip; outfit after outfit, a hockey mask, sunglasses; viewers pick the look. Every line = what the clip shows."),
  "gta6-love-tree": ("One Tree in GTA 6 Boosts Jason and Lucia's LOVE",
  "VERIFIED 7 Dec 2026. E9 part 2 (8 Dec 17:00 UTC; part 1 love-score). Script in gta_scripts.py. Gfinity (3 Dec): the Old Goliath in Ambrosia, knife equipped, partner close, 'heavily increase your relationship status'; LibertyCity.net: J+L in a heart; GTABase: Hot Together for the best ending."),
  "gta6-boss-root": ("Jason's Boss in GTA 6 Is BILL From King of the Hill",
  "VERIFIED 7 Dec 2026. R11 real person (8 Dec 20:00 UTC). Script in gta_scripts.py. GosuGamers (credits): Stephen Root = Brian Heder, employs Jason; GamesRadar+ (AP): Root's quotes; GTABase: NDA reminder."),
  "gta6-cal-moynihan": ("Jason's Friend Cal in GTA 6 Is SNL's DRUNK UNCLE",
  "VERIFIED 7 Dec 2026. R11 real person (9 Dec 02:00 UTC). Script in gta_scripts.py. GosuGamers (credits): Bobby Moynihan = Cal; SVG: SNL 2008-2017, Drunk Uncle, Cal works for Brian, main ally while Lucia is in prison."),
  "gta6-lucia-mom": ("Lucia's MOM in GTA 6 Is a Hollywood STAR",
  "VERIFIED 8 Dec 2026. R11 real person (9 Dec 12:00 UTC). Script in gta_scripts.py. VGC cast + GTA Wiki: Roselyn Sanchez = Mia Caminos, Lucia's mother, real estate agent, red car; PowerPyx: 'Lucita', doesn't like Jason; IMDb: Rush Hour 2, Devious Maids."),
  "gta6-jason-wasted": ("Jason Keeps Getting WASTED in GTA 6 💀",
  "G1 fail cut (8 Dec 2026): three times Jason got wasted (tank, beach, prison) from the free-to-use gameplay already catalogued. Every line = what the clip shows."),
  "gta6-jason-dive": ("Jason Went Treasure Diving in GTA 6 With a SHARK 💀",
  "G1 gameplay story + E9 part 1 (8 Dec 2026): Fox's free-to-use #20: burning boat, shark, wreck, Kenton's Island Dreams dive shop, a 200-year-old find, then Sir Todd walks in. Part 2 10 Dec 17:00 UTC."),
  "gta6-kenton-montano": ("Jason's Dive Boss in GTA 6 Is a Real SOCA STAR",
  "VERIFIED 8 Dec 2026. R11 real person (9 Dec 20:00 UTC). Script in gta_scripts.py. Ayther: Kenton Rees (Trinidad, Island Dreams, Key Lento, Brian's friend) = Machel Montano, soca star, first GTA; Shacknews: Pitbull, Boyz II Men, Ariana Grande."),
  "gta6-raul-perez": ("GTA 6's Bank Robber Raul Is a BLUE BLOODS Actor",
  "VERIFIED 8 Dec 2026. R11 real person (10 Dec 02:00 UTC). Script in gta_scripts.py. GoLocalProv: Manny Perez = Raul Bautista, Dominican Republic -> South Providence, Blue Bloods, Sound of Freedom, his quote; Rockstar via GTA BOOM: seasoned bank robber."),
  "gta6-lucia-drive-thru": ("Lucia Tried a DRIVE-THRU on a Dirt Bike in GTA 6 💀",
  "G1 (8 Dec): real free-to-use gameplay; the drive-thru refuses Lucia's dirt bike, then her first robbery. Every line = what the clip shows."),
  "gta6-jason-car-sea": ("Jason Drove His Car Straight Into the SEA in GTA 6 💀",
  "G1 + E9 part 1 (8 Dec): Jason drives his SUV into the sea, swims to a boat, reaches an island; cliffhanger for part 2."),
  "gta6-sir-todd": ("Jason Met His Boss's RIVAL in GTA 6 💀",
  "G1 + E9 part 2 of jason-dive (9 Dec): Sir Todd Bancroft walks into Kenton's dive shop; subtitled lines only."),
  "gta6-real-dimez": ("GTA 6's Real Dimez Are REAL Miami Rappers",
  "R11 real people (9 Dec): Krissy Celess (Roxy) and Hood Brat (Bae-Luxe) play the Real Dimez (VGC cast list, HNHH)."),
  "gta6-jason-quiet": ("Jason Barely TALKS in GTA 6, and Rockstar Says Why",
  "R11 people story (9 Dec): Rupert Humphries: Steve McQueen in The Getaway and Army Rangers research shaped Jason."),
  "gta6-jason-island-fight": ("Jason Picked the WRONG Beach in GTA 6 💀",
  "G1 + E9 part 2 (8 Dec): the island beach camp, a three-on-one fight, Jason the last one standing."),
  "gta6-jason-secret-son": ("Jason Has a SECRET Son in GTA 6",
  "R11 people story (10 Dec): Tomás is Jason and Lucia's son; Lucia never told Jason; aunt Lorena raises him (PowerPyx, TechWiser)."),
  "gta6-kordell-tyson": ("The Actor Who Played Mike TYSON Is in GTA 6",
  "R11 famous name (10 Dec): Michael Jai White plays Kordell Grant, the gym crew boss Raul, Jason and Lucia rob (VGC, Beebom, Games.gg)."),
  "gta6-radio-stars": ("Jeremy Irons, the Voice of SCAR, Is a GTA 6 DJ",
  "R11 famous names (10 Dec): Jeremy Irons, Keith Richards, Buddy Guy, Weird Al, Bad Bunny, Jason Sudeikis on the radio (VGC, BroBible)."),
  "gta6-lucia-denzel": ("Lucia Takes Down a Rapper Played by DENZEL CURRY in GTA 6",
  "R11 famous names (11 Dec): Headliners mission; Lucia vs DWNPLY (Denzel Curry), Tyreek Hill's Maleek Rivers (VGC, RareThief, The Droid Guy)."),
  "gta6-jason-bridge-jump": ("Jason Jumped a BROKEN Bridge in GTA 6 💀",
  "G1 single moment (11 Dec): stunt jump complete, then failed, into the sea; the game's tow advice (Gta6 Origins free footage)."),
  "gta6-jason-fishing": ("Players Keep Jason FISHING Instead of Finishing GTA 6",
  "R11 + F80 (11 Dec): players stay in early chapters; 9 in 10 hadn't finished chapter 4 (Everything Edinburgh, IBTimes, Cut.pro)."),
  "gta6-little-sam": ("Rockstar Won't Say If SAM HOUSER Is in GTA 6",
  "R11 real-person mystery (11 Dec): Little Sam in Boobie Time; Rob Nelson won't confirm (Kotaku, Notebookcheck)."),
  "gta6-jason-flying-tip": ("Jason Took the Game's Flying Tip Too SERIOUSLY in GTA 6 💀",
  "G1 single moment (11 Dec): the game says fly lower to avoid the police; Jason flies into the sea (GTA6SHORTS free footage)."),
  "gta6-perez-wins": ("GTA 6's Lucia BEAT James Bond at the Game Awards",
  "R11 famous name (12 Dec): Manni L. Perez won Best Performance on 10 Dec over 007 First Light's Bond; her speech word for word (Voice Over Herald, BroBible)."),
  "gta6-girls-gta": ("GTA 6's Lucia Made a Girls-Only Subreddit EXPLODE",
  "Relatable Lucia story (12 Dec): r/GirlsGTA passed 450,000 members since launch, mostly Lucia's outfits (GTA BOOM, Altchar, Kotaku)."),
  "gta6-jason-quad": ("Jason Sank His Truck, Then STOLE a Quad in GTA 6 💀",
  "G1 part 2 of bridge-jump (12 Dec): Jason swims out, calls Joey ('What took you so long, man?'), takes a stranger's quad (Gta6 Origins free footage)."),
  "gta6-lucia-travis": ("GTA 6's Lucia Was Spotted Filming With TRAVIS SCOTT",
  "R11 famous name (13 Dec): Lucia's actress reportedly in a Travis Scott music video for his GTA 6 album song; not confirmed (TMZ, Beebom, PSLS)."),
  "gta6-jason-cop-call": ("Jason Took a Cop's Car MID-CALL in GTA 6 💀",
  "G1 single moment (13 Dec): Kenton's 'We gettin' to the riches, Jay', then Jason fights a cop and drives off in her car (GTA 6 No Copyright Gameplay)."),
  "gta6-lucia-theory": ("Players Say GTA 6 Treats Lucia WORSE Than Jason",
  "Relatable side-taking Lucia story (13 Dec): the 'Lucia theory' TikTok (1.8M views); both sides; Rockstar unconfirmed (BuzzFeed)."),
  "gta6-jason-ev": ("Jason Fought for This Car, Then Just LEFT in GTA 6 💀",
  "G1 single moment (13 Dec): the game offers DEFUSE / PROVOKE; two fights for an EV, then Jason walks away from it (GTA 6 No Copyright Gameplay)."),
  "gta6-actors-dating": ("Fans Think GTA 6's Jason and Lucia Are DATING for Real",
  "R11 real people (13 Dec): fans' theory that Rourke and Perez are a couple; unconfirmed, denial of the kiss clip included (The Tab, Dexerto)."),
  "gta6-rourke-reply": ("GTA 6's Jason Actor Congratulated Lucia With NO Words",
  "R11 Jason's real actor (15 Dec): Rourke answered Perez's award with one picture of Jason playing basketball (Notebookcheck, ARY News)."),
  "gta6-haines-ghosted": ("GTA 5's Steve Haines Actor Got GHOSTED by GTA 6",
  "R9 older GTA (15 Dec): Robert Bogue auditioned for 60+ GTA 6 characters and never heard back (TechRadar, GamesRadar)."),
  "gta6-lucia-marvel": ("Jessica Jones LOCKED Up GTA 6's Lucia Years Ago",
  "R11 famous name (15 Dec): Manni L. Perez as Tina in Jessica Jones, shoved in a dog kennel (ComingSoon, TVmaze)."),
  "gta6-lucia-regular": ("GTA 6's Lucia Told Everyone She's NOT Rich",
  "R11 (16 Dec): Manni Perez's October Instagram Live, 'I am not rich, people', vs the $3.79B first day (Tab Plugins, Retrocade, Insider Gaming, HypeFresh)."),
  "gta6-raul-nephew": ("GTA 6's Bank Robber Said NO Until His NEPHEW Spoke Up",
  "R11 (16 Dec): Manny Perez (Raul) turned the role down until his nephew said 'Bro, we've been waiting 13 years for that game' (FandomWire)."),
  "gta6-jason-confess": ("Jason CONFESSES Something to Lucia in GTA 6",
  "Couple secret (16 Dec): the meditation dialogue, 'we hooked up once'; Mandy is only a fan theory (FandomWire, Xboxygen)."),
  "gta6-actors-secret": ("GTA 6's Jason and Lucia Actors Hid This for YEARS",
  "R11 (16 Dec): Mike Forbs (Boobie Ike) on years of secrecy and a 2020 start for the leads (VGTimes, iXBT)."),
  "gta6-rourke-bafta": ("GTA 6's Jason Actor Is Now Up AGAINST Lucia",
  "R11, sequel to jason-snub (16 Dec): both leads on the BAFTA longlist (Nacionale, Beebom, VGC)."),
  "gta6-fake-couple": ("A FAKE Jason and Lucia Will Rob You in GTA 6",
  "Couple secret (15 Dec): the 2022 leak models roam the game as carjackers (TheGamer, BroBible)."),
  "gta6-wrong-jason": ("Fans Named the WRONG Actor as GTA 6's Jason",
  "Myth test (15 Dec): Rob Brinkmann, Sonic's voice and Troy Baker all denied being Jason; it was Dylan Rourke (Dexerto, GamesRadar, GGRecon)."),
  "gta6-lana-husband": ("Lana Del Rey's REAL Husband Is in GTA 6",
  "R11 famous name (14 Dec): Lana Del Rey hosts Back Country Radio; her husband Jeremy Dufrene, a Louisiana airboat captain, is its swamp weatherman Mud Dog Mike (WAFB, GTA Wiki)."),
  "gta6-jason-hangar": ("Jason Found a FORGOTTEN Plane in GTA 6 💀",
  "G1 (14 Dec): a bike from a lot, an abandoned airfield, a red plane in the hangar, the game's 'standout vehicle' message, the cracked runway (GameOn Sonu free footage; the last fresh cut)."),
  "gta6-actors-uta": ("GTA 6's Jason and Lucia Actors Just Got HOLLYWOOD Agents",
  "R11 real people (14 Dec): Manni L. Perez and Dylan Rourke signed with UTA (Variety via ComingSoon, 8 Dec); their credits."),
  "gta6-jason-lucia-pigs": ("Miami Pardoned Pigs Named After GTA 6's JASON and Lucia",
  "R11 + real Miami (14 Dec): Miami-Dade's ninth pig pardon, 'Grand Theft Lechon', the mayor's 'zero wanted stars' (WUSF, WLRN, 9 Dec)."),
  "gta6-florida-joker": ("The Florida Joker Said GTA 6 STOLE His Face. Now He's In It",
  "R11 real person (14 Dec): the trailer-1 news-flash prisoner he called himself, 'a mill or two', now credited under 'The Local Population' (PC Gamer, GamesRadar, VGC); Rockstar never said it's him."),
  "gta6-jason-snub": ("GTA 6's Jason Actor Was LEFT OUT at the Game Awards",
  "R11 real person behind Jason (12 Dec): Dylan Rourke not nominated while Perez won; fans' reasons attributed (Geeks + Gamers, GGRecon, GamesRadar)."),
  "gta6-jason-gator": ("Jason Walked Right Up to an ALLIGATOR in GTA 6 💀",
  "G1 single moment (10 Dec): an alligator grabs Jason; the game's psycho-profile warning is the payoff (Playlon free footage)."),
  "gta6-lucia-robbery": ("Lucia's Robbery in GTA 6 Went HORRIBLY Wrong 💀",
  "G1 gameplay story (6 Dec 2026): real free-to-use story gameplay, Lucia's check-cashing robbery ends in arrest."),
  "gta6-wrong-actress": ("Fans Named the WRONG Actress as GTA 6's Lucia",
  "VERIFIED 4 Dec 2026. Publishes 6 Dec 02:00 UTC (R10 myth test; real people behind Lucia). Script in gta_scripts.py. Sportskeeda: Dec 2023 fans' Ana Esposito theory (look, New York, Law & Order, no social media, voice), unconfirmed; Dexerto/LADbible: Manni L. Perez named via the TGA nomination, from New York, Law & Order: SVU. CTA: were fans close?"),
  "gta6-why-couple": ("The REAL Reason GTA 6 Is Built Around Jason and Lucia",
  "VERIFIED 5 Dec 2026. Publishes 6 Dec 17:00 UTC (E9 part 2, pays off just-friends). Script in gta_scripts.py. GamesRadar (3 Dec) on Rob Nelson to Slate: three protagonists again -> one -> 'What if we had a couple? And that was the a-ha moment.' Game Informer: Humphries 'people we could like, care about, and root for', 'natural chemistry', 'human connection is better than division'. CTA: ride or die or just friends?"),
  "gta6-movie-couples": ("Rockstar Named the MOVIES Behind GTA 6's Jason and Lucia",
  "VERIFIED 5 Dec 2026. Publishes 6 Dec 20:00 UTC (R10 real crime / real people behind Jason and Lucia). Script in gta_scripts.py. Game Informer: Humphries - couple on the run movies (Bonnie and Clyde, The Getaway, True Romance, Thelma and Louise, Out of Sight) + buddy movies (Riggs and Murtaugh, Butch and Sundance, Mike Lowry and Marcus Burnett); Rotten Tomatoes: Bad Boys = Miami-Dade detectives; WJLA: Vice City Miami-inspired. CTA: Bonnie and Clyde or Bad Boys?"),
  "gta6-meme-shark": ("Vacation Mode in GTA 6 Until Your Bank Account Shows Up",
  "M1 meme on REAL GAMEPLAY (5 Dec 2026): 8 s, a diver relaxing underwater with a shark right beside him (Fox's free-to-use footage, credited), line: me on vacation / my bank account. A joke, no fact claim."),
  "gta6-meme-one-more": ("Nobody Stops at Just One More Mission in GTA 6",
  "M1 meme on REAL GAMEPLAY (5 Dec 2026): 8 s, a night ride + gas station + parking the bike (Ftug's free-to-use footage, credited), line: me at 3am after 'just one more mission'. A joke, no fact claim."),
  "gta6-stunt-double": ("Lucia's SECRET Stunt Double in GTA 6 Finally Spoke Out",
  "VERIFIED 6 Dec 2026. Publishes 7 Dec 12:00 UTC (R11: real person behind Lucia). Script in gta_scripts.py. Complex (19 Nov): Victoria Lee revealed on Instagram she was Lucia's main stunt double ('the secret's finally out', 'keeping my mouth shut for years', other characters' stunts too, 'thousands of hours', 'blood, sweat, tears, and impact'); credits The Drama, Highest 2 Lowest (Hypebeast: Spike Lee; The Playlist: Zendaya). CTA: actress or stuntwoman?"),
  "gta6-love-score": ("GTA 6 Keeps SCORE of Jason and Lucia's Love",
  "VERIFIED 6 Dec 2026. Publishes 7 Dec 17:00 UTC (E9 part 1; part 2 on 8 Dec pays off the Old Goliath tree). Script in gta_scripts.py. TechRadar (1 Dec): Mark Tennant, VP Animation, 'natural, loving way', 'believable progression based on their overall investment in the relationship'; GTABase: 4 levels, what raises/lowers it, top level for the best ending; Gfinity (3 Dec): carving J+L 'will heavily increase your relationship status'."),
  "gta6-jason-house-michael": ("Jason's House in GTA 6 Is Full of MICHAEL's Secrets",
  "VERIFIED 6 Dec 2026. Publishes 7 Dec 20:00 UTC (cut of the long video 'Rockstar HID 20 Old GTA Secrets', public 6 Dec). Script in gta_scripts.py. KeenGamer: Marquis like Michael's, GPS shows Los Santos, Father/Son; Red Bull: Wind Chimes ringtone, Body Copy with Fabien LaRouche, Liberty City Mafioso memoir by the back door. Ends: the full story is on our channel."),
  "gta6-meme-cop": ("Me Passing a Cop in Real Life vs Me in GTA 6",
  "M1 meme (6 Dec 2026): 8 s 'me vs' two-clip joke: driving past police cars, then a wanted-stars chase. A joke, no fact claim."),
  "gta6-meme-dads-boat": ("Borrowing My Dad's Boat for One Hour in GTA 6",
  "M1 meme on REAL GAMEPLAY (6 Dec 2026, RESERVE): 8 s, a boat on fire then the wreck (Fox's free-to-use footage, credited), line: 'I'll bring your boat back in an hour, dad'. A joke, no fact claim."),
  "gta6-trailer-songs": ("GTA 6's trailers brought two old songs back to life",
  "RESERVE (evergreen), VERIFIED 20 Nov 2026. Script in gta_scripts.py. Tom Petty 'Love Is A Long Road' (1989) +36,979% Spotify after trailer 1 (IGN/GameSpot); The Pointer Sisters 'Hot Together' (1986) +182,000% in two hours after trailer 2 (TechRadar). CTA: which song on GTA 6's radio?"),
  "gta6-vice-city-1986": ("GTA 6 isn't our first trip to Vice City",
  "RESERVE (evergreen), VERIFIED 20 Nov 2026. Script in gta_scripts.py. GTA Vice City: PS2, Oct 2002, set in 1986, Miami-based, Tommy Vercetti voiced by Ray Liotta, 17.5M+ copies (Wikipedia). GTA 6: Leonida inspired by Florida, leads Jason Duval and Lucia Caminos (Destructoid). CTA: played the original?"),
}

# owner (16 Nov 2026): each video must look and feel different -> its own format, pace and opening style
# 18 Nov 2026 (cost): scripts written and verified by Claude in session (scripts/gta_scripts.py)
_SF = Path(__file__).resolve().parent.parent / "config" / "gta_scripts.json"
SCRIPTS = json.loads(_SF.read_text()) if _SF.exists() else {}

FORMATS = {
 # 18 Nov 2026: the old formats were gimmicks (checklists, countdowns, "Check." running gags) that produced fragments
 # the story reviewer rightly rejects. Now each is a story SHAPE and a tone, told in natural sentences.
 "gta6-ultimate-worth": "Tone: a friend helping you decide. Shape: the $20 question -> the three best extras, building to the best one -> an honest take.",
 "gta6-extended-look": "Tone: excited. Shape: one jaw-dropping feature after another, each bigger than the last.",
 "gta6-13-years": "Tone: nostalgic. Shape: a journey through the years, ending on the moment it finally arrives.",
 "gta6-ps5-space": "Tone: calm and practical. Shape: the problem -> the real number -> what to do about it.",
 "gta6-lucia": "Tone: warm, character-focused. Shape: the common belief -> the surprising history -> what really makes her a first.",
 "gta6-heat-vice-city": "Tone: upbeat news. Shape: the surprising real-world event -> the details -> the clever game reference.",
 "gta6-unlock-time": "Tone: urgent. Shape: who is already playing -> the times around the world -> the twist for the viewer.",
 "gta6-vice-city-research": "Tone: documentary. Shape: how it started -> what they did -> what it means for the game.",
 "gta6-no-disc": "Tone: curious. Shape: the empty box -> what the CEO actually said -> the bigger picture.",
 "gta6-almost-tokyo": "Tone: 'what if'. Shape: the cities GTA almost went to -> why they never happened -> why it always comes back to America.",
 "gta6-biggest-launches": "Tone: big-stakes sports commentary. Shape: the records GTA 5 set -> what GTA 6 is up against -> the question.",
 "gta6-real-florida": "Tone: travel story. Shape: each region in Rockstar's words -> the real place it is compared to.",
 "gta6-map-vs-florida": "Tone: playful. Shape: what Leonida captures -> the famous places Rockstar suggests it leaves out -> why (Rockstar's own words).",
 "gta6-india-price": "Tone: surprised. Shape: the 2013 price -> the 2026 price -> the twist in dollars.",
 "gta6-review-scores": "Tone: a big verdict being read out. Shape: the score -> the record it ties -> the perfect scores -> the honest criticism -> what everyone agrees on.",
 "gta6-cast-one-liners": "Tone: playful roll call. Shape: one character at a time, each with Rockstar's own one-liner, saving the funniest line for last.",
 "gta6-trailer2-record": "Tone: comeback story. Shape: the bad news -> the surprise drop -> the number -> the movie it beat -> the payoff.",
 "gta6-leak-war": "Tone: tense thriller. Shape: the 2022 break-in -> the leaked trailer -> the 2026 court fight.",
 "gta6-stream-record": "Tone: breathless live-sports record call. Shape: the crowd -> records falling one by one -> the one record left standing.",
 "gta6-dexter-apartment": "Tone: hushed, spooky true-crime. Shape: the discovery -> the building -> the creepy roof -> the boat -> not confirmed.",
 "gta6-story-length": "Tone: practical, a friend doing the maths. Shape: the question -> the hours -> the comparison -> the price per hour.",
 "gta6-sales-estimate": "Tone: sceptical business reporter. Shape: the huge number -> the catch -> the GTA 5 benchmark -> what Take-Two says.",
 "gta6-first-look-2021": "Tone: detective. Shape: the clue in 2021 -> the match in 2026 -> the details -> a fan theory, clearly labelled.",
 "gta6-official-sales": "Tone: big-number reveal, delighted. Shape: the movie-beating claim -> the official number -> the estimate it crushed -> GTA 5 -> the biggest film ever -> the verdict.",
 "gta6-console-best": "Tone: a friend who read the tests for you, practical. Shape: the scary number -> the rule for all -> last place -> the middle -> the winner.",
 "gta6-dating-lucia": "Tone: amused gossip. Shape: real couples arguing -> what the game asks of you -> the internet's two sides -> the twist inside the game.",
 "gta6-kodak-radio": "Tone: insider tip, quick and clear. Shape: the secret -> who hosts it -> the four posters, one by one -> the reward.",
 "gta6-weird-secrets": "Tone: amazed, escalating. Shape: Bigfoot -> stranger and stranger finds -> the real Florida dog -> an old friend from San Andreas.",
 "gta6-true-fat-jason": "Tone: playful. Shape: the silly mission -> the system -> the fan's recipe -> the anticlimax twist.",
 "gta6-lucia-actor": "Tone: fan-detective, warm. Shape: the hidden cameo -> who she is -> the tiny GTA 5 role -> the Online role -> who she is off screen -> Jason's actor.",
 "gta6-map-size": "Tone: practical myth-buster, quick. Shape: the question -> no official number -> what Rockstar has said -> what's reported -> how long it takes to cross.",
 "gta6-online-when": "Tone: a friend answering a worried player, calm. Shape: the bad news -> GTA 5 did the same -> no date -> a hint -> what's reported.",
 "gta6-zelda-score": "Tone: gossip about an internet war, amused. Shape: the two numbers -> why players are angry -> the twist (Zelda) -> the revenge.",
 "gta6-egg-tower": "Tone: insider tip turning spooky. Shape: the climb -> the egg nest -> the cutscene -> the light in the sky -> the alien rescue -> the joke achievement.",
 "gta6-xbox-60fps": "Tone: insider tip, quick and practical. Shape: the lock -> who found the trick -> what you need -> three steps -> the catch -> the risk.",
 "gta6-jason-army": "Tone: character study, thoughtful. Shape: the surprise -> Rockstar's own words, one line at a time -> the story lead's quote -> the open question.",
 "gta6-real-cheetah": "Tone: amused luxury reveal. Shape: it's real -> who built it -> what it is -> where -> how to buy -> the in-game price -> the GTA 5 precedent -> the joke.",
 "gta6-chiliad-secret": "Tone: nostalgic detective. Shape: the clue in GTA 6 -> where you hear it -> the 2013 mystery -> the 2017 answer -> the new hint.",
 "gta6-lucia-liberty": "Tone: warm, character origin story. Shape: the surprise (not from Vice City) -> where she's from -> how she was raised -> prison -> the way out -> what she wants -> the question.",
 "gta6-money-glitch": "Tone: practical, insider tip. Shape: the update -> what it fixed -> what it didn't -> how the glitch works -> the money -> why players skip it -> the question.",
 "gta6-jason-landlord": "Tone: dry and funny. Shape: the dream (no rent) -> the landlord reveal -> who he really is -> the real price -> his friend Cal -> deal or no deal.",
 "gta6-44-million": "Tone: big-number showdown. Shape: the claim -> who says it -> the number -> movie vs movie vs GTA -> the official number -> the caveat -> the question.",
 "gta6-fortnite-drop": "Tone: rivalry, sports-commentary energy. Shape: the hit -> how many played -> who lost players -> it was predicted -> the caveat -> pick a side.",
 "gta6-outsold-consoles": "Tone: big-number countdown, delighted. Shape: the claim -> the number -> three consoles beaten one by one -> the near miss -> the all-time list -> GTA 5's bar.",
 "gta6-lucia-looks": "Tone: insider tip, warm. Shape: the hidden looks -> where they hide -> scan -> salon -> the counts (Lucia, Jason, extras) -> nobody told you -> makeup tip -> pick a side.",
 "gta6-ps-record": "Tone: big-number record call, delighted. Shape: Sony's verdict -> players -> hours -> the years maths -> average -> the at-once record -> new PS5s -> the missing number -> pick a side.",
 "gta6-steal-cars": "Tone: practical, a friend explaining the new rules. Shape: the irony -> Rockstar's own words -> tool one -> its perk -> tool two -> how -> smash option -> the old trick -> the tracker catch -> pick a side.",
 "gta6-mario-caps": "Tone: playful treasure hunt. Shape: the secret -> where -> three steps -> the finder's shortcut -> the reward -> tested -> who wears it better.",
 "gta6-lose-cash": "Tone: urgent friendly warning. Shape: the loss -> it used to be kinder -> why it matters -> three ways to keep it -> the catches -> pick a side.",
 "gta6-lucia-svu": "Tone: warm reveal, a fan telling a friend. Shape: the surprise role -> who she is -> the boxer -> her own words -> big break + award -> more shows -> Lucia's prison start -> Game Awards -> should she win?",
 "gta6-cut-tennis": "Tone: behind-the-scenes, a little sad then a smile. Shape: GTA 5 had it -> who told -> tennis -> cinema -> decorating -> crawling (joke) -> why -> what survived -> not coming back -> pick a side.",
 "gta6-black-friday": "Tone: money-saving friend, urgent. Shape: no sale -> stores -> US price -> the UK way -> 3 numbered deals -> boxed -> check first -> buy or wait.",
 "gta6-niko-cameo": "Tone: excited spoiler chat. Shape: warning -> who -> his job -> how it happened -> voice -> the jingle -> late addition -> still in play -> Liberty City -> secret lasted 3 days -> pick a side.",
 "gta6-pc-port": "Tone: tech news, wry. Shape: fans vs Take-Two -> the takedown -> 3,007 copies -> why -> Discords -> the catch -> fps -> prison opening -> no PC version -> wait or buy.",
 "gta6-ages": "Tone: fun gossip, 'wait, really?'. Shape: licences found -> feel old -> Jason's age -> his height + home -> Lucia's age + height -> Liberty City (GTA 4) -> her birthday -> the day after launch -> fans not Rockstar -> pick a side.",
 "gta6-four-heroes": "Tone: behind-the-scenes, thoughtful. Shape: the road not taken -> GTA 5's three -> who said it -> the question -> the worry -> the choice -> I love them both -> chemistry is hard -> 'I think we've got it' -> two or four.",
 "gta6-snap-gun": "Tone: heist tip from a friend, quick. Shape: the problem -> the tool -> 3 numbered steps -> how to use -> the alarm catch -> pro move -> pick a side.",
 "gta6-break-up": "Tone: relationship debate, a little dramatic. Shape: the question -> press disagrees -> Rockstar quote 1 -> quote 2 -> the late-night calls -> the twist -> partners stay -> your choices matter -> the answer -> pick a side.",
 "gta6-patch-fix": "Tone: helpful, relieved. Shape: the pain -> it was a bug -> the update -> 4 fixes as a list of wins -> the funny one -> size -> still check -> pick a side.",
 "gta6-lucia-flowers": "Tone: amused gossip you send to your partner. Shape (E7, 25-35 s): the real husband -> the game's prompts -> 'Lucia will appreciate this' -> flowers + ice cream -> his reason -> 'training the men' -> yes or no + send.",
 "gta6-lucia-files-1": "Tone: fan file, a friend briefing you. Shape: Lucia Files #1 -> who Vicki is -> where she works -> Jason away, Lucia's chapter -> the heist plan -> no romance -> the casting twist -> not confirmed -> prison echo -> Vicki or Jason.",
 "gta6-hunting": "Tone: practical, a friend who found easy money. Shape: the $2,500 boar -> who Bret is -> 3 numbered steps -> the condition catch -> clean shot -> pro move -> boars collected -> hunting or robbing.",
 "gta6-tourist-trap": "Tone: urgent friendly warning (E7, 25-35 s). Shape: move your money -> the fire -> what you lose -> fitness -> the $5,000 fix -> what stays -> send + yes or no.",
 "gta6-lose-cops": "Tone: insider tips, calm and cool. Shape: they remember you -> the icons -> six stars vs GTA 5 -> 3 numbered moves -> the catch -> Rockstar's quote -> three stars -> hide or floor it.",
 "gta6-lucia-files-2": "Tone: warm insider, Lucia fan. Shape: Lucia Files #2 -> where -> 3 numbered steps -> the scene -> the catch (Chapter 1 only, no replay) -> why it matters (100%) -> which Lucia.",
 "gta6-michael-boat": "Tone: delighted detective. Shape: stolen boat in Jason's yard -> the model -> the GPS proof (Los Santos map) -> GTA 5 Father/Son -> where it ended up -> Ned Luke's joke -> tip -> keep or give back.",
 "gta6-sheriff-truck": "Tone: sneaky friend sharing a trick (E7, 25-35 s). Shape: own a sheriff truck -> where -> register -> reroll -> what it keeps -> the catch -> pick a side.",
 "gta6-love-meter": "Tone: playful couple debate (E7, 25-35 s). Shape: one day apart -> 4 levels -> what drops it -> the player -> why it matters -> the fix -> too clingy?",
 "gta6-skunk-ape": "Tone: campfire story, spooky then funny. Shape: GTA 6 has a Bigfoot -> its name -> a sighting -> the flyer -> Kirk at night -> clues -> the chase -> the effigy -> the boar twist -> San Andreas nod -> real or not?",
 "gta6-lucia-files-3": "Tone: true-crime file, calm and direct. Shape: Lucia locked up -> the prologue -> why (family) -> taught to fight -> how she got out (sheer luck) -> Jason gets ready -> pickup -> her promise -> the bandana twist -> full story on the channel -> family or excuse?",
 "gta6-lucia-fear": "Tone: punchy debate (E7, 25-35 s). Shape: her biggest fear -> who said it -> Lucia was raised to fight -> the actress fights too -> but it's a couple -> full story -> who needs who?",
 "gta6-ufo-trophy": "Tone: late-night X-Files story. Shape: GTA 5's 12-year UFO hunt -> GTA 6 hands you one -> where -> when -> the car -> the light -> the abduction -> help her -> taken instead -> the trophy -> three days gone -> which UFO secret wins?",
 "gta6-hell-mission": "Tone: deadpan horror-comedy walkthrough. Shape: you can fight Satan -> the garage -> night only -> Beelzebub -> the van -> the campfire -> into Hell -> how to hurt him -> rewards -> the unverified upgrade -> when you can do it -> too far?",
 "gta6-love-lock": "Tone: quick 'know this' tip (E7, 25-35 s). Shape: a hidden lock -> what normally drops it -> beat the story -> the padlock -> what it means -> nobody noticed -> cheat code or killjoy?",
 "gta6-belville-house": "Tone: X-Files fan detective (R10 jaw-drop secret, 25-35 s). Shape: hid 5 years early -> the 2021 photo -> first screenshot? -> it's real -> the man in the garage -> his rules -> J and L -> crazy or right?",
 "gta6-vice-portal": "Tone: nostalgic, wide-eyed (R10 jaw-drop secret, 25-35 s). Shape: a portal to 2002 -> the tower -> 12 substations -> the cheat -> the reactor at night -> the old Malibu Club -> Tommy's shirt -> worth it?",
 "gta6-eat-first": "Tone: friend who caught you doing it wrong (R10 playing it wrong, 25-35 s). Shape: you skip meals -> what food does -> what that means -> 3 numbered fixes -> the binge catch -> pick a side + send.",
 "gta6-first-person": "Tone: Rockstar vs fans, wry (R10, 25-35 s). Shape: the trick is dead -> no option -> how the trick worked -> the update -> the patch-note line -> bug vs feature -> fans fire back -> right call?",
 "gta6-lucia-first": "Tone: myth-buster with a verdict (R10 myth test, 25-35 s). Shape: the myth -> 1997's four women -> GTA 2's two -> but no voices -> Lucia has a story -> prison -> 'first proper leading lady' -> which is it?",
 "gta6-lucia-maa": "Tone: a friend telling a family story, warm then dramatic (H1 Hinglish, 25-35 s). Shape: her biggest dream is her mom's -> taught to fight -> jail for family -> sheer luck -> smart moves for mom's dream -> since Liberty City -> best or worst for Jason -> lucky charm ya barbaadi?",
 "gta6-bonnie-clyde": "Tone: true-crime narrator (R10 real crime, 30-40 s). Shape: a real outlaw couple -> Bloomberg 2022 -> the 1930s couple -> mostly small stores -> $5 or $10 -> trailer 1's ending -> masks on -> sound familiar -> pick a side.",
 "gta6-music-best": "Tone: a lawyer making a fun case (R10 hot take, 25-35 s). Shape: the hot take -> exhibit one: Billboard No. 1 -> a first -> exhibit two: the Justice score -> 3 hours -> 24 stations -> GTA 6 or Vice City 2002?",
 "gta6-pov-jason": "Tone: second-person POV, cinematic (R10 POV, 25-35 s). Shape: you want an easy life -> it gets harder -> grifters -> Army -> the Keys -> try something new -> then Lucia -> best or worst -> walk away or ride?",
 "gta6-billboard-no1": "Tone: chart-show countdown, delighted (R10 number that breaks brains, 25-35 s). Shape: first ever No. 1 -> the chart -> 165,000 vs Olivia Rodrigo -> vinyl record -> streams -> the old best (No. 29) -> hype or best?",
 "gta6-lucia-using": "Tone: juicy couple debate (R10 couple drama, 25-35 s). Shape: is she using him? -> her motto -> her way out -> no matter what it takes -> Jason's side -> best or worst -> love or using?",
 "gta6-cal-dost": "Tone: a friend roasting the group's conspiracy guy, affectionate (H1 Hinglish, 25-35 s). Shape: Jason's friend asks 'what if the internet is true' -> Cal Hampton -> safest at home -> beers, tabs, Coast Guard radio -> birds -> psychopaths in charge -> Jason has bigger plans -> paagal ya samajhdaar + send to your Cal.",
 "gta6-jimmy-door": "Tone: wide-eyed 'you won't believe who's at the door' (R10 jaw-drop older GTA, 25-35 s). Shape: turn Michael's son away -> Jimmy -> Michael, GTA 5 hero -> chapter 4 club security -> VIP spot -> influencer now -> your choice -> never seen again -> let him in?",
 "gta6-downgrade": "Tone: myth-busting detective (R10 Rockstar vs fans, 25-35 s). Shape: it didn't -> the claims -> the test -> same shadows -> the weather -> stuck then fixed -> clouds -> sun back -> downgrade or rain?",
 "gta6-settings-stop": "Tone: friend grabbing your controller (R10 playing it wrong, 25-35 s). Shape: stop -> aim = difficulty -> helmet -> compass -> icons -> fishing taps -> safe zone -> settings first or chaos?",
 "gta6-manni-decade": "Tone: a friend making a passionate case (R10 hot take, 45-50 s). Shape: almost a decade -> Thanksgiving post -> grateful -> before trailer 1 -> GTA 5 Clubber 2 -> nominated -> vs James Bond -> the others -> my take -> Lucia or Bond?",
 "gta6-arthur-dil": "Tone: a friend who loved RDR2, emotional (H1 Hinglish, 40-50 s). Shape: Arthur jaisa connection -> RDR2's Arthur -> Rob Nelson -> RDR2 depth -> multiple heroes like GTA 5 -> the switch example -> no voice -> feeling of concern -> same as Arthur -> Jason-Lucia or Arthur?",
 "gta6-just-friends": "Tone: curious, insider (E9 part 1, 45-50 s). Shape: can stay just friends -> Game Informer -> platonic baseline -> optional romance -> build or skip -> strange part -> there from very early -> why a couple? -> one-line answer -> lovers or partners + Part 2 tomorrow.",
 "gta6-dylan-bro": "Tone: wide-eyed career glow-up (R10 jaw-drop, 45-50 s). Shape: started as Bro 1 -> Dylan Rourke, Shooter -> Modern Family, Grey's -> Station 19 -> comedy training -> Jason, first game -> followers 10k to 52k -> his message -> did he nail it?",
 "gta6-wrong-actress": "Tone: detective myth-buster with a twist (R10 myth test, 45-50 s). Shape: fans were sure -> Ana Esposito -> the clues -> no social media -> voice -> TGA names Manni -> busted -> twist: clues fit Manni -> New York + SVU -> close or way off?",
 "gta6-why-couple": "Tone: insider paying off yesterday's cliffhanger (E9 part 2, 50-55 s). Shape: yesterday: just friends, so why a couple? -> three heroes again like GTA 5 -> one -> a couple = a-ha moment -> Humphries -> crime is wild, needs to feel real -> like, care about, root for -> like each other -> natural chemistry -> the one line: connection over division -> ride or die or friends?",
 "gta6-movie-couples": "Tone: movie-nerd friend, delighted (R10 real crime, 40-45 s). Shape: the movies + one is Miami -> Humphries -> Bonnie and Clyde -> their store robbery -> Getaway + True Romance -> buddy movies -> Bad Boys, Miami detectives -> Vice City = Miami -> lovers + buddies -> Bonnie and Clyde or Bad Boys?",
  "gta6-stunt-double": "Tone: wide-eyed reveal of a hidden person (R11 real person, 45-50 s). Shape: a woman you've never seen -> Victoria Lee, main stunt double -> secret's out -> silent for years -> Lucia's action -> other characters -> thousands of hours -> blood, sweat, tears -> impact joke -> film credits -> actress or stuntwoman?",
  "gta6-love-score": "Tone: playful couple insider (E9 part 1, 45-50 s). Shape: couple from the start, keeping it is on you -> Tennant -> natural, loving way -> progression -> the game keeps score -> 4 levels -> what raises it -> drink -> hands -> what drops it -> best ending -> a giant tree? -> Part 2 tomorrow.",
  "gta6-jason-house-michael": "Tone: delighted detective (cut of the long video, 40-45 s). Shape: Michael's stuff at Jason's -> the sailboat -> a Marquis -> Jimmy sold it -> GPS Los Santos -> phone -> Wind Chimes -> Body Copy -> Liberty City memoir -> twenty secrets -> which callback + full story on the channel.",
 "gta6-trailer-songs": "Tone: music nerd, delighted. Shape: the claim -> song one + number -> Florida link -> song two, bigger -> comparison.",
 "gta6-vice-city-1986": "Tone: nostalgic friend. Shape: not the first trip -> 2002 game facts -> the hit -> the new Vice City -> the new leads.",
}

# publish times (UTC); 5 a day, every 3 h over the US day (owner, 16 Nov: 5 a day)
PLAN = [
 ("2026-11-16", "2026-11-16T20:00:00Z", "gta6-cheaper-than-gta5"),
 ("2026-11-16", "2026-11-16T23:00:00Z", "gta6-florida-man"),
 ("2026-11-16", "2026-11-17T02:00:00Z", "gta6-trailer-record"),
 ("2026-11-16", "2026-11-16T17:00:00Z", "gta6-not-on-pc"),
 ("2026-11-17", "2026-11-18T11:00:00Z", "gta6-ultimate-worth"),
 ("2026-11-17", "2026-11-17T17:00:00Z", "gta6-extended-look"),
 ("2026-11-17", "2026-11-17T20:00:00Z", "gta6-13-years"),
 ("2026-11-17", "2026-11-17T23:00:00Z", "gta6-ps5-space"),
 ("2026-11-17", "2026-11-18T02:00:00Z", "gta6-lucia"),
 ("2026-11-17", "2026-11-18T14:00:00Z", "gta6-heat-vice-city"),   # made 17 Nov as the approved story-format sample
 ("2026-11-17", "2026-11-18T17:00:00Z", "gta6-unlock-time"),   # started by hand 18 Nov 07:35Z (the 00:17Z daily run was held)
 # 18 Nov 2026: gta6-vice-city-research dropped twice at the script check (its payoff and quote were not verifiable first-hand); slot left empty
 ("2026-11-17", "2026-11-18T23:00:00Z", "gta6-no-disc"),   # started by hand 18 Nov 07:35Z (the 00:17Z daily run was held)
 ("2026-11-17", "2026-11-19T02:00:00Z", "gta6-map-vs-florida"),   # started by hand 18 Nov 07:35Z (the 00:17Z daily run was held)
 ("2026-11-18", "2026-11-19T14:00:00Z", "gta6-biggest-launches"),   # made 18 Nov as the first test of pre-written scripts
 ("2026-11-20", "2026-11-20T12:00:00Z", "gta6-india-price"),   # 19 Nov 17:00 slot missed (held); v2 at 17:30 IST
 ("2026-11-19", "2026-11-19T20:00:00Z", "gta6-leak-war"),
 ("2026-11-19", "2026-11-19T23:00:00Z", "gta6-almost-tokyo"),
 ("2026-11-19", "2026-11-20T02:00:00Z", "gta6-real-florida"),
 ("2026-11-20", "2026-11-20T14:00:00Z", "gta6-florida-man"),   # remake in the new style (16 Nov version: 21 views at 48 h)
 ("2026-11-20", "2026-11-20T17:00:00Z", "gta6-not-on-pc"),     # remake in the new style (16 Nov version: 6 views at 48 h)
 ("2026-11-20", "2026-11-20T20:00:00Z", "gta6-review-scores"),
 ("2026-11-20", "2026-11-20T23:00:00Z", "gta6-cast-one-liners"),
 ("2026-11-20", "2026-11-21T02:00:00Z", "gta6-trailer2-record"),
 ("2026-11-21", "2026-11-21T14:00:00Z", "gta6-stream-record"),
 ("2026-11-21", "2026-11-21T17:00:00Z", "gta6-dexter-apartment"),
 ("2026-11-21", "2026-11-21T20:00:00Z", "gta6-story-length"),
 ("2026-11-21", "2026-11-21T23:00:00Z", "gta6-sales-estimate"),
 ("2026-11-21", "2026-11-22T02:00:00Z", "gta6-first-look-2021"),
 ("2026-11-21", "2026-11-21T23:00:00Z", "gta6-official-sales"),   # 21 Nov remake: official numbers replaced the estimate (started by hand)
 ("2026-11-22", "2026-11-22T12:00:00Z", "gta6-console-best"),
 ("2026-11-22", "2026-11-22T14:00:00Z", "gta6-dating-lucia"),
 ("2026-11-22", "2026-11-22T17:00:00Z", "gta6-kodak-radio"),
 ("2026-11-22", "2026-11-22T20:00:00Z", "gta6-weird-secrets"),
 ("2026-11-22", "2026-11-23T02:00:00Z", "gta6-true-fat-jason"),
 ("2026-11-23", "2026-11-23T12:00:00Z", "gta6-lucia-actor"),
 ("2026-11-23", "2026-11-23T14:00:00Z", "gta6-map-size"),
 ("2026-11-23", "2026-11-23T17:00:00Z", "gta6-online-when"),
 ("2026-11-23", "2026-11-23T20:00:00Z", "gta6-zelda-score"),
 ("2026-11-23", "2026-11-24T02:00:00Z", "gta6-egg-tower"),
 ("2026-11-24", "2026-11-24T12:00:00Z", "gta6-xbox-60fps"),
 ("2026-11-24", "2026-11-24T14:00:00Z", "gta6-jason-army"),
 ("2026-11-24", "2026-11-24T17:00:00Z", "gta6-real-cheetah"),
 ("2026-11-24", "2026-11-24T20:00:00Z", "gta6-chiliad-secret"),
 ("2026-11-24", "2026-11-25T02:00:00Z", "gta6-outsold-consoles"),
 ("2026-11-25", "2026-11-25T12:00:00Z", "gta6-lucia-liberty"),
 ("2026-11-25", "2026-11-25T14:00:00Z", "gta6-money-glitch"),
 ("2026-11-25", "2026-11-25T17:00:00Z", "gta6-jason-landlord"),
 ("2026-11-25", "2026-11-25T20:00:00Z", "gta6-44-million"),
 ("2026-11-25", "2026-11-26T02:00:00Z", "gta6-fortnite-drop"),
 ("2026-11-26", "2026-11-26T12:00:00Z", "gta6-lucia-looks"),
 ("2026-11-26", "2026-11-26T14:00:00Z", "gta6-ps-record"),
 ("2026-11-26", "2026-11-26T17:00:00Z", "gta6-steal-cars"),
 ("2026-11-26", "2026-11-26T20:00:00Z", "gta6-mario-caps"),
 ("2026-11-26", "2026-11-27T02:00:00Z", "gta6-lose-cash"),
 ("2026-11-27", "2026-11-27T12:00:00Z", "gta6-lucia-svu"),
 ("2026-11-27", "2026-11-27T14:00:00Z", "gta6-cut-tennis"),
 ("2026-11-27", "2026-11-27T17:00:00Z", "gta6-black-friday"),
 ("2026-11-27", "2026-11-27T20:00:00Z", "gta6-niko-cameo"),
 ("2026-11-27", "2026-11-28T02:00:00Z", "gta6-pc-port"),
 ("2026-11-28", "2026-11-28T12:00:00Z", "gta6-ages"),
 ("2026-11-28", "2026-11-28T14:00:00Z", "gta6-four-heroes"),
 ("2026-11-28", "2026-11-28T17:00:00Z", "gta6-snap-gun"),
 ("2026-11-28", "2026-11-28T20:00:00Z", "gta6-break-up"),
 ("2026-11-28", "2026-11-29T02:00:00Z", "gta6-patch-fix"),
 ("2026-11-29", "2026-11-29T12:00:00Z", "gta6-lucia-flowers"),
 ("2026-11-29", "2026-11-29T14:00:00Z", "gta6-lucia-files-1"),
 ("2026-11-29", "2026-11-29T17:00:00Z", "gta6-hunting"),
 ("2026-11-29", "2026-11-29T20:00:00Z", "gta6-tourist-trap"),
 ("2026-11-29", "2026-11-30T02:00:00Z", "gta6-lose-cops"),
 ("2026-11-30", "2026-11-30T12:00:00Z", "gta6-lucia-files-2"),
 ("2026-11-30", "2026-11-30T14:00:00Z", "gta6-michael-boat"),
 ("2026-11-30", "2026-11-30T17:00:00Z", "gta6-sheriff-truck"),
 ("2026-11-30", "2026-11-30T20:00:00Z", "gta6-love-meter"),
 ("2026-11-30", "2026-12-01T02:00:00Z", "gta6-skunk-ape"),
 ("2026-12-01", "2026-12-01T12:00:00Z", "gta6-lucia-files-3"),
 ("2026-12-01", "2026-12-01T14:00:00Z", "gta6-lucia-fear"),
 ("2026-12-01", "2026-12-01T17:00:00Z", "gta6-ufo-trophy"),
 ("2026-12-01", "2026-12-01T20:00:00Z", "gta6-hell-mission"),
 ("2026-12-01", "2026-12-02T02:00:00Z", "gta6-love-lock"),
 ("2026-12-02", "2026-12-02T12:00:00Z", "gta6-belville-house"),
 ("2026-12-02", "2026-12-02T14:00:00Z", "gta6-vice-portal"),
 ("2026-12-02", "2026-12-02T17:00:00Z", "gta6-eat-first"),
 ("2026-12-02", "2026-12-02T20:00:00Z", "gta6-first-person"),
 ("2026-12-02", "2026-12-03T02:00:00Z", "gta6-billboard-no1"), ("2026-12-03", "2026-12-03T12:00:00Z", "gta6-lucia-first"),
 ("2026-12-03", "2026-12-03T14:00:00Z", "gta6-lucia-maa"),
 ("2026-12-03", "2026-12-03T17:00:00Z", "gta6-bonnie-clyde"),
 ("2026-12-03", "2026-12-03T20:00:00Z", "gta6-music-best"),
 ("2026-12-03", "2026-12-04T02:00:00Z", "gta6-pov-jason"),
 ("2026-12-04", "2026-12-04T12:00:00Z", "gta6-lucia-using"),
 ("2026-12-04", "2026-12-04T14:00:00Z", "gta6-cal-dost"),
 ("2026-12-04", "2026-12-04T17:00:00Z", "gta6-jimmy-door"),
 ("2026-12-04", "2026-12-04T20:00:00Z", "gta6-downgrade"),
 ("2026-12-04", "2026-12-05T02:00:00Z", "gta6-settings-stop"),
 ("2026-12-05", "2026-12-05T12:00:00Z", "gta6-manni-decade"),
 ("2026-12-05", "2026-12-05T14:00:00Z", "gta6-meme-you-pick"),
 ("2026-12-05", "2026-12-05T17:00:00Z", "gta6-just-friends"),
 ("2026-12-05", "2026-12-05T20:00:00Z", "gta6-dylan-bro"),
 ("2026-12-05", "2026-12-06T02:00:00Z", "gta6-meme-five-minutes"),
 ("2026-12-06", "2026-12-06T12:00:00Z", "gta6-wrong-actress"),     # from RESERVE: real people behind Lucia (R11)
 ("2026-12-06", "2026-12-06T14:00:00Z", "gta6-meme-date-lucia"),   # from RESERVE: M1 meme #3
 ("2026-12-06", "2026-12-06T17:00:00Z", "gta6-why-couple"),        # E9 part 2 (same slot as part 1)
 ("2026-12-06", "2026-12-06T20:00:00Z", "gta6-movie-couples"),
 ("2026-12-06", "2026-12-07T02:00:00Z", "gta6-tank-army"),         # 6 Dec: G1 gameplay story (memes stopped)
 ("2026-12-07", "2026-12-07T12:00:00Z", "gta6-stunt-double"),      # R11 real person behind Lucia
 ("2026-12-06", "2026-12-06T15:00:00Z", "gta6-lucia-robbery"),     # 6 Dec: G1 gameplay story, made in session for TODAY 20:30 IST (owner: "from today itself"); 7 Dec 14:00 slot left empty for the YouTube upload quota
 ("2026-12-07", "2026-12-07T17:00:00Z", "gta6-love-score"),        # E9 part 1 (part 2 8 Dec 17:00)
 ("2026-12-07", "2026-12-07T20:00:00Z", "gta6-jason-house-michael"),  # cut of the 6 Dec long video
 ("2026-12-07", "2026-12-08T02:00:00Z", "gta6-jason-beach-trip"),
 ("2026-12-08", "2026-12-08T12:00:00Z", "gta6-jason-prison-run"),  # 6 Dec: G1 gameplay story made in session (fIyX footage)  # 6 Dec: G1 gameplay story (memes stopped; replaced meme-one-more)
 ("2026-12-08", "2026-12-08T14:00:00Z", "gta6-lucia-one-jacket"),  # 7 Dec run: G1 #5 (Ftug shopping footage)
 ("2026-12-08", "2026-12-08T17:00:00Z", "gta6-love-tree"),         # E9 part 2 (part 1 love-score, same slot)
 ("2026-12-08", "2026-12-08T20:00:00Z", "gta6-boss-root"),         # R11 real person behind Jason's boss
 ("2026-12-08", "2026-12-09T02:00:00Z", "gta6-cal-moynihan"),      # R11 real person behind Jason's friend
 ("2026-12-09", "2026-12-09T12:00:00Z", "gta6-lucia-mom"),         # 8 Dec run: R11 real person behind Lucia's mother (12:00 = best slot)
 ("2026-12-09", "2026-12-09T14:00:00Z", "gta6-jason-wasted"),      # G1 fail cut
 ("2026-12-09", "2026-12-09T17:00:00Z", "gta6-jason-dive"),        # G1 + E9 part 1 (part 2: Sir Todd, 10 Dec 17:00)
 ("2026-12-09", "2026-12-09T20:00:00Z", "gta6-kenton-montano"),    # R11 real person behind Jason's dive boss
 ("2026-12-09", "2026-12-10T02:00:00Z", "gta6-raul-perez"),        # R11 real person behind Raul
 ("2026-12-10", "2026-12-10T12:00:00Z", "gta6-lucia-drive-thru"),  # 8 Dec session: G1 from new Mac footage (Ftug robbery); the game's own message on screen
 ("2026-12-10", "2026-12-10T14:00:00Z", "gta6-jason-car-sea"),     # 8 Dec session: G1 + E9 part 1 (part 2 island-fight, 11 Dec 14:00)
 ("2026-12-10", "2026-12-10T17:00:00Z", "gta6-sir-todd"),          # 9 Dec run: G1 + E9 part 2 of jason-dive (same slot)
 ("2026-12-10", "2026-12-10T20:00:00Z", "gta6-jason-quiet"),       # 9 Dec run: R11 Rockstar's words on Jason
 ("2026-12-10", "2026-12-11T02:00:00Z", "gta6-real-dimez"),        # 9 Dec run: R11 real rappers behind the Real Dimez
 ("2026-12-11", "2026-12-11T12:00:00Z", "gta6-jason-secret-son"),   # 10 Dec run: R11 Jason + Lucia people story (best slot)
 ("2026-12-11", "2026-12-11T14:00:00Z", "gta6-jason-island-fight"),  # 8 Dec session: E9 part 2 of car-sea, same slot next day
 ("2026-12-11", "2026-12-11T17:00:00Z", "gta6-kordell-tyson"),      # 10 Dec run: R11 famous name (Michael Jai White)
 ("2026-12-11", "2026-12-11T20:00:00Z", "gta6-radio-stars"),        # 10 Dec run: R11 famous names on the radio
 ("2026-12-11", "2026-12-12T02:00:00Z", "gta6-jason-gator"),        # 10 Dec run: G1 single moment (2nd G1 of the day)
 ("2026-12-12", "2026-12-12T12:00:00Z", "gta6-lucia-denzel"),       # 11 Dec run: R11 famous names, Lucia story (best slot)
 ("2026-12-12", "2026-12-12T17:00:00Z", "gta6-jason-fishing"),      # 11 Dec run: R11 + F80 relatable players story
 ("2026-12-12", "2026-12-12T20:00:00Z", "gta6-little-sam"),         # 11 Dec run: real-person mystery (Sam Houser)
 ("2026-12-12", "2026-12-12T23:00:00Z", "gta6-jason-bridge-jump"),  # 11 Dec run: G1. Not 14:00: kordell-tyson was approved without publish_at and sits at 12 Dec 13:30, island-fight at 12 Dec 02:00 (F81)
 ("2026-12-13", "2026-12-13T14:00:00Z", "gta6-jason-flying-tip"),   # 11 Dec run: G1 for 13 Dec (radio-stars took 13 Dec 02:00, gator 13 Dec 13:30; F81). The hangar-only plane story (no ending) was swapped for this one
 ("2026-12-13", "2026-12-13T12:00:00Z", "gta6-perez-wins"),         # 12 Dec run: R11 famous name (Game Awards win), best slot (R8)
 ("2026-12-13", "2026-12-13T17:00:00Z", "gta6-girls-gta"),          # 12 Dec run: relatable Lucia story (F78/F80)
 ("2026-12-13", "2026-12-13T20:00:00Z", "gta6-jason-quad"),         # 12 Dec run: G1 part 2 of bridge-jump (the footage has two parts)
 ("2026-12-13", "2026-12-14T02:00:00Z", "gta6-jason-snub"),         # 12 Dec run: R11 real person behind Jason
 ("2026-12-14", "2026-12-14T12:00:00Z", "gta6-lucia-travis"),       # 13 Dec run: R11 famous name + Lucia (best slot)
 ("2026-12-14", "2026-12-14T14:00:00Z", "gta6-jason-cop-call"),     # 13 Dec run: G1 (BrUkf cut, the call's own words)
 ("2026-12-14", "2026-12-14T17:00:00Z", "gta6-lucia-theory"),       # 13 Dec run: relatable side-taking Lucia story (fishing pattern: likes)
 ("2026-12-14", "2026-12-14T20:00:00Z", "gta6-jason-ev"),           # 13 Dec run: G1 (YUUqK cut, the game's DEFUSE/PROVOKE)
 ("2026-12-14", "2026-12-15T02:00:00Z", "gta6-actors-dating"),      # 13 Dec run: R11 real people behind Jason and Lucia
 ("2026-12-15", "2026-12-15T12:00:00Z", "gta6-lana-husband"),       # 14 Dec run: R11 famous name (best slot)
 ("2026-12-15", "2026-12-15T14:00:00Z", "gta6-jason-hangar"),       # 14 Dec run: G1, the last fresh gameplay cut (footage out: 1 G1)
 ("2026-12-15", "2026-12-15T17:00:00Z", "gta6-actors-uta"),         # 14 Dec run: R11 real people behind Jason and Lucia
 ("2026-12-15", "2026-12-15T20:00:00Z", "gta6-jason-lucia-pigs"),   # 14 Dec run: R11 + real Miami (absurd news)
 ("2026-12-15", "2026-12-16T02:00:00Z", "gta6-florida-joker"),      # 14 Dec run: R11 real person + trailer 1
 # 15 Dec run: no fresh gameplay left -> 0 G1 (F84/F85); 2 Dylan Rourke stories (jason-snub: 2,907 YouTube in a day)
 ("2026-12-16", "2026-12-16T12:00:00Z", "gta6-rourke-reply"),
 ("2026-12-16", "2026-12-16T14:00:00Z", "gta6-haines-ghosted"),
 ("2026-12-16", "2026-12-16T17:00:00Z", "gta6-lucia-marvel"),
 ("2026-12-16", "2026-12-16T20:00:00Z", "gta6-fake-couple"),
 ("2026-12-16", "2026-12-17T02:00:00Z", "gta6-wrong-jason"),
 # 16 Dec run: no fresh gameplay -> 0 G1; people behind Jason and Lucia + one couple secret
 ("2026-12-17", "2026-12-17T12:00:00Z", "gta6-lucia-regular"),
 ("2026-12-17", "2026-12-17T14:00:00Z", "gta6-raul-nephew"),
 ("2026-12-17", "2026-12-17T17:00:00Z", "gta6-rourke-bafta"),    # F86: strongest people story in the slot Instagram holds least
 ("2026-12-17", "2026-12-17T20:00:00Z", "gta6-jason-confess"),
 ("2026-12-17", "2026-12-18T02:00:00Z", "gta6-actors-secret"),
]


# 20 Nov 2026 (owner away 21-27 Nov): evergreen scripts (no time words) that fill any GTA slot the script desk
# could not fill. Each needs a finished, fact-checked script in scripts/gta_scripts.py. The daily run uses them in
# this order and only once.
# 1 Dec 2026: both reserves (gta6-trailer-songs, gta6-vice-city-1986) put 4-7 s lines on 1.5-2.6 s shots, which ran on
# into other scenes; they fail the new picture-vs-words rules. The daily run writes new reserves that pass.
RESERVE = []   # 6 Dec 2026: memes stopped (F58); gameplay stories (G1) are made to order, not kept in reserve  # 6 Dec: one-more slotted into 7 Dec 02:00; dads-boat (gameplay meme) is the new reserve
_OLD_RESERVE_5DEC = ["gta6-meme-one-more"]   # 5 Dec: wrong-actress + meme-date-lucia slotted into 6 Dec; one-more (gameplay meme) checked on a dry render


def build():
    from shorts.official import catalogue_text
    from shorts.official_clips import shots_text
    tail = ("\nSHOT LIST (CLIP:<id> | length | what it shows):\n@@SHOT_LIST@@"
            + "\n\nSCREENSHOT CATALOGUE (OFFICIAL:<id> | game | what it shows; mainly for GTA 5):\n"
            + catalogue_text(("GTA V",)))
    q = []
    for day, at, tid in PLAN + [(None, None, t) for t in RESERVE]:
        title, angle = V[tid]
        if tid in FORMATS:
            angle += " FORMAT FOR THIS VIDEO (its own look and feel): " + FORMATS[tid]
        notes = {"object": "official GTA 6 footage", "question": title, "angle": angle,
                 "format_rules": RULES_STORY + tail, "critic_rules": CRITIC_STORY, "official_images": "required",
                 "open_hook": True, "words": [110, 170], "cover_rule": COVER, "style": "story", "badge": "GTA 6", **({"script": SCRIPTS[tid]} if tid in SCRIPTS else {}),
                 "publish_at": at, "batch": "gta6-launch-footage",
                 # 17 Nov 2026: GTA videos went out as Education (27) with generic tags; Gaming (20) + GTA search terms
                 "seo": {"category_id": "20", "hashtags": ["#GTA6", "#GTAVI", "#GrandTheftAuto6"],
                         "tags": ["GTA 6", "GTA VI", "Grand Theft Auto 6", "Grand Theft Auto VI", "GTA 6 news",
                                  "GTA 6 trailer", "Rockstar Games", "Vice City", "Jason and Lucia", "Leonida"]}}
        if (SCRIPTS.get(tid) or {}).get("open") == "motion":   # E7 (27 Nov 2026): 25-35 s, no still title card
            notes.update(words=[65, 155], open="motion")   # 4 Dec (R11): 120-150 words
        # 20 Nov 2026: a remake of a topic on a later day needs its own nonce (the daily run skips used nonces)
        nonce = f"gta-footage-{tid}" if (day or "") <= "2026-11-20" else f"gta-footage-{tid}-{day}"
        q.append({"action": "produce", "topic": tid, "fresh": True, "nonce": nonce, "day": day,
                  "topic_def": {"id": tid, "title": title, "pillar": "gta6", "notes": notes}})
        if day is None:          # RESERVE: no day, no slot; the daily run gives it an empty slot
            q[-1].pop("day")
            q[-1]["reserve"] = True
            q[-1]["nonce"] = f"gta-reserve-{tid}"
    return q


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else str(__import__("pathlib").Path(__file__).resolve().parents[1] / "config" / "daily_queue.json")
    q = build()
    json.dump({"note": "GTA 6 launch week, footage edition (owner, 16 Nov 2026): 5 a day, Rockstar footage. "
               "Built by scripts/gta_queue.py.", "queue": q}, open(out, "w"), indent=1, ensure_ascii=False)
    print(len(q), sorted({x['day'] for x in q if x.get('day')}), 'reserves:', sum(1 for x in q if x.get('reserve')))
