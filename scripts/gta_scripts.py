"""Scripts written and fact-checked by Claude in session (owner, 18 Nov 2026: "$20 every 3-4 days is way too much ...
create a video on the first try"). The pipeline uses notes.script as is: no paid script/review/repair stages.

Each beat: (narration, shot, callout, delivery). Shots are CLIP:<id> from assets/official/shots.json or OFFICIAL:<id>
(GTA V images only for GTA V lines). Facts and sources come from the verified briefs in scripts/gta_queue.py.

Run: PYTHONPATH=. python3 scripts/gta_scripts.py   -> checks every script and writes config/gta_scripts.json
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

S = {}

S["gta6-biggest-launches"] = dict(
    title="The GTA 5 record GTA 6 has to beat",
    thumb_text="GTA 6 VS GTA 5",
    hook_card="$1B IN 3 DAYS?",
    beats=[
        ("GTA 6 is finally out, and it's chasing one of the biggest records in entertainment.",
         "CLIP:launch_trailer_00685", None, "excited"),
        ("Back in 2013, GTA 5 made over eight hundred million dollars in its first twenty-four hours.",
         "OFFICIAL:v_24ba6644de", "$815.7M IN 24 HOURS", None),
        ("It also sold more than eleven million copies on that first day.",
         "OFFICIAL:v_fdac18d437", "11.21M COPIES", None),
        ("Three days later, it passed one billion dollars.", "OFFICIAL:v_07edb091bb", "$1B IN 3 DAYS", "surprised"),
        ("Guinness World Records called it the fastest entertainment product ever to make a billion dollars.",
         "CLIP:trailer_1_00398", None, None),
        ("That means it beat every movie, album and game that came before it.", "CLIP:trailer_1_00341", None, None),
        ("So can GTA 6 beat that?", "CLIP:trailer_2_00346", None, "curious"),
        ("Take-Two hasn't shared a single sales number yet.", "CLIP:extended_look_12920", None, None),
        ("But earlier this month, the company said pre-orders were \"tracking far above our initial expectations.\"",
         "CLIP:extended_look_07446", "QUOTE: TAKE-TWO", None),
        ("Here's the funny part: GTA 6's biggest rival isn't another game.", "CLIP:extended_look_09166", None, None),
        ("It's GTA 5, the game it replaces.", "OFFICIAL:v_c670974867", None, "laughs softly"),
        ("Does GTA 6 hit a billion dollars in three days? Yes or no?", "CLIP:trailer_1_00300", None, None),
    ],
    facts=[
        {"claim": "GTA V made $815.7 million in its first 24 hours, sold 11.21 million copies in 24 hours and reached "
                  "$1 billion in three days, the fastest entertainment property to do so (Guinness World Records).",
         "sources": ["https://www.guinnessworldrecords.com/news/2013/10/confirmed-grand-theft--auto-breaks-six-sales-world-records-51900"],
         "main": True},
        {"claim": "Take-Two, November 2026: GTA 6 pre-orders are 'tracking far above our initial expectations'; no "
                  "pre-order numbers published.",
         "sources": ["https://shacknews.com/article/151308/grand-theft-auto-6-pre-orders-q2-fy27"], "main": True},
    ],
    description="GTA 5 made $815.7 million in a day and $1 billion in three. Can GTA 6 beat its own big brother?\n"
                "Sources: Guinness World Records (2013), Shacknews (Take-Two earnings, Nov 2026).",
    hashtags=["#GTA6", "#GTA5", "#GrandTheftAuto"],
)

S["gta6-india-price"] = dict(
    title="GTA 6 costs double GTA 5 in India, but there's a twist",
    thumb_text="DOUBLE THE PRICE?",
    hook_card="2X THE PRICE?",
    cover_lines=["DOUBLE PRICE", "IN INDIA?"],
    beats=[
        ("In India, GTA 6 costs double what GTA 5 did, but there's a twist.", "CLIP:extended_look_10132", None, "surprised"),
        ("When GTA 5 launched here in 2013, it cost 2,999 rupees.", "OFFICIAL:v_c670974867", "₹2,999 IN 2013", None),
        ("GTA 6's standard edition is 5,999 rupees.", "CLIP:trailer_2_00232", "₹5,999", None),
        ("And the Ultimate Edition goes up to 7,499 rupees.", "CLIP:extended_look_15485", "₹7,499 ULTIMATE", None),
        ("That sounds brutal, until you look at America.", "CLIP:trailer_2_00346", None, None),
        ("Over there, GTA 5 cost sixty dollars, and GTA 6 costs eighty.", "CLIP:trailer_2_00416",
         "$59.99 → $79.99", None),
        ("That's only about a third more, not double.", "CLIP:extended_look_09166", "+33%", None),
        ("So the bigger jump really is in India.", "CLIP:extended_look_10833", None, None),
        ("The real twist is the exchange rate.", "CLIP:extended_look_12327", None, "curious"),
        ("At about 94 rupees to the dollar, eighty dollars is around 7,500 rupees.", "CLIP:extended_look_10196",
         "$80 ≈ ₹7,500", None),
        ("So for the standard edition, Indian players actually pay about 1,500 rupees less than Americans.",
         "CLIP:extended_look_15698", None, None),
        ("Would you pay 5,999 rupees on day one, or wait for a sale?", "CLIP:trailer_2_00795", None, None),
    ],
    facts=[
        {"claim": "GTA V launched in India at Rs 2,999 in 2013 (distributor E-xpress Interactive).",
         "sources": ["https://www.mcvuk.com/update-grand-theft-auto-5-price-to-remain-rs-2999/"], "main": True},
        {"claim": "GTA 6 in India: Rs 5,999 standard, Rs 7,499 Ultimate; US price $79.99.",
         "sources": ["https://www.mysmartprice.com/gear/gaming/gaming-news/gta-6-pre-orders-go-live-in-india-standard-edition-costs-rs-5999-ultimate-edition-priced-at-rs-7499/"],
         "main": True},
        {"claim": "GTA V launched at $59.99 in the US; GTA 6 is $79.99.",
         "sources": ["https://hothardware.com/news/gta-6-launch-80-single-player-title-rockstar-reveals"], "main": False},
        {"claim": "Mid-November 2026 the rupee trades at about 94 to the US dollar (93.63 on 17 Nov 2026), so $79.99 is "
                  "about Rs 7,500, roughly Rs 1,500 more than India's Rs 5,999 standard edition.",
         "sources": ["https://hdfcsky.com/news/rupee-rises-31-paise-to-93-63-against-us-dollar-in-early-trade-november-17-2026"],
         "main": True},
    ],
    description="GTA 5 was Rs 2,999 in 2013. GTA 6 is Rs 5,999. In dollars, India still pays less than America.\n"
                "Sources: MCV (2013), MySmartPrice (2026), HDFC Sky (exchange rate, Nov 2026).",
    hashtags=["#GTA6", "#GTA6India", "#GrandTheftAuto"],
)

S["gta6-leak-war"] = dict(
    title="GTA 6: Rockstar's war on the leakers",
    thumb_text="LEAKED IN 2022",
    hook_card="LEAKED IN 2022",
    cover_lines=["LEAKED", "4 YEARS EARLY"],
    cover_frame={"image": "img1", "t": 5.0, "x": 0.66},   # Lucia in a bandana
    beats=[
        ("Four years before GTA 6 came out, a hacker leaked footage of it to the whole internet.",
         "CLIP:extended_look_08816", None, "serious"),
        ("In September 2022, he posted early development clips of the game online.",
         "CLIP:extended_look_03894", "SEPT 2022", None),
        ("He was a teenager, and he was caught.", "CLIP:trailer_2_00452", None, None),
        ("In December 2023, a UK court sent him to a hospital, with no end date.",
         "CLIP:trailer_2_00498", "UK COURT, DEC 2023", None),
        ("But the leaks didn't stop there.", "CLIP:trailer_2_01188", None, "short pause"),
        ("That same month, GTA 6's very first trailer leaked online.",
         "CLIP:trailer_1_00300", "TRAILER 1 LEAKED", None),
        ("So Rockstar released the trailer early, before its planned premiere.", "CLIP:trailer_2_00346", None, None),
        ("Then this August, new clips started showing up online.", "CLIP:extended_look_02226", "AUG 2026", None),
        ("This time, Take-Two went to court.", "CLIP:extended_look_12920", "TAKE-TWO GOES TO COURT", "serious"),
        ("It got court orders against two big platforms.", "CLIP:extended_look_12327", "COURT ORDERS", None),
        ("Now Microsoft, which owns GitHub, and Discord have to help find who posted the clips.",
         "CLIP:extended_look_07899", "MICROSOFT + DISCORD", None),
        ("From leaked footage to court orders, Rockstar has been fighting leakers for four years.",
         "CLIP:launch_trailer_00685", None, None),
        ("Did you watch the leaks, or did you wait for the real thing?", "CLIP:trailer_2_00920", None, None),
    ],
    facts=[
        {"claim": "Sept 2022: a teenage hacker leaked early GTA 6 development footage; in Dec 2023 a UK court gave him "
                  "an indefinite hospital order. GTA 6 came out on 19 Nov 2026, about four years later.",
         "sources": ["https://www.techradar.com/gaming/gta-6-hacker-who-intended-to-return-to-cyber-crime-as-soon-as-possible-sentenced-to-an-indefinite-hospital-order"],
         "main": True},
        {"claim": "Dec 2023: GTA 6 trailer 1 leaked online, so Rockstar released it early, before its planned premiere.",
         "sources": ["https://www.videogameschronicle.com/news/the-gta-6-trailer-has-allegedly-leaked-online/"],
         "main": True},
        {"claim": "Aug 2026: after new GTA 6 clips leaked, Take-Two won court orders requiring Microsoft (owner of "
                  "GitHub) and Discord to help identify the accounts (AFP).",
         "sources": ["https://www.khaleejtimes.com/entertainment/gaming/gta-6-publisher-subpoenas-bid-to-unmask-leaks"],
         "main": True},
    ],
    description="From the 2022 hack to 2026 court orders: how Rockstar and Take-Two fought GTA 6 leaks.\n"
                "Sources: TechRadar, VGC, AFP via Khaleej Times.",
    hashtags=["#GTA6", "#Rockstar", "#GrandTheftAuto"],
)

S["gta6-almost-tokyo"] = dict(
    title="GTA 6 is in America, but Tokyo nearly won, says an ex-dev",
    thumb_text="ALMOST TOKYO?",
    hook_card="ALMOST TOKYO?",
    cover_lines=["ALMOST IN", "TOKYO?"],
    cover_frame={"image": "img9", "t": 3.5, "x": 0.85},   # Jason close-up
    beats=[
        ("A former Rockstar developer says GTA almost went to Tokyo, so why does it always end up in America?",
         "CLIP:extended_look_12327", None, "curious"),
        ("Obbe Vermeij used to be a technical director at Rockstar North.", "CLIP:trailer_2_00996", None, None),
        ("He says a GTA set in Tokyo \"almost actually happened.\"", "CLIP:extended_look_08740",
         "QUOTE: OBBE VERMEIJ", None),
        ("And Tokyo wasn't the only city on the table.", "CLIP:trailer_1_00300", "TOKYO + 3 MORE", None),
        ("He says Rio, Moscow and Istanbul were considered too.", "CLIP:extended_look_11275",
         "RIO, MOSCOW, ISTANBUL", None),
        ("So why does every numbered GTA still end up in America?", "CLIP:trailer_2_00346", None, None),
        ("Rockstar co-founder Dan Houser has a simple answer.", "CLIP:extended_look_07446", None, None),
        ("He says other countries may have great cities, \"but they're not American cities.\"",
         "CLIP:trailer_2_00188", None, None),
        ("For him, GTA needs guns and larger-than-life characters, and America has both.", "CLIP:extended_look_03021", None,
         None),
        ("There's a practical problem too.", "CLIP:trailer_2_00232", None, None),
        ("Vermeij says a new country is \"just not realistic\" when a GTA only comes out about every twelve years.",
         "CLIP:launch_trailer_00026", "QUOTE: OBBE VERMEIJ", None),
        ("Thirteen years after GTA 5, GTA 6 went back to a city fans already know and love: Vice City.",
         "CLIP:extended_look_05708", "VICE CITY", None),
        ("If GTA ever does leave America, which city should it be?", "CLIP:extended_look_15485", None, None),
    ],
    facts=[
        {"claim": "Former Rockstar North technical director Obbe Vermeij said GTA: Tokyo 'almost actually happened', "
                  "and Rio, Moscow and Istanbul were also considered; a new country is 'just not realistic' 'when "
                  "there's a GTA every 12 years'.",
         "sources": ["https://hitmarker.net/news/rockstar-reportedly-considered-grand-theft-auto-games-set-in-tokyo-rio-moscow-and-istanbul-former-developer-claims-1606106"],
         "main": True},
        {"claim": "Dan Houser: other countries 'may have great cities, but they're not American cities'; GTA needs "
                  "guns and larger-than-life characters (Lex Fridman interview).",
         "sources": ["https://www.pcgamer.com/games/action/rockstar-co-founder-dan-houser-says-theres-a-reason-the-grand-theft-auto-games-are-always-set-in-us-cities-guns"],
         "main": True},
    ],
    description="GTA Tokyo almost happened. Why GTA always comes back to America, in Rockstar's own words.\n"
                "Sources: GamesHub via Hitmarker (Obbe Vermeij), PC Gamer (Dan Houser).",
    hashtags=["#GTA6", "#GTA", "#Rockstar"],
)

S["gta6-real-florida"] = dict(
    title="GTA 6's map: the real places it looks like",
    thumb_text="REAL PLACES?",
    hook_card="REAL PLACES?",
    cover_lines=["REAL PLACES", "YOU CAN VISIT"],
    beats=[
        ("GTA 6's map looks a lot like real places, and you can actually visit them.", "CLIP:extended_look_11275",
         None, "excited"),
        ("The game is set in Leonida, which is widely seen as Rockstar's Florida.", "CLIP:trailer_1_00217", "LEONIDA",
         None),
        ("And its big city, Vice City, is clearly inspired by Miami.", "CLIP:extended_look_07446", "VICE CITY", None),
        ("Rockstar says the Leonida Keys have \"some of the most beautiful and dangerous waters in all of "
         "America.\"", "CLIP:launch_trailer_00026", "QUOTE: ROCKSTAR", None),
        ("Outlets compare them to the real Florida Keys, the chain of islands south of Miami.",
         "CLIP:extended_look_10422", "FLORIDA KEYS", None),
        ("Then comes Grassrivers, and Rockstar promises \"deadlier predators and weirder discoveries.\"",
         "CLIP:trailer_1_00183", "QUOTE: ROCKSTAR", None),
        ("Grassrivers looks a lot like the Everglades, the huge wetland where real airboats skim across the grass.",
         "CLIP:extended_look_10298", "EVERGLADES", None),
        ("And Mount Kalaga, Rockstar says, offers \"prime hunting, fishing, and off-road trails.\"",
         "CLIP:extended_look_04645", "QUOTE: ROCKSTAR", None),
        ("Florida doesn't really have mountains, so that one is more Rockstar than reality.",
         "CLIP:extended_look_11148", None, "laughs softly"),
        ("Rockstar hasn't named the real places itself, but the resemblance is hard to miss.",
         "CLIP:trailer_2_00081", None, None),
        ("Which one would you visit first: the Keys, the Everglades, or Miami?", "CLIP:extended_look_10489",
         "KEYS, EVERGLADES OR MIAMI?", None),
    ],
    facts=[
        {"claim": "Rockstar's descriptions: the Leonida Keys have 'some of the most beautiful and dangerous waters in "
                  "all of America'; Grassrivers has 'deadlier predators and weirder discoveries'; Mount Kalaga "
                  "'offers prime hunting, fishing, and off-road trails'. Outlets compare the Leonida Keys to the "
                  "Florida Keys and Grassrivers to the Everglades; Rockstar hasn't named real places.",
         "sources": ["https://www.pcgamer.com/games/grand-theft-auto/gta6-map"], "main": True},
        {"claim": "Florida has no mountains: its highest point, Britton Hill, is 345 feet (105 m).",
         "sources": ["https://en.wikipedia.org/wiki/Britton_Hill"], "main": False},
    ],
    description="Leonida is Rockstar's Florida. Here are the real places its regions are compared to.\n"
                "Sources: Rockstar Games via PC Gamer.",
    hashtags=["#GTA6", "#Florida", "#GrandTheftAuto"],
)


# 19 Nov 2026: remakes in the new style of two 16 Nov videos that had under 100 views at 48 h (owner chose remake)
S["gta6-florida-man"] = dict(
    title="GTA 6's wildest scenes match real Florida videos",
    thumb_text="IT REALLY HAPPENED",
    hook_card="THIS WAS REAL?",
    cover_lines=["THIS WAS", "REAL?"],
    beats=[
        ("Some of the wildest scenes in GTA 6's first trailer look just like real viral videos.",
         "CLIP:extended_look_10196", None, "surprised"),
        ("When the trailer dropped in December 2023, fans started matching its moments to real viral videos from "
         "Florida.", "CLIP:trailer_1_00325", "DEC 2023", None),
        ("Remember the woman dancing on top of a car?", "CLIP:trailer_1_00248", None, "curious"),
        ("Know Your Meme traced it to a real clip from Miami's MacArthur Causeway, during spring break 2017.",
         "CLIP:trailer_2_00346", "MIAMI, 2017", None),
        ("Then there's the man hauling a huge alligator out of a backyard pool.", "CLIP:trailer_1_00424", None, None),
        ("A real trapper did exactly that, and a Florida news station filmed it in 2019.",
         "CLIP:trailer_1_00424", "FLORIDA NEWS, 2019", None),
        ("And the alligator wandering into a store? A real one walked into a Florida Walmart back in 2013.",
         "CLIP:trailer_1_00475", "WALMART, 2013", "laughs softly"),
        ("Even dirt bike crews racing around South Florida made the local news.",
         "CLIP:extended_look_11148", None, None),
        ("Rockstar has never said which clips inspired these scenes.", "CLIP:extended_look_12920", None, None),
        ("But next time GTA 6 feels way over the top, remember that real Florida got there first.",
         "CLIP:trailer_1_00183", None, None),
        ("What's the craziest Florida story you've ever heard?", "CLIP:extended_look_10298", None, None),
    ],
    facts=[
        {"claim": "Know Your Meme (6 Dec 2023) matched GTA VI trailer moments to real Florida videos: a woman twerking "
                  "on a car on Miami's MacArthur Causeway during spring break (March 2017); a trapper dragging a large "
                  "alligator out of a pool (WPBF 25 News, April 2019); an alligator at a Florida Walmart (Sky News, "
                  "October 2013); ATVs and dirt bikes racing in South Florida (NBC 6, February 2023).",
         "sources": ["https://knowyourmeme.com/editorials/every-reference-to-real-life-videos-in-the-grand-theft-auto-vi-trailer"],
         "main": True},
        {"claim": "Rockstar has not confirmed which real clips inspired the trailer.",
         "sources": ["https://knowyourmeme.com/editorials/every-reference-to-real-life-videos-in-the-grand-theft-auto-vi-trailer"],
         "main": False},
    ],
    description="Fans matched GTA 6's craziest trailer moments to real Florida videos. Rockstar hasn't said which "
                "inspired it.\nSource: Know Your Meme (Dec 2023).",
    hashtags=["#GTA6", "#FloridaMan", "#GrandTheftAuto"],
)

S["gta6-not-on-pc"] = dict(
    title="GTA 6 still isn't on PC. Here's why",
    thumb_text="NO PC VERSION",
    hook_card="WHERE'S PC?",
    beats=[
        ("GTA 6 is finally out, but PC players still can't play it.", "CLIP:trailer_2_00232", None, "serious"),
        ("It launched on November 19th on PlayStation 5 and Xbox Series X and S only.",
         "CLIP:launch_trailer_00685", "PS5 + XBOX ONLY", None),
        ("And Rockstar still hasn't announced a PC date.", "CLIP:extended_look_12920", None, None),
        ("So why make PC players wait?", "CLIP:trailer_2_00346", None, "curious"),
        ("Take-Two's boss, Strauss Zelnick, says Rockstar always starts on console.", "CLIP:extended_look_07446",
         "QUOTE: ZELNICK, TAKE-TWO", None),
        ("In his words, the core audience has to \"be served first and best.\"", "CLIP:trailer_1_00325",
         "QUOTE: ZELNICK, TAKE-TWO", None),
        ("And if history is any guide, PC players know this wait well.", "CLIP:extended_look_09166", None, None),
        ("GTA 5 came out on consoles in September 2013, and only reached PC in April 2015.",
         "OFFICIAL:v_24ba6644de", "19 MONTHS LATER", None),
        ("Red Dead Redemption 2 waited just over a year for its PC version.", "CLIP:extended_look_04645",
         "1 YEAR+", None),
        ("So if history repeats, PC players could be waiting a year or more.", "CLIP:trailer_2_01188", None, None),
        ("Rockstar hasn't said that, but the pattern is hard to ignore.", "CLIP:extended_look_15698", None, None),
        ("PC players, would you wait, or buy a console just for GTA 6?", "CLIP:trailer_2_00795", None, None),
    ],
    facts=[
        {"claim": "GTA 6 launched on 19 Nov 2026 on PS5 and Xbox Series X|S only; no PC date announced.",
         "sources": ["https://frvr.com/blog/news/gta-6-boss-defends-late-pc-release-console-must-be-served-first-and-best/"],
         "main": True},
        {"claim": "Strauss Zelnick: Rockstar always starts on console; the core must 'be served first and best' "
                  "(Bloomberg, via FRVR, May 2026).",
         "sources": ["https://frvr.com/blog/news/gta-6-boss-defends-late-pc-release-console-must-be-served-first-and-best/",
                     "https://pcgamer.com/gaming-industry/pc-players-arent-grand-theft-auto-6s-core-audience-take-two-ceo-says-and-thats-why-we-have-to-wait-for-it"],
         "main": True},
        {"claim": "GTA V: consoles Sept 2013, PC April 2015. Red Dead Redemption 2: consoles Oct 2018, PC Nov 2019.",
         "sources": ["https://frvr.com/blog/news/gta-6-boss-defends-late-pc-release-console-must-be-served-first-and-best/"],
         "main": False},
    ],
    description="GTA 6 is out on PS5 and Xbox, but not PC. Take-Two's boss explains why, and history hints at the wait.\n"
                "Sources: FRVR (Bloomberg interview), PC Gamer.",
    hashtags=["#GTA6", "#PCGaming", "#GrandTheftAuto"],
)


# 20 Nov 2026: three new post-launch topics (records, characters, records/hype), researched and verified 19 Nov
S["gta6-review-scores"] = dict(
    title="GTA 6 tied the highest Metacritic score ever",
    thumb_text="99 / 100?",
    hook_card="ALMOST PERFECT?",
    cover_lines=["99 OUT OF 100", "ON METACRITIC?"],
    beats=[
        ("GTA 6's reviews are in, and the number is almost perfect.", "CLIP:extended_look_10196", None, "excited"),
        ("When the reviews landed, it scored 99 out of 100 on Metacritic.", "CLIP:trailer_1_00300", "99 / 100 METACRITIC", None),
        ("That ties The Legend of Zelda: Ocarina of Time for the highest score Metacritic has ever recorded.",
         "CLIP:trailer_1_00398", "TIED: OCARINA OF TIME", "surprised"),
        ("And out of well over a hundred reviews, not a single one was mixed or negative.", "CLIP:trailer_1_00325",
         "0 MIXED, 0 NEGATIVE", None),
        ("IGN, GameSpot, Eurogamer and The Guardian all gave it a perfect score.", "CLIP:extended_look_07446",
         "100/100 FROM IGN + GAMESPOT", None),
        ("IGN even called it \"the single most impressive video game I have ever played.\"", "CLIP:trailer_1_00356",
         "QUOTE: IGN REVIEW", None),
        ("So is it perfect? Not quite.", "CLIP:trailer_2_01188", None, "curious"),
        ("Many reviewers knocked it for running at thirty frames per second, with no performance mode.",
         "CLIP:extended_look_09432", "30 FPS, NO PERFORMANCE MODE", None),
        ("Some also say the story's pacing sags in places.", "CLIP:extended_look_07501", None, None),
        ("Reviewers also praise how packed and detailed the game's world feels.", "CLIP:trailer_1_00217", None, None),
        ("One roundup calls it the most reactive city Rockstar has built.", "CLIP:extended_look_10262",
         None, None),
        ("Thirteen years after GTA 5, the critics say the wait was worth it.", "CLIP:launch_trailer_00670", None,
         None),
        ("So is 99 too high, or does GTA 6 really deserve it?", "CLIP:trailer_2_00961", None, None),
    ],
    facts=[
        {"claim": "GTA 6: Metacritic 99 (PS5, 147 critic reviews; Xbox Series X|S 99 from 14) and OpenCritic Top Critic "
                  "Average 99 with 100% recommending; IGN, GameSpot, Eurogamer and The Guardian scored it 100; IGN: "
                  "'the single most impressive video game I have ever played'.",
         "sources": ["https://endgametools.com/en/gta-6/news/gta-6-reviews"], "main": True},
        {"claim": "The 99 is tied with Ocarina of Time for the highest score Metacritic has recorded; zero mixed or "
                  "negative reviews; criticisms: 30fps cap with no performance mode, pacing sags in places; praise for "
                  "Leonida's density, 'the most reactive city Rockstar has built'.",
         "sources": ["https://outputlag.com/featured-slider/gta-6-review-roundup/"], "main": True},
    ],
    description="GTA 6 scores 99 on Metacritic, tied with Ocarina of Time for the site's best ever. What critics loved "
                "and what they didn't.\nSources: Endgame Tools, Output Lag (review roundups, 18 Nov 2026).",
    hashtags=["#GTA6", "#GTA6Review", "#GrandTheftAuto"],
)

S["gta6-cast-one-liners"] = dict(
    title="GTA 6's characters in Rockstar's own words",
    thumb_text="WHO ARE THEY?",
    hook_card="ONE LINE EACH",
    beats=[
        ("Rockstar sums up its GTA 6 characters in one sentence each, and one of them is way too relatable.",
         "CLIP:extended_look_03021", None, "curious"),
        ("First, Jason Duval, one of the two leads.", "CLIP:trailer_2_00232", None, None),
        ("Rockstar's line: \"Jason wants an easy life, but things just keep getting harder.\"",
         "CLIP:trailer_2_00081", "QUOTE: ROCKSTAR GAMES", None),
        ("Then Lucia Caminos, the other lead.", "CLIP:trailer_1_00065", None, None),
        ("Rockstar's bio says: \"Lucia's father taught her to fight as soon as she could walk.\"", "CLIP:trailer_2_00498",
         "QUOTE: ROCKSTAR GAMES", None),
        ("Brian Heder is Jason's landlord, and he runs a boat yard in the Keys.", "CLIP:launch_trailer_00026",
         None, None),
        ("Rockstar says: \"Brian's a classic drug runner from the golden age of smuggling in the Keys.\"",
         "CLIP:trailer_2_00851", "QUOTE: ROCKSTAR GAMES", None),
        ("In Vice City, Boobie Ike owns property, a club and a recording studio.", "CLIP:trailer_1_00341", None,
         None),
        ("The warning: \"Boobie's all smiles until it's time to talk business.\"", "CLIP:trailer_1_00325",
         "QUOTE: ROCKSTAR GAMES", None),
        ("Raul Bautista is a bank robber who is always hunting for talent.", "CLIP:extended_look_08740",
         None, None),
        ("And the way-too-relatable one goes to Jason's friend, Cal Hampton.", "CLIP:extended_look_15698", None, None),
        ("Rockstar says: \"Cal is at the low tide of America and happy there.\"", "CLIP:trailer_2_00831",
         "QUOTE: ROCKSTAR GAMES", None),
        ("In other words, he's at the bottom, and he's completely fine with it. Honestly? Same.",
         "CLIP:trailer_2_00895", "SAME, CAL", "laughs softly"),
        ("Which GTA 6 character are you most excited to meet?", "CLIP:trailer_2_00795", None, None),
    ],
    facts=[
        {"claim": "Rockstar's character descriptions: 'Jason wants an easy life, but things just keep getting harder.' "
                  "'Lucia's father taught her to fight as soon as she could walk.' 'Brian's a classic drug runner from "
                  "the golden age of smuggling in the Keys.' (Jason's landlord, boat yard) 'Boobie's all smiles until "
                  "it's time to talk business.' (real estate, a club, a recording studio) Raul: 'a seasoned bank "
                  "robber always on the hunt for talent'. 'Cal is at the low tide of America and happy there.'",
         "sources": ["https://www.gtaboom.com/every-gta-6-character-confirmed-so-far-156f"], "main": True},
        {"claim": "Cal's official bio: 'at the low tide of America'; Lucia's bio suggests lifelong fighting.",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-6-characters"], "main": False},
    ],
    description="Rockstar describes each GTA 6 character in one line. Jason, Lucia, Brian, Boobie, Raul and Cal, in "
                "Rockstar's own words.\nSources: Rockstar Games character descriptions via GTA BOOM and GamesRadar+.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GrandTheftAuto"],
)

S["gta6-trailer2-record"] = dict(
    title="GTA 6 Trailer 2: 475 million views in a day?",
    thumb_text="475M IN 1 DAY?",
    hook_card="475 MILLION?",
    cover_lines=["475 MILLION", "IN ONE DAY?"],
    beats=[
        ("In May 2025, GTA 6 fans got some really bad news.", "CLIP:trailer_2_01437", None, "serious"),
        ("The game was delayed, from 2025 into 2026.", "CLIP:extended_look_15698", "DELAYED TO 2026", None),
        ("Then, just days later, on a random Tuesday, Rockstar dropped trailer two with no warning at all.",
         "CLIP:trailer_2_00232", None, "surprised"),
        ("And people watched it like nothing before.", "CLIP:trailer_2_01400", None, None),
        ("Rockstar says it got 475 million views in its first twenty-four hours, across every platform.",
         "CLIP:trailer_2_00920", "475M VIEWS IN 24 HOURS", None),
        ("For comparison, the first trailer got about 93 million views in its first day, on YouTube alone.",
         "CLIP:trailer_1_00300", "TRAILER 1: 93M", None),
        ("And that was already huge for a GTA trailer.", "CLIP:trailer_1_00398", None, None),
        ("So who held the big record before trailer two?", "CLIP:trailer_2_00346", None, "curious"),
        ("A movie. The Deadpool and Wolverine trailer had 365 million views, with help from a Super Bowl airing.",
         "CLIP:extended_look_15524", "DEADPOOL & WOLVERINE: 365M", None),
        ("GTA 6 beat it by more than a hundred million.", "CLIP:trailer_1_00341", "+110M", None),
        ("Rockstar says that makes it the biggest video launch ever, though that's its own count.",
         "CLIP:extended_look_12920", None, None),
        ("A delay, a surprise trailer, and nearly half a billion views in one day.", "CLIP:launch_trailer_00685",
         None, None),
        ("Where were you when trailer two dropped?", "CLIP:trailer_2_00795", None, None),
    ],
    facts=[
        {"claim": "Days after the delay to 2026, trailer 2 dropped completely unannounced on a Tuesday (May 2025); "
                  "Rockstar claims 475 million views across platforms in 24 hours, the biggest video launch ever, "
                  "over five times trailer 1's 93 million in its first day.",
         "sources": ["https://opencritic.com/news/16087/rockstar-claims-gta-6s-second-trailer-was-the-biggest-video-launch-of-all-time-with-nearly-half-a-billion-views-in-one-day"],
         "main": True},
        {"claim": "Rockstar told The Hollywood Reporter: 475M views across all platforms in 24 h; previous record the "
                  "Deadpool & Wolverine trailer with 365M (helped by a Super Bowl airing); trailer 1 got about 93M on "
                  "YouTube in its first day.",
         "sources": ["https://www.techradar.com/gaming/the-latest-grand-theft-auto-6-trailer-has-set-a-major-record-by-racking-up-475-million-views-in-just-24-hours",
                     "https://www.tweaktown.com/news/105135/grand-theft-auto-6-trailer-2-hits-475-million-views-blowing-away-deadpool-wolverines-record/index.html"],
         "main": True},
    ],
    description="A delay, then a surprise trailer: Rockstar says GTA 6's trailer 2 hit 475 million views in 24 hours, "
                "beating Deadpool & Wolverine.\nSources: TechRadar, TweakTown, TheGamer (Rockstar via The Hollywood "
                "Reporter).",
    hashtags=["#GTA6", "#GTA6Trailer", "#GrandTheftAuto"],
)


# ---- 21 Nov 2026 (written and fact-checked in session, 20 Nov) ----

S["gta6-stream-record"] = dict(
    title="GTA 6 launch: 7.9 million people watching at once",
    thumb_text="7.9M WATCHING",
    hook_card="7.9 MILLION?",
    cover_lines=["7.9 MILLION WATCHED", "OTHERS PLAY IT", "AT THE SAME TIME"],
    cover_frame={"shot": "trailer_2_01400", "f": 0.5, "x": 0.68},   # jet ski, Jason + Lucia (cover as published)
    beats=[
        ("When GTA 6 unlocked this week, almost eight million people watched other people play it, all at once.",
         "CLIP:trailer_2_00232", None, "excited"),
        ("Streams Charts, which tracks livestreams, counted an early peak of over 7.9 million viewers.",
         "CLIP:extended_look_15524", "7.91M AT ONCE", None),
        ("That's the biggest game launch it has ever recorded.", "CLIP:extended_look_12735", None, None),
        ("The old launch record was Valorant's closed beta in 2020, with about 1.7 million.",
         "CLIP:extended_look_09432", "VALORANT, 2020: 1.74M", None),
        ("GTA 6 pulled in more than four times that.", "CLIP:launch_trailer_00685", "4.6X", "surprised"),
        ("On Twitch alone, it peaked at 3.31 million.", "CLIP:extended_look_12606", "TWITCH: 3.31M", None),
        ("That beat the Twitch record for any game, set by League of Legends in 2022.", "CLIP:extended_look_12327",
         "LOL WORLDS 2022: 3.11M", None),
        ("In one day, Twitch viewers watched thirty-six million hours of it.", "CLIP:extended_look_11437",
         "36M HOURS IN ONE DAY", None),
        ("Even the internet felt it: an internet exchange called DE-CIX set a traffic record.", "CLIP:extended_look_07501",
         "33 TERABITS A SECOND", None),
        ("So has anything drawn a bigger crowd on Twitch? Just one thing.", "CLIP:trailer_2_00346", None, "curious"),
        ("A 2025 boxing night called La Velada, with 9.68 million.", "CLIP:trailer_1_00341", "LA VELADA: 9.68M",
         None),
        ("So by Streams Charts' count, only a boxing night has ever beaten it on Twitch.",
         "CLIP:extended_look_07446", None, None),
        ("Were you playing it, or watching someone play it?", "CLIP:trailer_2_00920", None, None),
    ],
    facts=[
        {"claim": "Streams Charts (preliminary): GTA 6 peaked at more than 7.91 million concurrent viewers across "
                  "livestreaming platforms, the biggest game launch ever (all platforms); 3.31 million on Twitch, "
                  "overtaking League of Legends (3,111,143, T1-DRX Worlds 2022 final), the previous gaming record; "
                  "36,060,208 Twitch hours watched in one day, the most by a game; about 4.6 times Valorant's closed "
                  "beta; La Velada (2025 boxing event) still holds Twitch's overall record with 9.68 million.",
         "sources": ["https://streamscharts.com/news/gta-6-streaming-records"], "main": True},
        {"claim": "The previous launch leader was Valorant's closed beta in 2020 with a 1,737,267 peak (Streams Charts "
                  "data); GTA 6's combined peak was more than 7.88 million within three hours of release.",
         "sources": ["https://maketecheasier.com/gta-6-concurrent-viewer-record-streams-charts/"], "main": True},
        {"claim": "DE-CIX, an internet exchange operator, reached a new record-breaking high of 33.03 terabits per "
                  "second during the GTA 6 launch (Variety); Streams Charts: 7.91 million concurrent viewers at peak.",
         "sources": ["https://uk.news.yahoo.com/gta-6-launch-breaks-internet-150958798.html"], "main": True},
    ],
    description="Almost 8 million people watched GTA 6 streams at the same time. The records it broke, and the one "
                "it didn't.\nSources: Streams Charts (preliminary data), Make Tech Easier, Variety.",
    hashtags=["#GTA6", "#Twitch", "#GrandTheftAuto"],
)

S["gta6-dexter-apartment"] = dict(
    title="GTA 6 fans found Dexter's apartment in Vice City",
    thumb_text="DEXTER'S APARTMENT?",
    hook_card="DEXTER'S PLACE?",
    cover_lines=["FANS SAY THEY FOUND", "DEXTER'S APARTMENT", "IN VICE CITY"],
    cover_frame={"shot": "extended_look_08201", "f": 0.5, "x": 0.3},   # masked man (cover as published)
    beats=[
        ("GTA 6 fans have found a TV serial killer's apartment, hiding in Vice City.", "CLIP:extended_look_08816",
         None, "whispers"),
        ("In the show Dexter, he lives in Miami.", "CLIP:trailer_1_00300", None, None),
        ("And Vice City is Rockstar's Miami.", "CLIP:extended_look_04786", None, None),
        ("Players found his building. It's called Trinity Apartments, a nod to the show's Trinity Killer.",
         "CLIP:extended_look_04180", "TRINITY APARTMENTS", None),
        ("TheWrap says it's nearly a complete recreation of Dexter's apartment.", "CLIP:extended_look_04115", None,
         None),
        ("You can walk right up to the door, but you can't go inside.", "CLIP:extended_look_12841", None, None),   # 23 Nov: 00000 opens on the rating card (published video unchanged)
        ("The creepy part is on the roof, where players found a knife, tape, rope and a syringe.",
         "CLIP:trailer_2_00114", None, "serious"),
        ("Let's not ask what that's for.", "CLIP:launch_trailer_00423", None, "laughs softly"),
        ("Down at the docks, there's a boat you can steal.", "CLIP:launch_trailer_00026", None, None),
        ("Fans say it looks just like Slice of Life, Dexter's boat.", "CLIP:extended_look_15728", "SLICE OF LIFE?",
         None),
        ("Has Rockstar confirmed it? No. It hasn't said this is Dexter's home.", "CLIP:extended_look_12920", None,
         None),
        ("But fans had spotted this building back in August.", "CLIP:extended_look_09766",
         None, None),
        ("Which TV show should GTA hide next?", "CLIP:trailer_2_00920", None, None),
    ],
    facts=[
        {"claim": "Players found Dexter Morgan's apartment in Vice City; the complex is called Trinity Apartments (a "
                  "nod to the Trinity Killer); players can walk up to the door but cannot enter; on the roof is a "
                  "kill kit with a knife, tape, rope and a syringe; nearby players can steal a boat that resembles "
                  "Dexter's 'Slice of Life'; Rockstar hasn't explicitly identified the location as Dexter's home; "
                  "fans first flagged the building in August.",
         "sources": ["https://www.dexerto.com/gta/gta-6-players-find-dexters-apartment-serial-killer-kit-and-can-even-steal-his-boat-3429888/"],
         "main": True},
        {"claim": "TheWrap: 'nearly a complete recreation of Dexter Morgan's Miami apartment from the hit series "
                  "Dexter'; players can steal the 'Slice of Life' boat, find tools on the roof, and cannot enter.",
         "sources": ["https://www.thewrap.com/culture-lifestyle/culture/gta-6-dexter-morgan-apartment-easter-egg/"],
         "main": True},
    ],
    description="GTA 6 players found what looks like Dexter Morgan's Miami apartment in Vice City, a rooftop kit and "
                "his boat. Rockstar hasn't confirmed it.\nSources: Dexerto, TheWrap (19 Nov 2026).",
    hashtags=["#GTA6", "#Dexter", "#GTA6EasterEgg"],
)

S["gta6-story-length"] = dict(
    title="GTA 6 is about 50 hours long, one review says",
    thumb_text="50 HOURS?",
    hook_card="HOW LONG?",
    cover_lines=["HOW MANY HOURS", "TO FINISH THE STORY?", "A REVIEWER TIMED IT"],
    cover_frame={"shot": "trailer_1_00084", "f": 0.6, "x": 0.5},   # Lucia, prison jumpsuit (R3: face)
    beats=[
        ("How long does it actually take to finish GTA 6's story?", "CLIP:extended_look_07899", None, "curious"),
        ("ScreenRant's reviewer reached the end in fifty hours and forty-two minutes.", "CLIP:extended_look_11437",
         "50 HOURS 42 MINUTES", None),
        ("And that included some side content.", "CLIP:extended_look_10330", None, None),
        ("ScreenRant puts the main story at roughly fifty hours, told across five chapters.",
         "CLIP:trailer_2_00346", "5 CHAPTERS", None),
        ("Now compare that with GTA 5.", "OFFICIAL:v_c670974867", None, None),
        ("Since San Andreas, the main GTA stories have landed at around thirty hours.", "OFFICIAL:v_24ba6644de",
         "ABOUT 30 HOURS", None),
        ("So this one gives you roughly twenty extra hours of story.", "CLIP:extended_look_07501", "+20 HOURS",
         "surprised"),
        ("And the map it all happens on is roughly twice the size of GTA 5's.", "CLIP:extended_look_11275", None,
         None),
        ("Now the price. The standard edition costs $79.99.", "CLIP:trailer_2_00416", "$79.99", None),
        ("Spread over fifty hours, that's about a dollar sixty an hour.", "CLIP:extended_look_09166",
         "ABOUT $1.60 AN HOUR", None),
        ("ScreenRant says one hundred percent could take triple digits.", "CLIP:extended_look_10360",
         "100%: 100+ HOURS?", None),
        ("So you pay twenty dollars more than GTA 5 did, but you get a lot more game.",
         "CLIP:extended_look_05748", None, None),
        ("How many hours have you played so far?", "CLIP:extended_look_03869", None, None),
    ],
    facts=[
        {"claim": "ScreenRant: GTA 6's main story 'takes roughly 50 hours to complete, taking place across five "
                  "chapters'; its reviewer reached story completion at 50 hours and 42 minutes while doing some side "
                  "content; previous GTA games 'have landed around the 30-hour mark for main story content since GTA: "
                  "San Andreas'; the map is roughly twice the size of GTA 5; 100% completion could easily hit a "
                  "triple-digit runtime.",
         "sources": ["https://screenrant.com/gta-6-main-story-length-completion/"], "main": True},
        {"claim": "GTA V launched at $59.99 in the US; GTA 6 is $79.99. $79.99 over 50 hours is about $1.60 an hour "
                  "(arithmetic).",
         "sources": ["https://hothardware.com/news/gta-6-launch-80-single-player-title-rockstar-reveals"], "main": True},
    ],
    description="One review finished GTA 6's story in 50 hours 42 minutes. How that compares with GTA 5, and what it "
                "means for the $80 price.\nSources: ScreenRant (18 Nov 2026), HotHardware.",
    hashtags=["#GTA6", "#GTA6Review", "#GrandTheftAuto"],
)

S["gta6-sales-estimate"] = dict(
    title="GTA 6 sold 19 million copies? Here's the catch",
    thumb_text="19 MILLION?",
    hook_card="19 MILLION?",
    cover_lines=["19 MILLION SOLD", "ON DAY ONE?", "HERE'S THE CATCH"],
    cover_frame={"shot": "trailer_1_00686", "f": 0.5, "x": 0.35},   # masked Lucia, robbery
    beats=[
        ("By the morning GTA 6 came out, it may have already sold nineteen million copies.",
         "CLIP:extended_look_10196", None, "surprised"),
        ("But here's the catch. It's an estimate from an analytics firm, Sensor Tower, not from Rockstar.",
         "CLIP:extended_look_12920", None, None),
        ("Its estimate: about 19.1 million copies and 1.84 billion dollars.", "CLIP:extended_look_09994",
         "19.1M COPIES, $1.84B", None),
        ("Now think back to GTA 5's launch in 2013.", "OFFICIAL:v_c670974867", None, None),
        ("In its first twenty-four hours, it sold 11.21 million copies and made 815.7 million dollars.",
         "OFFICIAL:v_24ba6644de", "GTA 5: 11.21M, $815.7M", None),
        ("Those numbers were confirmed by Guinness World Records.", "OFFICIAL:v_fdac18d437", None, None),
        ("If the estimate is right, GTA 6 beat GTA 5's whole first day by Thursday morning.",
         "CLIP:launch_trailer_00685", None, "excited"),
        ("Sensor Tower says the Extended Look on Netflix helped drive a sixfold jump in pre-orders.",
         "CLIP:extended_look_04451", "6X PRE-ORDERS", None),
        ("And what does Take-Two say? It hasn't confirmed a single sales number.", "CLIP:extended_look_07446", None,
         None),
        ("Earlier this month, its CEO Strauss Zelnick even said, \"we still aren't ready to declare victory.\"",
         "CLIP:trailer_2_01188", "QUOTE: STRAUSS ZELNICK, TAKE-TWO", "serious"),
        ("Even so, nineteen million would beat GTA 5's first day of about eleven million.", "CLIP:extended_look_09166",
         None, None),
        ("Did you buy GTA 6 on day one?", "CLIP:trailer_2_00920", None, None),
    ],
    facts=[
        {"claim": "Sensor Tower estimates GTA VI sold 19.1 million units as of Thursday morning (19 Nov 2026), about "
                  "$1.84 billion in revenue; Take-Two has not given official sales figures; Zelnick on the earnings "
                  "call earlier this month: 'we still aren't ready to declare victory'; Sensor Tower: the Netflix "
                  "'Extended Look' helped drive a sixfold jump in pre-orders.",
         "sources": ["https://finance.yahoo.com/media-advertising/articles/two-set-shatter-sales-records-162847652.html"],
         "main": True},
        {"claim": "GTA VI sold an estimated 19.1 million copies by the morning of its release (Sensor Tower); "
                  "'Take-Two hasn't confirmed any numbers yet'.",
         "sources": ["https://www.mensjournal.com/news/gta-6-sales-19-million-copies-gta-v-record"], "main": True},
        {"claim": "GTA V made $815.7 million and sold 11.21 million copies in its first 24 hours (Guinness World "
                  "Records).",
         "sources": ["https://www.guinnessworldrecords.com/news/2013/10/confirmed-grand-theft--auto-breaks-six-sales-world-records-51900"],
         "main": True},
    ],
    description="An analytics firm estimates GTA 6 sold 19.1 million copies by launch morning. Take-Two hasn't "
                "confirmed a number yet.\nSources: Reuters (via Yahoo Finance), Men's Journal, Guinness World Records.",
    hashtags=["#GTA6", "#GTA5", "#GrandTheftAuto"],
)

S["gta6-first-look-2021"] = dict(
    title="GTA 6 fans think we saw it back in 2021",
    thumb_text="SEEN IN 2021?",
    hook_card="SEEN IN 2021?",
    cover_lines=["FANS SAY WE SAW IT", "BACK IN 2021", "WITHOUT NOTICING"],
    cover_frame={"shot": "extended_look_10196", "f": 0.5, "x": 0.5},   # Lucia close-up (cover as published, 21 Nov fix)
    beats=[
        ("Fans think GTA 6 was hiding in plain sight, years before its first trailer.", "CLIP:extended_look_03021",
         None, "curious"),
        ("In 2021, Rockstar released a remaster of GTA San Andreas.", "CLIP:trailer_2_00996",
         "SAN ANDREAS REMASTER, 2021", None),
        ("It had a picture of a house that only appeared in that version.", "CLIP:trailer_2_00188", None, None),
        ("Some fans wondered if it came from GTA 6's development.", "CLIP:extended_look_12920", None, None),
        ("Then fans mapping GTA 6's world found that same house, in Belville.",
         "CLIP:extended_look_11275", "BELVILLE", None),
        ("VGC says the two images line up down to the smallest details.", "CLIP:extended_look_10262", None,
         "surprised"),
        ("Even the plants and trees outside are in the same places.", "CLIP:extended_look_04786", None, None),
        ("So that 2021 picture may have been our first look at GTA 6.", "CLIP:trailer_2_00232", None, None),
        ("The first official trailer only came in December 2023.", "CLIP:trailer_1_00300", "TRAILER 1: DEC 2023",
         None),
        ("To be clear, it's a fan theory. Rockstar hasn't confirmed it.", "CLIP:trailer_2_00346", None, "serious"),
        ("If fans are right, we first saw GTA 6 back in 2021.",
         "CLIP:extended_look_07446", None, None),
        ("What other GTA 6 clues do you think fans missed?", "CLIP:trailer_2_00920", None, None),
    ],
    facts=[
        {"claim": "A house in Belville in GTA 6 matches a house image from GTA: San Andreas - Definitive Edition "
                  "(2021); the image was exclusive to that edition and was speculated to come from GTA 6 development; "
                  "found by a member of the GTA VI Mapping server; 'The two images of the houses line up to the "
                  "smallest details, like the placement of plants and trees outside of the home'; VGC: it 'may have "
                  "been our first look at GTA 6'. A fan theory; no Rockstar comment reported.",
         "sources": ["https://www.videogameschronicle.com/news/gta-6-players-discover-our-real-first-look-at-the-game-was-likely-hidden-in-a-2021-remaster/"],
         "main": True},
        {"claim": "GTA 6's first trailer was released in December 2023.",
         "sources": ["https://www.videogameschronicle.com/news/the-gta-6-trailer-has-allegedly-leaked-online/"],
         "main": False},
    ],
    description="Fans matched a house in GTA 6's Belville to a picture in 2021's San Andreas remaster. Was it our "
                "first look? A fan theory; Rockstar hasn't confirmed it.\nSource: VGC (18 Nov 2026).",
    hashtags=["#GTA6", "#GTASanAndreas", "#GrandTheftAuto"],
)


# ---- 21 Nov 2026 (daily run): remake of tonight's sales video (Rockstar published official numbers on 20 Nov) ----
S["gta6-official-sales"] = dict(
    title="GTA 6 made $3.79 billion on day one, Rockstar says",
    thumb_text="$3.79 BILLION",
    hook_card="$3.79 BILLION?",
    cover_lines=["$3.79 BILLION", "IN ONE DAY?", "BIGGER THAN ANY MOVIE"],
    cover_frame={"shot": "launch_trailer_00119", "f": 0.5, "x": 0.67},   # Jason on the phone, marina (R3: face)
    beats=[
        ("By the end of day one, GTA 6 had made more money than any movie ever made in its whole run.",
         "CLIP:extended_look_10132", None, "excited"),
        ("On Friday, Rockstar announced it: 3.79 billion dollars in day one sales.", "CLIP:extended_look_07446",
         "$3.79 BILLION", None),
        ("That counts pre-orders and sales worldwide, up to the end of launch day.", "CLIP:trailer_1_00300",
         "TO THE END OF 19 NOV", None),
        ("Rockstar also says it sold 32.5 million copies before the game even came out.",
         "CLIP:extended_look_09994", "32.5M COPIES PRE-RELEASE", None),
        ("Before launch, an analytics firm had estimated nineteen million copies. Rockstar's own number is much bigger.",
         "CLIP:extended_look_12920", None, "surprised"),
        ("Now go back to GTA 5 in 2013.", "OFFICIAL:v_c670974867", None, None),
        ("In its first twenty-four hours, it made 815.7 million dollars, a Guinness World Record.",
         "OFFICIAL:v_24ba6644de", "GTA 5: $815.7M", None),
        ("So GTA 6's first day was more than four times bigger.", "CLIP:launch_trailer_00685", "4.6X GTA 5", None),
        ("And the movies? Avatar, the highest-grossing film ever, made about 2.9 billion dollars in its whole run.",
         "CLIP:extended_look_07501", "AVATAR: $2.92B ALL-TIME", None),
        ("Rockstar calls it the biggest entertainment launch in history.", "CLIP:trailer_2_00346", None, None),
        ("Did you buy it on day one, or are you waiting for a sale? Pick a side. "
         "Follow for a new GTA 6 secret every day.", "CLIP:trailer_2_00920", None, None),
    ],
    facts=[
        {"claim": "Rockstar Games press release (Take-Two 8-K exhibit 99.1, New York, 20 Nov 2026): 'Grand Theft Auto "
                  "VI Shatters Entertainment Box Office Records with $3.79 Billion in Day One Retail Sales'; day one "
                  "retail sales based on company estimates through end of day November 19th worldwide; 'sold 32.5 "
                  "million units pre-release, a new record across all platforms'; 'the biggest entertainment launch "
                  "in history'.",
         "sources": ["https://www.sec.gov/Archives/edgar/data/0000946581/000162828026075217/exhibit9918k.htm"],
         "main": True},
        {"claim": "Variety: 'preorder and first-day sales reached $3.79 billion, the game developer announced "
                  "Friday'; it 'has already out-grossed the highest grossing movie of all time, 'Avengers: Endgame' ($2.9 "
                  "billion), in one day' (Wikipedia: Avatar now holds that record at $2.923B; both are below $3.79B).",
         "sources": ["https://au.variety.com/2026/more/news/gta-6-sales-billions-first-day-42778/"], "main": True},
        {"claim": "Highest-grossing film: Avatar, $2.923 billion worldwide (reclaimed the record from Avengers: "
                  "Endgame, $2.797 billion, in March 2021).",
         "sources": ["https://en.wikipedia.org/wiki/List_of_box_office_records_set_by_Avengers:_Endgame"],
         "main": True},
        {"claim": "Sensor Tower, an analytics firm, had estimated 19.1 million copies by the morning of release.",
         "sources": ["https://finance.yahoo.com/media-advertising/articles/two-set-shatter-sales-records-162847652.html"],
         "main": False},
        {"claim": "GTA V made $815.7 million in its first 24 hours, one of six sales world records confirmed by Guinness "
                  "World Records. $3.79B / $815.7M = 4.6.",
         "sources": ["https://www.guinnessworldrecords.com/news/2013/10/confirmed-grand-theft--auto-breaks-six-sales-world-records-51900"],
         "main": True},
    ],
    description="Rockstar says GTA 6 made $3.79 billion in day one retail sales (pre-orders included, to the end of "
                "19 Nov) and sold 32.5 million copies before release: more than any film's whole box office run.\n"
                "Sources: Rockstar Games / Take-Two press release (20 Nov 2026), Variety, Guinness World Records, "
                "Wikipedia (box office records).",
    hashtags=["#GTA6", "#GTA5", "#GrandTheftAuto"],
)


# ---- 22 Nov 2026 batch (written 21 Nov by the daily run; E1 short = kodak-radio + true-fat-jason; E2 = all) ----
S["gta6-console-best"] = dict(
    title="GTA 6 runs best on one console. Here's which",
    thumb_text="WHICH CONSOLE?",
    hook_card="WHICH CONSOLE?",
    cover_lines=["WHICH CONSOLE", "RUNS IT BEST?", "ONE STRUGGLES"],
    cover_frame={"shot": "trailer_1_00625", "f": 0.5, "x": 0.44},   # Lucia, red bandana, cash (R3: face)
    experiment="E1-long",
    beats=[
        ("On the wrong console, GTA 6 can drop to around twenty frames a second.", "CLIP:trailer_2_00232", None,
         "serious"),
        ("Digital Foundry tested them all. First, the bad news.",
         "CLIP:extended_look_09166", None, None),
        ("Every console aims for thirty frames a second. There's no sixty frames mode.",
         "CLIP:extended_look_07501", "30 FPS ON EVERY CONSOLE", None),
        ("Rockstar told Kotaku the consoles can't run its simulation any faster.",
         "CLIP:extended_look_12327", None, None),
        ("So which one holds thirty best?", "CLIP:extended_look_10833", None, "curious"),
        ("Last place: the Xbox Series S.", "CLIP:extended_look_10674", "LAST: SERIES S", None),
        ("It runs at just 720p, and in big shootouts it falls to around twenty.",
         "CLIP:extended_look_09432", "720p, ~20 FPS", None),
        ("The base PS5 and Series X sit in the middle, both at 1440p.", "CLIP:trailer_2_00346",
         "PS5 + SERIES X: 1440p", None),
        ("Blow up enough cars, and the PS5 dips to twenty-three.", "CLIP:trailer_2_01113", "PS5: DIPS TO 23",
         None),
        ("The Series X dips a bit lower, but on a 120 hertz VRR TV, those dips feel smoother.",
         "CLIP:extended_look_11192", "SERIES X: VRR HELPS", None),
        ("And the winner is the PS5 Pro.", "CLIP:launch_trailer_00685", "WINNER: PS5 PRO", "excited"),
        ("It's the only one with ray-traced shadows, and it looks close to native 4K.",
         "CLIP:extended_look_07446", "NEAR-4K + RT SHADOWS", None),
        ("On the Pro, Digital Foundry saw no drops in fifty hours of normal play.", "CLIP:extended_look_11275",
         None, None),
        ("PlayStation or Xbox: which side are you on? Follow for more GTA 6 tips.",
         "CLIP:trailer_2_00920", None, None),
    ],
    facts=[
        {"claim": "Digital Foundry (18 Nov 2026): every version targets 30 fps, no 40/60 fps mode; PS5 Pro 1440p "
                  "internal with PSSR to a near-4K image, the only version with ray-traced shadows, brief drops to "
                  "~24 fps only in an explosion-heavy test, ranked best; base PS5 and Series X 1440p internal, "
                  "spatially upscaled; Series X dips a touch below PS5 (~20-22 fps worst) with 120 Hz VRR and LFC "
                  "smoothing dips on a compatible TV; Series S 720p with FSR to ~1080p, 'around 20 FPS or lower' in "
                  "the heaviest action, a 'distant fourth'.",
         "sources": ["https://www.gtaboom.com/digital-foundry-finds-that-gta-6-indeed-runs-best-on-ps5-pro-b72f"],
         "main": True},
        {"claim": "Base PS5 dips as low as 23 fps when blowing up vehicles; DF saw no dips in normal play over 50+ "
                  "hours on PS5 Pro; DF called the Pro 'the best way to play this game by far'.",
         "sources": ["https://www.altchar.com/game-news/gta-vi-dips-as-low-as-23fps-on-base-ps5-in-heavy-action-digital-foundry-finds-aJybE7x7IsZa"],
         "main": True},
        {"claim": "Rockstar's Marc Chambers to Kotaku (18 Nov 2026): the hardware 'is not powerful enough to run the "
                  "game's complex simulation at higher frame rates'.",
         "sources": ["https://endgametools.com/en/gta-6/news/gta-6-30-fps-target",
                     "https://kotaku.com/grand-theft-auto-6-gta6-performance-framerate-ps5-xbox-series-x-s-2000758096"],
         "main": True},
    ],
    description="Digital Foundry tested GTA 6 on PS5, PS5 Pro, Xbox Series X and Series S. All aim for 30 fps; one "
                "holds it best, one struggles.\nSources: Digital Foundry (via GTA BOOM, AltChar, Endgame Tools), "
                "Kotaku.",
    hashtags=["#GTA6", "#PS5Pro", "#Xbox"],
)

S["gta6-dating-lucia"] = dict(
    title="Is dating Lucia in GTA 6 cheating? Couples disagree",
    thumb_text="IS IT CHEATING?",
    hook_card="IS IT CHEATING?",
    cover_lines=["IS DATING LUCIA", "CHEATING?", "COUPLES ARE ARGUING"],
    cover_frame={"shot": "trailer_1_00728", "f": 0.5, "x": 0.3},   # Lucia leaning over Jason, motel (R3: face)
    experiment="E1-long",
    beats=[
        ("Is dating Lucia in GTA 6 cheating on your real partner? Real couples can't agree.",
         "CLIP:trailer_1_00728", None, "amused"),
        ("In the game, you can look after Jason and Lucia's relationship.",
         "CLIP:extended_look_03869", None, None),
        ("Buy her flowers, pick up groceries, fix up the house, and a little heart pops up.",
         "CLIP:extended_look_04180", None, None),
        ("You can hold her hand.", "CLIP:trailer_2_00976", None, None),
        ("And Vice says even a robbery together counts as quality time.", "CLIP:trailer_1_00686", None,
         None),
        ("Ignore her goodnight text, and it can hurt the relationship a little.", "CLIP:extended_look_03894", None,
         None),
        ("On TikTok, X and Reddit, the arguments are getting heated.",
         "CLIP:extended_look_06535", None, None),
        ("One Reddit user wrote, \"Don't treat AI better than your actual girl.\"", "CLIP:extended_look_10037", None,
         None),
        ("Others say if a game ends your relationship, it was ending anyway.",
         "CLIP:extended_look_06595", None, None),
        ("Some couples are even signing ten-day contracts, so nobody interrupts a mission until November 29th.",
         "CLIP:extended_look_10919", "10-DAY 'GTA CONTRACTS'", None),
        ("And here's the twist: in the game, you can't cheat on Lucia. There's no one else to date.",
         "CLIP:extended_look_07899", None, "surprised"),
        ("And you can't break up with her.", "CLIP:extended_look_03021", None, None),
        ("Is dating Lucia cheating: yes or no? Pick a side. Follow for more GTA 6 facts.",
         "CLIP:extended_look_05748", None, None),
    ],
    facts=[
        {"claim": "Relationship tasks Lucia appreciates (Chapter 1): fix the car, buy flowers, pick up groceries, order "
                  "a necklace, haircut, house repairs; a heart notification appears when an action changes the "
                  "relationship; no romance option with anyone else and you can't break up (Output Lag, checked 20 "
                  "Nov 2026).",
         "sources": ["https://outputlag.com/guides/gta-6-lucia-relationship/"], "main": True},
        {"claim": "Vice (18 Nov 2026): hold R2 to hold hands; 'Even robbing a bank together counts as quality time'; "
                  "ignoring the goodnight text 'can hurt their relationship a little'; the romance is optional.",
         "sources": ["https://www.vice.com/en/article/gta-6-dating-vice-city/"], "main": True},
        {"claim": "Unilad (19 Nov 2026): heated arguments across TikTok, X and Reddit over whether in-game courtship "
                  "counts as cheating; a Reddit user: 'Don't treat AI better than your actual girl.'; pushback: 'If "
                  "'dating' a non-existent digital character is the cause for your relationship to end, it was going "
                  "to end anyway.'; couples signing 10-day 'contracts' to stop mission interruptions until November "
                  "29.",
         "sources": ["https://www.unilad.com/technology/gta-6-sparks-fierce-debate-in-game-courtship-counts-as-cheating-513504-20261119"],
         "main": True},
    ],
    description="Flowers, groceries, holding hands: GTA 6 lets you look after Jason and Lucia's relationship, and "
                "real couples are arguing about it.\nSources: Unilad, Vice, Output Lag.",
    hashtags=["#GTA6", "#Lucia", "#GrandTheftAuto"],
)

S["gta6-kodak-radio"] = dict(
    title="GTA 6 has a secret Kodak Black radio station",
    thumb_text="SECRET STATION",
    hook_card="SECRET STATION?",
    cover_lines=["KODAK BLACK HAS", "A SECRET STATION", "HOW TO UNLOCK IT"],
    cover_frame={"shot": "trailer_2_00795", "f": 0.5, "x": 0.31},   # Lucia + Jason, drinks at a bar (R3: face)
    experiment="E1-short",
    beats=[
        ("GTA 6 has a secret radio station, and it isn't on the normal dial.", "CLIP:extended_look_07899",
         None, "curious"),
        ("Vice says it's hosted by rapper Kodak Black, and it's called The Sniper of La Perle.",
         "CLIP:extended_look_12606", "THE SNIPER OF LA PERLE", None),
        ("To unlock it, you have to scan four posters around Vice City.",
         "CLIP:extended_look_10262", "SCAN 4 POSTERS", None),
        ("Three are in La Perle: Aunt Zola's Soul Food, TWA Ponya Tattoo, and the Drip Drops clothing store.", "CLIP:extended_look_12327", "3 IN LA PERLE", None),
        ("The fourth is upstairs at the Jack of Hearts club in Crosstown.", "CLIP:extended_look_10510",
         "JACK OF HEARTS CLUB", None),
        ("Find all four, and you unlock twenty-two songs, including Kodak Black's own.", "CLIP:extended_look_12735",
         "22 SONGS", "excited"),
        ("Going for one hundred percent completion? You need this station.", "CLIP:extended_look_11275", None, None),
        ("Kodak Black's hidden station or the normal radio: which side are you on? Follow for more GTA 6 secrets.",
         "CLIP:extended_look_05748", None, None),
    ],
    facts=[
        {"claim": "Vice (20 Nov 2026): a hidden playlist, 'The Sniper of La Perle', hosted by Kodak Black, not on the "
                  "main dial; unlocked by scanning four posters: Aunt Zola's Soul Food (cashier), TWA Ponya Tattoo "
                  "(entrance) and Drip Drops clothing store (counter) in La Perle, and an upstairs studio poster at "
                  "the Jack of Hearts club in Crosstown; 22 songs including Kodak Black tracks; needed for the 'Unique "
                  "Playlists' requirement for 100% completion.",
         "sources": ["https://www.vice.com/en/article/gta-6-players-discover-secret-radio-station-hosted-by-florida-rap-star-kodak-black/"],
         "main": True},
        {"claim": "Weird Al hosts an '80s hits radio station in GTA 6 (Kotaku's list of details players spotted).",
         "sources": ["https://kotaku.com/18-coolest-details-players-have-spotted-in-gta-6-so-far-2000758435"],
         "main": False},
    ],
    description="How to unlock The Sniper of La Perle, GTA 6's hidden Kodak Black station: four posters, three in "
                "La Perle and one in Crosstown.\nSources: Vice, Kotaku.",
    hashtags=["#GTA6", "#KodakBlack", "#GTA6Tips"],
)

S["gta6-weird-secrets"] = dict(
    title="GTA 6's weirdest secrets players found in week one",
    thumb_text="BIGFOOT IS REAL?",
    hook_card="BIGFOOT?",
    cover_lines=["BIGFOOT IS REAL?", "PLAYERS FOUND", "THE WEIRDEST SECRETS"],
    cover_frame={"shot": "launch_trailer_00263", "f": 0.5, "x": 0.25},   # Lucia in a red convertible (R3: face)
    experiment="E1-long",
    beats=[
        ("GTA 6 players have found Bigfoot, and he's not even the weirdest secret.", "CLIP:extended_look_10196",
         None, "amused"),
        ("Kotaku rounded up what players spotted, and it gets strange fast.",
         "CLIP:extended_look_15524", None, None),
        ("First, players have spotted Bigfoot in the game. And UFOs too.", "CLIP:trailer_1_00183", "BIGFOOT + UFOs", "surprised"),
        ("There's even a giant crab monster.", "CLIP:extended_look_10360", None, None),
        ("Get stranded at sea, and a dog riding a jet ski can show up to save you.", "CLIP:extended_look_10450",
         None, None),
        ("It takes you to an island of dogs, with hidden treasure worth over twelve hundred dollars.",
         "CLIP:extended_look_15728", "$1,200+ TREASURE", None),
        ("Parade says it's likely based on Loosy, a real Florida dog whose jet ski ride went viral.",
         "CLIP:launch_trailer_00026", "LOOSY, FORT LAUDERDALE", None),
        ("Rockstar hasn't confirmed that.", "CLIP:trailer_1_00398", None, None),
        ("You can even steal a scooter from an old lady.", "CLIP:extended_look_10262", None, "laughs softly"),
        ("And that's only what players have found so far.", "CLIP:extended_look_07446", None, None),
        ("Bigfoot or the jet ski dog: which is the best secret? Follow for more GTA 6 secrets.",
         "CLIP:trailer_2_00232", None, None),
    ],
    facts=[
        {"claim": "Kotaku (19-20 Nov 2026), details players spotted: steal a scooter from an old lady; a dog can ride a "
                  "jet ski; Bigfoot is real, UFOs exist, and there is a giant crab monster; 62 different kinds of "
                  "birds; Tony the bird from San Andreas makes a cameo; Weird Al hosts an '80s station.",
         "sources": ["https://kotaku.com/18-coolest-details-players-have-spotted-in-gta-6-so-far-2000758435"],
         "main": True},
        {"claim": "Parade (20 Nov 2026): if a protagonist is stranded at sea, 'a dog riding a jet-ski will appear' and "
                  "takes them to an island of dogs with hidden treasure worth over $1,200; the dog is 'likely based "
                  "on a real-life pup', Loosy, whose personal-watercraft ride in Fort Lauderdale went viral in May; "
                  "not confirmed by Rockstar.",
         "sources": ["https://parade.com/entertainment/gta-6-players-discover-beloved-character-may-be-based-on-real-florida-dog"],
         "main": True},
    ],
    description="Bigfoot, UFOs, a giant crab monster, a jet-ski rescue dog and a scooter theft: the strangest "
                "things players found in GTA 6's first days.\nSources: Kotaku, Parade.",
    hashtags=["#GTA6", "#GTA6Secrets", "#GrandTheftAuto"],
)

S["gta6-true-fat-jason"] = dict(
    title="GTA 6 players are trying to make Jason fat",
    thumb_text="TRUE FAT JASON",
    hook_card="HOW FAT?",
    cover_lines=["HOW FAT CAN", "JASON GET?", "PLAYERS TRIED IT"],
    cover_frame={"shot": "extended_look_10387", "f": 0.5, "x": 0.5},   # Lucia bench pressing (R3: face)
    experiment="E1-short",
    beats=[
        ("GTA 6 players have a new goal: make Jason as fat as possible.", "CLIP:extended_look_03021", None,
         "amused"),
        ("San Andreas' old weight system is back.", "CLIP:trailer_2_00383", None, None),
        ("Eat too much, and Jason or Lucia gains weight. Work out, and they build muscle.",
         "CLIP:extended_look_10387", None, None),
        ("One fan posted a max weight, low muscle Jason and called him True Fat Jason.", "CLIP:trailer_2_00232",
         "'TRUE FAT JASON'", None),
        ("The trick GamesRadar shared: eat at least four burgers or tacos, sleep, and skip the gym.",
         "CLIP:extended_look_07238", "4+ BURGERS, NO GYM", None),
        ("But here's the twist: True Fat Jason isn't very fat at all.", "CLIP:extended_look_03869", None,
         "surprised"),
        ("GamesRadar compared him and max weight Lucia to Red Dead 2's Arthur Morgan at his heaviest.",
         "CLIP:extended_look_10196", None, None),
        ("Neither seems quite as big.", "CLIP:extended_look_03021", None, None),
        ("Gym Jason or True Fat Jason: which one are you building? Follow for more GTA 6 secrets.",
         "CLIP:extended_look_05748", None, None),
    ],
    facts=[
        {"claim": "GamesRadar (19 Nov 2026): a fan posted 'max weight, low muscle Jason AKA the True Fat Jason'; a fan "
                  "method: 'eat at least four burgers or tacos', sleep, eat more, avoid workouts; 'Neither seems quite "
                  "as big as Arthur Morgan's at his heaviest'; headline: 'True Fat Jason' and 'max weight Lucia' "
                  "aren't very fat at all.",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-6-players-confirm-true-fat-jason-and-max-weight-lucia-arent-very-fat-at-all-setting-the-stage-for-the-first-pc-mod-to-super-size-them/"],
         "main": True},
        {"claim": "LADbible: Rockstar is bringing back San Andreas' weight and muscle system; 'Eating changes Jason and "
                  "Lucia's body weight.' 'Exercise visibly builds and tones their muscles.'",
         "sources": ["https://www.ladbible.com/entertainment/gaming/gta-6-gameplay-lucia-jason-weight-gain-feature-578092-20260827"],
         "main": True},
    ],
    description="San Andreas' weight system is back, and players are chasing 'True Fat Jason'. It turns out he isn't "
                "very fat at all.\nSources: GamesRadar, LADbible.",
    hashtags=["#GTA6", "#GTASanAndreas", "#GrandTheftAuto"],
)


# ---- 23 Nov 2026 batch (written 22 Nov by the daily run; E1 short = map-size + zelda-score; E2 = all) ----
S["gta6-lucia-actor"] = dict(
    title="GTA 6's Lucia actress was in GTA 5 all along",
    thumb_text="SHE WAS IN GTA 5",
    hook_card="SHE WAS IN GTA 5?",
    cover_lines=["LUCIA'S ACTRESS", "WAS IN GTA 5?", "SPOT HER ROLE"],
    cover_frame={"shot": "free_9FL_IE9FJnM_r0278_00180", "f": 0.06, "x": 0.5, "zone": "lower"},   # Lucia in prison, eyes above the logo (dry render: the trailer frame hid her face)   # Lucia in prison orange at a window (R3: face; 23 Nov: trailer_2_00961 showed her back)
    experiment="E1-long",
    beats=[
        ("The woman who plays Lucia in GTA 6 was already in GTA 5. You just never noticed.",
         "CLIP:extended_look_10196", None, "curious"),
        ("Her name is Manni Perez. She's nominated at the Game Awards for Best Performance, for playing Lucia.",
         "CLIP:extended_look_10132", "LUCIA: MANNI L. PEREZ", None),
        ("LADbible checked her IMDb, and her very first credit is GTA 5.", "OFFICIAL:v_c670974867",
         "FIRST CREDIT: GTA 5", None),
        ("She voiced a character called Clubber number two.", "CLIP:extended_look_10510", "'CLUBBER 2'", "amused"),
        ("Then, in a 2019 GTA Online update, she was a blackjack dealer with no name.", "OFFICIAL:v_24ba6644de",
         "UNNAMED DEALER, 2019", None),
        ("On TV, she's been in Jessica Jones, The Blacklist and Law and Order.", "CLIP:trailer_1_00084", None, None),
        ("And she trains in Muay Thai, Brazilian jiu-jitsu and MMA.", "CLIP:extended_look_10387", None, None),
        ("Back in 2018, she said her biggest fear was playing a woman who needs to be saved by a man.",
         "CLIP:extended_look_08816", None, None),
        ("And Jason? Dylan Rourke revealed on Instagram that he plays him.", "CLIP:trailer_2_00232",
         "JASON: DYLAN ROURKE", "excited"),
        ("It's his first video game. Before this, he was on Station 19 and Modern Family.",
         "CLIP:extended_look_03021", None, None),
        ("His message to fans ended with: See y'all in Leonida.", "CLIP:extended_look_07446", None, None),
        ("Lucia or Jason: whose story are you here for? Pick a side. Follow for more GTA 6 secrets.",
         "CLIP:extended_look_10919", None, None),
    ],
    facts=[
        {"claim": "LADbible (19 Nov 2026): Lucia is played by Manni L Perez (she shared the character graphic on her "
                  "Instagram); her first IMDb credit is 'Clubber 2' in GTA V; TV: Jessica Jones, The Blacklist, "
                  "Chicago P.D., Law & Order: SVU; trains Muay Thai, Brazilian jiu-jitsu, MMA. Dylan Rourke revealed "
                  "on Instagram that he played Jason; his statement ends 'See y'all in Leonida.'; his credits include "
                  "Station 19 and Modern Family.",
         "sources": ["https://www.ladbible.com/entertainment/gaming/gta-6-jason-lucia-manni-perez-dylan-rourke-484374-20261119"],
         "main": True},
        {"claim": "Yahoo (19 Nov 2026): Perez was nominated at the Game Awards for Best Performance for her voice work "
                  "as Lucia; credited as the voice of Clubber #2 in GTA V; an unnamed blackjack dealer in a 2019 GTA "
                  "Online update; 2018 Paz Magazine: 'my biggest fear is to play a woman that needs to be saved by a "
                  "man'.",
         "sources": ["https://www.yahoo.com/entertainment/celebrity/article/the-gta-6-voice-actor-for-lucia-has-finally-been-revealed-what-to-know-about-manni-perez-161144388.html"],
         "main": True},
        {"claim": "ScreenRant (19 Nov 2026): Jason is played by Dylan Rourke; GTA 6 is his video game debut; earlier TV "
                  "parts include Station 19 (three episodes) and Modern Family.",
         "sources": ["https://screenrant.com/gta-6-cast-voice-actors/"], "main": True},
    ],
    description="Lucia's actress Manni L. Perez had a tiny voice role in GTA 5 years before GTA 6. Plus Jason's "
                "actor, Dylan Rourke.\nSources: LADbible, Yahoo, ScreenRant.",
    hashtags=["#GTA6", "#Lucia", "#GTA5"],
)

S["gta6-map-size"] = dict(
    title="GTA 6's map vs GTA 5: how big is it really?",
    thumb_text="HOW BIG?",
    hook_card="HOW BIG?",
    cover_lines=["TWICE AS BIG", "AS GTA 5?", "WHAT WE KNOW"],
    cover_frame={"shot": "trailer_2_00232", "f": 0.5, "x": 0.6},   # Jason driving, close-up (R3: face)
    experiment="E1-short",
    beats=[
        ("How much bigger is GTA 6's map than GTA 5's? Here's what's actually known.", "CLIP:trailer_2_00232",
         None, "curious"),
        ("Rockstar still hasn't said how big the map is in square miles.", "CLIP:trailer_1_00300", None, None),
        ("But Forbes reports Rockstar puts it at around twice the size of GTA 5's map.", "OFFICIAL:v_3360902d78",
         "ABOUT 2x GTA 5", None),
        ("Then a YouTuber who says Rockstar told him this puts it at three times Red Dead Redemption 2.",
         "CLIP:trailer_1_00183", "3x RDR2 (REPORTED)", None),
        ("There are six regions, from Vice City to the swamps.", "CLIP:extended_look_10298", "6 REGIONS",
         None),
        ("Game Informer reports more than a hundred and seventy animal species.", "CLIP:extended_look_04645",
         "170+ ANIMAL SPECIES", "surprised"),
        ("And one estimate says driving across it takes about thirty-five minutes.", "CLIP:extended_look_07501",
         "~35 MIN TO CROSS", None),
        ("Bigger map or more detail: which matters more to you? Pick a side. Follow for more GTA 6 facts.",
         "CLIP:extended_look_11275", None, None),
    ],
    facts=[
        {"claim": "GTA Zone (updated 29 Oct 2026): 'Rockstar still hasn't published a square-mile figure, but it now "
                  "gives ratios' (roughly twice GTA 5).",
         "sources": ["https://gta-zone.com/news/gta-6-map-size/"], "main": True},
        {"claim": "Forbes (6 Oct 2026): 'GTA 6's Leonida is around twice the size of GTA 5's map, per Rockstar'; six "
                  "regions (Vice City, Leonida Keys, Grassrivers, Port Gellhorn, Ambrosia, Mount Kalaga National "
                  "Park); more than 170 animal species (Game Informer cover story).",
         "sources": ["https://www.forbes.com/sites/brianmazique/2026/10/06/gta-6s-map-is-about-twice-the-size-of-gta-5-with-hurricanes-and-170-animal-species/"],
         "main": True},
        {"claim": "SlashGear (19 Nov 2026): YouTuber TGG says Rockstar told him the map is three times RDR2's and twice "
                  "GTA V's; estimates (from outside Rockstar) say about 35 minutes to drive across the map.",
         "sources": ["https://www.slashgear.com/2319631/grand-theft-auto-6-map-huge-bigger-than-originally-thought/"],
         "main": True},
    ],
    description="Rockstar never gave GTA 6's map size in square miles. Here's what's reported: about twice GTA 5, "
                "six regions, 170+ animal species.\nSources: Forbes, SlashGear, GTA Zone.",
    hashtags=["#GTA6", "#GTA6Map", "#GTA5"],
)

S["gta6-online-when"] = dict(
    title="GTA 6 has no online mode. When is it coming?",
    thumb_text="NO ONLINE?",
    hook_card="NO ONLINE?",
    cover_lines=["NO ONLINE MODE?", "WHEN DOES IT", "FINALLY COME?"],
    cover_frame={"shot": "extended_look_03869", "f": 0.5, "x": 0.32},   # Jason in a tank top with Lucia (R3: face)
    experiment="E1-long",
    beats=[
        ("You can't play GTA 6 with your friends. Not online, and not on the same couch.",
         "CLIP:extended_look_03021", None, "serious"),
        ("The store pages say it plainly: Grand Theft Auto Six is a single-player experience.",
         "CLIP:extended_look_09166", "SINGLE-PLAYER ONLY", None),
        ("But GTA 5 didn't have online on day one either. It came out on September 17th, 2013.",
         "OFFICIAL:v_c670974867", None, None),
        ("GTA Online followed two weeks later, on October 1st, 2013.", "OFFICIAL:v_bd8dd92adc", "+2 WEEKS", None),
        ("So where is GTA 6's online mode? So far, Rockstar and Take-Two haven't announced one, or a date.",
         "CLIP:extended_look_12920", "NO DATE YET", "curious"),
        ("One hint came from Twitch's boss, Dan Clancy, in September.", "CLIP:trailer_1_00300", "TWITCH CEO DAN CLANCY",
         None),
        ("He told Bloomberg: \"You are going to see this big bump with GTA 6, but then an even bigger one next year "
         "when they launch multiplayer.\"", "CLIP:launch_trailer_00026", "'NEXT YEAR'", None),
        ("Bloomberg's Jason Schreier has also reported that the online part is expected in 2027.",
         "CLIP:extended_look_07446", "EXPECTED: 2027", None),
        ("Rockstar hasn't confirmed that.", "CLIP:trailer_1_00398", None, None),
        ("Story first, or online first: which one do you care about more? Pick a side. Follow for more GTA 6 "
         "facts.", "CLIP:extended_look_09766", None, None),
    ],
    facts=[
        {"claim": "Leonipedia (updated 21 Nov 2026): 'Status as of November 21, 2026: no online mode announced for GTA "
                  "6'; the PlayStation and Xbox store pages say 'Grand Theft Auto VI is a single-player experience'; "
                  "PlayStation Store: 1 player; Bloomberg's Jason Schreier (14 Oct 2026): the online component 'is "
                  "expected to be released in 2027'; Zelnick: 'We do expect to support GTA Online going forward.'",
         "sources": ["https://leonipedia.com/guides/online-release-date/"], "main": True},
        {"claim": "GameVerse (19 Nov 2026): GTA 6 is out and solo only: no online, no co-op, no split-screen; Rockstar "
                  "and Take-Two have not announced, named or dated an online mode.",
         "sources": ["https://gameverse.app/blog/gta-6-multiplayer"], "main": True},
        {"claim": "Just Jared (17 Nov 2026): GTA V launched 17 Sept 2013 and GTA Online arrived 1 Oct 2013, about two "
                  "weeks later; Twitch CEO Dan Clancy to Bloomberg (Sept 2026): 'You are going to see this big bump "
                  "with GTA 6, but then an even bigger one next year when they launch multiplayer.'",
         "sources": ["https://www.justjared.com/2026/11/17/gta-6-online-release-date-multiplayer-launch/"],
         "main": True},
    ],
    description="GTA 6 launched single-player only. GTA Online came two weeks after GTA 5; for GTA 6, Rockstar hasn't "
                "announced an online mode or date.\nSources: Leonipedia, GameVerse, Just Jared (Bloomberg).",
    hashtags=["#GTA6", "#GTAOnline", "#GTA6Online"],
)

S["gta6-zelda-score"] = dict(
    title="GTA 6's Metacritic fight just dragged in Zelda",
    thumb_text="99 OR 5.6?",
    hook_card="99 OR 5.6?",
    cover_lines=["CRITICS SAY 99", "PLAYERS SAY 5.6", "WHO'S RIGHT?"],
    cover_frame={"shot": "trailer_2_00631", "f": 0.5, "x": 0.43},   # Lucia in the prison yard (R3: face)
    experiment="E1-short",
    beats=[
        ("GTA 6's score fight has dragged in a Nintendo 64 classic: Zelda.", "CLIP:trailer_1_00728", None, "amused"),
        ("On Metacritic, critics gave it ninety-nine. That ties the best score of all time.", "CLIP:extended_look_07446",
         "CRITICS: 99", None),
        ("But on November 21st, its PlayStation 5 user score was just five point six.", "CLIP:extended_look_10037",
         "PLAYERS: 5.6", "surprised"),
        ("GTABase counted almost thirty thousand negative ratings.", "CLIP:extended_look_15524",
         "~30,000 NEGATIVE", None),
        ("Players complained about thirty frames a second, bugs, a slow start, and no physical disc.", "CLIP:extended_look_09166",
         None, None),
        ("Then it got weird. Zelda: Ocarina of Time also has a ninety-nine.",
         "CLIP:extended_look_07351", None, None),
        ("Its user score fell from nine point six to eight point seven in under a day.", "CLIP:extended_look_11437",
         "ZELDA: 9.6 TO 8.7", None),
        ("Push Square says that drop looks like GTA 6 fans hitting back.", "CLIP:extended_look_12606", None, None),
        ("Critics or players: who got GTA 6 right? Pick a side. Follow for more GTA 6 facts.",
         "CLIP:extended_look_12735", None, None),
    ],
    facts=[
        {"claim": "GTABase (21 Nov 2026): PS5 user score 5.6/10 vs critic score 99 (152 critics); 'Almost 30,000 user "
                  "ratings are negative, 44% of the total'; complaints include 30 FPS, bugs, slow pace at the start, "
                  "no physical copy; Ocarina of Time (N64) also has a 99.",
         "sources": ["https://www.gtabase.com/gta-6/articles/gta-6-review-bombed-on-metacritic"], "main": True},
        {"claim": "Notebookcheck (21 Nov 2026): GTA 6 user score 'currently 5.6/10'; its 99 Metascore ties the N64 "
                  "Zelda for best of all time; Ocarina of Time's user rating fell 'from 9.6 to 8.7' in less than 24 "
                  "hours.",
         "sources": ["https://www.notebookcheck.net/Zelda-Ocarina-of-Time-Metacritic-user-rating-sinks-in-response-to-GTA-6-review-bombing.1456403.0.html"],
         "main": True},
        {"claim": "Push Square (21 Nov 2026): fans of the Rockstar release 'appear to have launched a counter-attack' on "
                  "Ocarina of Time; CBR (21 Nov 2026): complaints about bugs, 30 fps and no physical disc.",
         "sources": ["https://www.pushsquare.com/news/2026/11/gta-6-ps5-review-bombing-out-of-control-as-zelda-receives-revenge-ratings",
                     "https://www.cbr.com/grand-theft-auto-6-metacritic-user-rating-review-scores/"],
         "main": True},
    ],
    description="Critics gave GTA 6 a 99 on Metacritic; players gave it 5.6 (PS5, 21 Nov). Then Zelda: Ocarina of "
                "Time's user score dropped.\nSources: GTABase, Notebookcheck, Push Square, CBR.",
    hashtags=["#GTA6", "#Metacritic", "#Zelda"],
)

S["gta6-egg-tower"] = dict(
    title="GTA 6 hid a real Easter egg at the top of a tower",
    thumb_text="AT THE VERY TOP",
    hook_card="AT THE TOP?",
    cover_lines=["HIDDEN EASTER EGG", "AT THE VERY TOP", "HOW TO FIND IT"],
    cover_frame={"shot": "extended_look_10132", "f": 0.5, "x": 0.4},   # Lucia in the 'Baddie' crop top (R3: face)
    experiment="E1-long",
    beats=[
        ("Climb what may be the highest point in GTA 6, and you find a real Easter egg.",
         "CLIP:extended_look_07899", None, "curious"),
        ("It's a radio tower in South Vice-Dale County, and the climb is long.", "CLIP:trailer_1_00026",
         "SOUTH VICE-DALE", None),
        ("At the top, there's a literal nest of eggs.", "CLIP:extended_look_15698", "A NEST OF EGGS",
         "amused"),
        ("Throw one off the tower, and it triggers a special cutscene.", "CLIP:extended_look_07446", None, None),
        ("The egg lands on someone's windshield.", "CLIP:extended_look_04835", None, "laughs softly"),
        ("But there's something stranger in the sky.", "CLIP:trailer_2_00831", None, None),
        ("In Port Gellhorn, after 2 a.m., a bright light can appear above you.", "CLIP:trailer_2_01188",
         "PORT GELLHORN, 2 AM", None),
        ("Run toward it, and you might see a woman being abducted by aliens.", "CLIP:trailer_2_00996", None,
         "surprised"),
        ("Play as Jason, and it becomes a rescue mission at an abandoned research facility.",
         "CLIP:extended_look_02513", None, None),
        ("The door code is found at a military airfield.", "CLIP:launch_trailer_00390",
         "CODE: 2-3-4-1", None),
        ("Inside the facility, you can find a living alien and carry it out.", "CLIP:launch_trailer_00423", None, None),
        ("You even get an achievement for it: The Truth Is Out There.", "CLIP:trailer_1_00300", "TRUTH IS OUT THERE",
         None),
        ("Egg tower or alien rescue: which one are you trying first? Pick a side. Follow for more GTA 6 secrets.",
         "CLIP:extended_look_12606", None, None),
    ],
    facts=[
        {"claim": "ComicBook (20 Nov 2026): a radio tower in South Vice-Dale County, arguably the highest point in the "
                  "game, long climb; 'players are rewarded with a literal nest of eggs at the top'; throwing one off "
                  "'will actually trigger a special cutscene' (the egg hits someone's windshield). Alien abduction: "
                  "Port Gellhorn, outside at 2am or later, a bright light in the sky; running toward it you may see a "
                  "woman being abducted by aliens; as Jason, a rescue quest at an abandoned research facility in "
                  "Pelican Valley, entry code 2-3-4-1 found at a military airfield; a living alien Jason can carry "
                  "out; achievement 'The Truth is Out There'.",
         "sources": ["https://comicbook.com/gaming/list/5-most-exciting-gta-6-easter-eggs-players-have-found-after-launch-day/"],
         "main": True},
    ],
    description="A literal Easter egg nest on top of a radio tower in South Vice-Dale County, and an alien abduction "
                "in Port Gellhorn after 2 a.m.\nSource: ComicBook.",
    hashtags=["#GTA6", "#GTA6Secrets", "#EasterEgg"],
)


S["gta6-xbox-60fps"] = dict(
    title="GTA 6's Xbox glitch breaks the 30 fps lock",
    thumb_text="BEAT THE 30 FPS LOCK",
    hook_card="30 FPS? NOT ON XBOX",
    cover_lines=["XBOX GLITCH BEATS", "THE 30 FPS LOCK?", "HERE'S THE CATCH"],
    cover_frame={"shot": "extended_look_09026", "f": 0.5, "x": 0.58},   # Lucia driving, looking back (R3: face)
    experiment="E1-short",
    beats=[
        ("GTA 6 is locked to thirty frames a second. But Xbox players found a way around it.",
         "CLIP:extended_look_07899", None, "curious"),
        ("A player on Reddit spotted it first.", "CLIP:extended_look_10037", None, None),
        ("It only works on Xbox, with Quick Resume, and a 120 hertz TV.", "CLIP:extended_look_11192",
         "XBOX + 120HZ TV ONLY", None),
        ("Set your Xbox to sixty hertz, then start the game.", "CLIP:extended_look_09166", "STEP 1: 60HZ", None),
        ("When the six stars appear in the intro, switch back to 120.", "CLIP:extended_look_09432",
         "STEP 2: BACK TO 120HZ", None),
        ("Then open another game without quitting, and switch back.", "CLIP:extended_look_10833",
         "STEP 3: SWAP GAMES", None),
        ("The catch? You'll rarely hit sixty. It's usually around forty.", "CLIP:extended_look_07501",
         "~40 FPS, RARELY 60", "amused"),
        ("And animations run twice as fast, because the physics are tied to the frame rate.",
         "CLIP:launch_trailer_00469", "2x SPEED", None),
        ("Rockstar could patch it later.", "CLIP:extended_look_12327", None, None),
        ("Faster but unstable, or a steady thirty: which side are you on?",
         "CLIP:extended_look_03021", None, None),
    ],
    facts=[
        {"claim": "RockstarINTEL (Aaron Trueman, 22 Nov 2026): the game is otherwise 'locked to a target of 30FPS on "
                  "all consoles'; 'this neat trick actually unlocks the frame rate of the game'; 'First spotted by "
                  "u/Meowwie64' on Reddit; 'this is only possible on XBOX due to its reliance on the excellent Quick "
                  "Resume feature'; 'You must also be using a display that supports 120Hz.' Steps: set the Xbox frame "
                  "rate to 60Hz in TV & Display settings; boot GTA VI; wait until you see the 6 Stars in the intro "
                  "sequence; change the display settings back to 120Hz; cold boot another game (not already in Quick "
                  "Resume) via the Xbox Guide without quitting GTA VI; switch back to GTA VI. Downsides: 'You'll "
                  "rarely hit 60FPS', typically around 40FPS, unstable; physics are tied to frame rate, so gameplay "
                  "animations run at twice the normal speed (cutscenes unaffected). 'It is possible Rockstar decides "
                  "to patch this in the future.'",
         "sources": ["https://rockstarintel.com/gta-vi-60fps-glitch-discovered-and-heres-how-to-do-it/"],
         "main": True},
        {"claim": "Digital Foundry (18 Nov 2026): every console version targets 30 fps; there is no 60 fps mode.",
         "sources": ["https://www.gtaboom.com/digital-foundry-finds-that-gta-6-indeed-runs-best-on-ps5-pro-b72f"],
         "main": False},
    ],
    description="An Xbox Quick Resume trick unlocks GTA 6's 30 fps cap: the steps, and the catch (about 40 fps, "
                "double-speed animations). Found by a Reddit user; Rockstar could patch it.\n"
                "Source: RockstarINTEL.",
    hashtags=["#GTA6", "#Xbox", "#GTA6Tips"],
)

S["gta6-jason-army"] = dict(
    title="GTA 6's Jason was in the Army. Rockstar explains",
    thumb_text="JASON WAS IN THE ARMY",
    hook_card="JASON, EX-ARMY?",
    cover_lines=["JASON WAS IN", "THE ARMY?", "ROCKSTAR EXPLAINS"],
    cover_frame={"shot": "trailer_2_00882", "f": 0.5, "x": 0.63},   # Jason in a black tee, Lucia beside (R3: face)
    experiment="E1-long",
    beats=[
        ("Jason from GTA 6 used to be in the Army. But GTA 6's story lead says that's not a statement.",
         "CLIP:extended_look_03021", None, "curious"),
        ("Here's how Rockstar describes him.", "CLIP:trailer_2_00081", None, None),
        ("Jason grew up around grifters and crooks.", "CLIP:launch_trailer_00119", None, None),
        ("Then he did a stint in the Army, trying to shake off his troubled teens.", "CLIP:trailer_2_00232",
         "A STINT IN THE ARMY", "serious"),
        ("Now he's back doing what he knows best: working for local drug runners.", "CLIP:extended_look_09994",
         None, None),
        ("Then he meets Lucia, who could be the best or worst thing to ever happen to him.",
         "CLIP:trailer_1_00728", None, None),
        ("So does the Army part mean something? Rupert Humphries, Rockstar's senior vice president of narrative, "
         "told Love magazine:", "CLIP:extended_look_07446", None, None),
        ("\"We didn't want to make any kind of statement with Jason's backstory.\"", "CLIP:extended_look_15698",
         "QUOTE: R. HUMPHRIES", None),
        ("He says Jason does what he does because of his material circumstances.", "CLIP:trailer_2_00188", None,
         None),
        ("But he says a lot is up to the player: does he need to do it, or is he wired differently from other people?",
         "CLIP:extended_look_10081", None, "curious"),
        ("Pushed by money, or wired that way: which side are you on?",
         "CLIP:extended_look_08816", None, None),
    ],
    facts=[
        {"claim": "GamesRadar+ (Catherine Lewis, 5 Oct 2026): Rockstar introduced Jason as someone who 'grew up "
                  "around grifters and crooks', spent 'a stint in the Army trying to shake off his troubled teens' "
                  "and is back 'doing what he knows best, working for local drug runners'; Lucia 'could be the best or "
                  "worst thing to ever happen to him'. Rupert Humphries, GTA 6's senior vice president of narrative "
                  "(the story lead), told Love magazine: 'We didn't want to make any kind of statement with Jason's "
                  "backstory.' He said Jason takes the measures he does 'because of his material circumstances', 'but "
                  "a lot of this is up to the player to decide whether he needs to do that or if it's a choice he "
                  "makes because he's wired differently from other people.'",
         "sources": ["https://gamesradar.com/games/grand-theft-auto/gta-6-story-lead-insists-rockstar-didnt-want-to-make-any-kind-of-statement-with-jasons-ex-military-background"],
         "main": True},
    ],
    description="Rockstar says Jason did a stint in the Army before going back to crime. GTA 6's story lead, Rupert "
                "Humphries, says it wasn't meant as a statement, and leaves his reasons up to you.\n"
                "Source: GamesRadar+ (Love magazine interview).",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Story"],
)

S["gta6-real-cheetah"] = dict(
    title="GTA 6's Cheetah supercar is real. It costs £1 million",
    thumb_text="£1 MILLION GTA CAR",
    hook_card="A REAL GTA 6 CAR?",
    cover_lines=["A REAL GTA CAR", "FOR £1 MILLION?", "WHERE TO BUY IT"],
    cover_frame={"shot": "extended_look_07899", "f": 0.5, "x": 0.62},   # Lucia in a parked car (R3: face)
    experiment="E1-short",
    beats=[
        ("The Cheetah from GTA 6 is real, and it costs one million pounds.", "CLIP:trailer_2_00232",
         None, "surprised"),
        ("Rockstar teamed up with West Coast Customs to build it.", "CLIP:extended_look_07018", None, None),
        ("Underneath, it's a Ferrari Testarossa.", "CLIP:trailer_1_00325",
         "A REAL TESTAROSSA", None),
        ("It's on show at Selfridges in London until November 28th.", "CLIP:extended_look_04786",
         "SELFRIDGES, LONDON", None),
        ("You can't just add it to a basket. You go through Selfridges' personal shoppers.",
         "CLIP:extended_look_11560", None, "amused"),
        ("In the game, the Cheetah comes with the ninety-nine dollar Ultimate Edition.", "CLIP:extended_look_07501",
         "IN-GAME: $99.99 EDITION", None),
        ("In 2013, Rockstar gave away a real GTA 5 car. It later sold for about forty-five thousand dollars.",
         "OFFICIAL:v_a9877dd12c", "GTA 5 CAR: ~$45,000", None),
        ("One fan joked: in the game you steal it, at Selfridges you need a mortgage.", "CLIP:extended_look_09432",
         None, "laughs softly"),
        ("Real Cheetah or game Cheetah: which do you want?",
         "CLIP:extended_look_04835", None, None),
    ],
    facts=[
        {"claim": "TweakTown (Nov 2026): 'Rockstar's real GTA 6 supercar costs $1.3 million, while the in-game one is "
                  "in a $99.99 edition'; 'a customized Ferrari Testarossa reworked to look like the Grotti Cheetah'; "
                  "'Rockstar Games collaborated with West Coast Customs'; 'available to purchase for £1 million via "
                  "Selfridges Personal Shopping'; 'there's no add to cart button here'; the Selfridges pop-up runs "
                  "'from November 9 to November 28'; 'The in-game '95 Cheetah is included in GTA 6's $99.99 Ultimate "
                  "Edition.'",
         "sources": ["https://www.tweaktown.com/news/114594/rockstars-real-gta-6-supercar-costs-1-3-million-while-the-in-game-one-is-in-a-99-99-edition/index.html"],
         "main": True},
        {"claim": "Top Gear (13 Nov 2026): 'This £1m GTA 6 'Grotti Cheetah' (Ferrari Testarossa) is up for sale at "
                  "Selfridges'; built for Rockstar by LA-based West Coast Customs; 'a very Vice City-coded "
                  "blue-and-pink paint job'; 'Back in 2013, the game's developer gave away a real-life version of the "
                  "'Bravado Banshee''.",
         "sources": ["https://www.topgear.com/car-news/gaming/ps1m-gta-6-grotti-cheetah-ferrari-testarossa-sale-selfridges"],
         "main": True},
        {"claim": "IBTimes UK (10 Nov 2026): the 2013 GTA 5 promotion gave away a real Bravado Banshee; the winner "
                  "'eventually sold the vehicle for about $45,000 (£33,469) on eBay'; one commenter joked: 'In the game "
                  "you steal it. At Selfridges you need a mortgage.'",
         "sources": ["https://www.ibtimes.co.uk/rockstar-gta-6-grotti-cheetah-million-pound-supercar-1831230"],
         "main": True},
    ],
    description="Rockstar and West Coast Customs turned a Ferrari Testarossa into GTA 6's Grotti Cheetah. It's at "
                "Selfridges London (to 28 Nov) for £1 million. In the game, it's in the $99.99 Ultimate Edition.\n"
                "Sources: TweakTown, Top Gear, IBTimes UK.",
    hashtags=["#GTA6", "#GrottiCheetah", "#Selfridges"],
)

S["gta6-chiliad-secret"] = dict(
    title="GTA 6 brought back GTA 5's Mount Chiliad mystery",
    thumb_text="CHILIAD IS BACK",
    hook_card="REMEMBER CHILIAD?",
    cover_lines=["GTA 5'S MOUNTAIN", "MYSTERY IS BACK?", "LISTEN AT THE BAR"],
    cover_frame={"shot": "trailer_2_00976", "f": 0.2, "x": 0.46},   # Jason close-up in a car (24 Nov: 03021 at f 0.8 was too dark; cover as published)
    experiment="E1-long",
    beats=[
        ("A secret in GTA 6 brings back a GTA 5 mystery from 2013.", "CLIP:extended_look_10196", None, "curious"),
        ("In an early mission, Donnie Carter calls Jason to meet him and Brian.", "CLIP:launch_trailer_00119",
         None, None),
        ("Then Donnie sends Jason to a bar nearby.", "CLIP:trailer_2_00895", None, None),
        ("And as you walk up, some random locals are talking about Mount Chiliad.", "CLIP:trailer_2_00416",
         None, "surprised"),
        ("That's the big mountain in GTA 5's Blaine County.", "OFFICIAL:v_3360902d78", "MOUNT CHILIAD (GTA 5)",
         None),
        ("Back in 2013, players found a strange mural at the top.", "OFFICIAL:v_fdac18d437", None, None),
        ("It seemed to show a UFO, a jetpack and an egg, with mysterious symbols.", "CLIP:launch_trailer_00685",
         "UFO + JETPACK + EGG", None),
        ("Players searched Los Santos and Blaine County for clues.", "CLIP:extended_look_02968", None, None),
        ("In 2017, GTA Online added a jetpack and a secret underground base.", "OFFICIAL:v_a457313ec2",
         "DOOMSDAY HEIST, 2017", None),
        ("But not everyone was convinced the mystery was solved.", "CLIP:extended_look_10037", None, None),
        ("Now one player says the locals in GTA 6 \"were talking about how there was a hidden bunker with jetpacks "
         "and eggs under Chiliad.\"", "CLIP:trailer_2_00996", None, None),
        ("A real clue, or just Rockstar teasing: which side are you on?",
         "CLIP:extended_look_03021", None, None),
    ],
    facts=[
        {"claim": "GAMINGbible (Richard Breslin, 20 Nov 2026): a hidden NPC conversation in an early GTA VI mission: "
                  "Donald 'Donnie' Carter calls Jason to meet him and Brian Heder, then sends Jason to a nearby bar; "
                  "approaching it, 'seemingly random NPCs' talk about 'the strange events surrounding Mount Chiliad in "
                  "Blaine County'. Found by Reddit user Tr1angleChoke; SprungVenus: 'Heard that too; they were talking "
                  "about how there was a hidden bunker with jetpacks and eggs under Chiliad.' GTA V released in "
                  "September 2013; at the top of Mount Chiliad players found 'a strange mural featuring what appeared "
                  "to be a UFO, a jetpack and an egg, along with several mysterious symbols'; players searched Los "
                  "Santos and Blaine County for clues; Rockstar added a jetpack and a secret underground facility in "
                  "GTA Online's Doomsday Heist update in 2017, but 'not everyone was convinced' the mystery was "
                  "solved; Rockstar may be 'simply teasing its fans'. The writer had not heard it first-hand.",
         "sources": ["https://www.gamingbible.com/news/gta-6-gta-5-mount-chiliad-mystery-easter-egg-802897-20261120",
                     "https://www.reddit.com/r/GTA6/comments/1y02b4y/crazy_npc_easter_egg_dialog_in_gta_6/"],
         "main": True},
    ],
    description="Players say random locals in an early GTA 6 mission talk about GTA 5's Mount Chiliad mystery: the "
                "2013 mural with a UFO, a jetpack and an egg.\nSource: GAMINGbible (Reddit finds).",
    hashtags=["#GTA6", "#MountChiliad", "#GTA5"],
)

S["gta6-outsold-consoles"] = dict(
    title="GTA 6 outsold three consoles before it even launched",
    thumb_text="OUTSOLD 3 CONSOLES",
    hook_card="BEAT 3 CONSOLES?",
    cover_lines=["OUTSOLD 3 CONSOLES", "BEFORE LAUNCH?", "HERE ARE THE NUMBERS"],
    cover_frame={"shot": "launch_trailer_00631", "f": 0.2, "x": 0.56},   # Lucia on a rooftop at sunset (24 Nov: 10081 at f 0.2 showed her back; cover as published)
    experiment="E1-long",
    beats=[
        ("Before launch, GTA 6 outsold three famous game consoles.", "CLIP:extended_look_10132", None,
         "surprised"),
        ("Take-Two says it sold thirty-two and a half million copies before release.", "CLIP:extended_look_07446",
         "32.5M BEFORE RELEASE", None),
        ("That beats the original Xbox, at twenty-four million.", "CLIP:extended_look_10618", "XBOX: 24M", None),
        ("It beats the GameCube, at about twenty-two million.", "CLIP:extended_look_11148", "GAMECUBE: 21.74M",
         None),
        ("And it beats Sega's Mega Drive, at almost thirty-one million.", "CLIP:extended_look_04835",
         "MEGA DRIVE: 30.75M", None),
        ("It came very close to the Nintendo 64, at thirty-two point nine million.", "CLIP:launch_trailer_00026",
         "N64: 32.93M", "amazed"),
        ("GAMINGbible says that makes it the thirtieth best-selling game of all time, from day one.",
         "CLIP:extended_look_12606", "#30 OF ALL TIME", None),
        ("Elden Ring took three years to sell that many.", "CLIP:trailer_1_00183", None, None),
        ("For comparison, GTA 5 sold about eleven million on its first day.", "OFFICIAL:v_c670974867",
         "GTA 5 DAY ONE: ~11M", None),
        ("GTA 5 went on to sell two hundred and thirty-five million. That's third of all time, behind Minecraft "
         "and Tetris.", "OFFICIAL:v_24ba6644de", "GTA 5: 235M", None),
        ("Will GTA 6 pass GTA 5's two hundred and thirty-five million? Yes or no: pick a side.",
         "CLIP:extended_look_07899", None, None),
    ],
    facts=[
        {"claim": "GAMINGbible (Olly Smith, 22 Nov 2026): 'As revealed by Take-Two Interactive, Rockstar's parent "
                  "company, Grand Theft Auto VI has sold 32.5 million units pre-release across PlayStation 5 and Xbox "
                  "Series X/S' (company estimates through the end of 19 November); this 'comes exceedingly close to "
                  "the lifetime sales of the Nintendo 64, which has shifted 32.93 million units since 1996'; more "
                  "than other consoles: Sega Mega Drive (30.75M), original Xbox (24M), Nintendo GameCube (21.74M); "
                  "'GTA VI has already become the 30th best-selling game of all time in its first day alone'; 'it "
                  "took Elden Ring three years to hit the same number of sales'; GTA V sold 'around 11 million copies "
                  "in the first day of release'; GTA V lifetime 235 million, third behind Minecraft (425M) and "
                  "Tetris (520M).",
         "sources": ["https://www.gamingbible.com/news/gta-6-day-one-copies-sold-270457-20261122"],
         "main": True},
    ],
    description="Take-Two: 32.5 million GTA 6 copies sold before release. That's more than the original Xbox, "
                "GameCube and Mega Drive sold in their lifetimes, and close to the N64.\nSources: GAMINGbible, "
                "Take-Two.",
    hashtags=["#GTA6", "#GTA6Sales", "#GTA5"],
)


# ---- RESERVE scripts (20 Nov 2026, owner away): evergreen, no time words; used only if a slot is empty ----
S["gta6-lucia-liberty"] = dict(
    title="GTA 6's Lucia isn't from Vice City. Here's where",
    thumb_text="LUCIA'S REAL HOME",
    hook_card="NOT FROM VICE CITY?",
    cover_lines=["LUCIA ISN'T FROM", "VICE CITY?", "HERE'S WHERE"],
    cover_frame={"shot": "extended_look_10196", "f": 0.5, "x": 0.45},   # Lucia close-up, purple wall (25 Nov: 08816 cover was too dark; f 0.3 = profile)
    experiment="E4-lucia",
    beats=[
        ("Lucia is the star of GTA 6, but she isn't from Vice City.", "CLIP:extended_look_10196", None, "curious"),
        ("She moved there from Liberty City. That's GTA's own version of New York.", "CLIP:extended_look_15698",
         "FROM LIBERTY CITY", None),
        ("Rockstar's bio says: \"Lucia's father taught her to fight as soon as she could walk.\"",
         "CLIP:extended_look_10387", "QUOTE: ROCKSTAR GAMES", None),
        ("And fighting for her family is what landed her in the Leonida Penitentiary.", "CLIP:trailer_2_00631",
         None, None),
        ("Rockstar says it was sheer luck that got her out.", "CLIP:trailer_2_00498", None, None),
        ("In the trailer, it's Jason who picks her up from jail.", "CLIP:trailer_1_00604", None, None),
        ("Her new rule? \"Only smart moves from here.\"", "CLIP:extended_look_10132", None, "amused"),
        ("So what is she after? Rockstar says: \"Lucia wants the good life her mom has dreamed of since their days "
         "in Liberty City.\"", "CLIP:extended_look_07446", "QUOTE: ROCKSTAR GAMES", None),
        ("And instead of just dreaming about it, Lucia is ready to take matters into her own hands.",
         "CLIP:extended_look_03021", None, None),
        ("So is Lucia doing this for her family, or for herself? Which side are you on?",
         "CLIP:trailer_1_00728", None, None),
    ],
    facts=[
        {"claim": "GamesRadar+ (Scott McCrae, 6 May 2025): Rockstar revealed that protagonist Lucia 'has moved to Vice "
                  "City from none other than Liberty City', GTA's New York. Rockstar's bio: 'More than anything, Lucia "
                  "wants the good life her mom has dreamed of since their days in Liberty City', and instead of "
                  "half-baked fantasies she is prepared to take matters into her own hands. In the trailer, Jason "
                  "picks Lucia up from jail.",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/liberty-city-lives-on-in-spirit-as-gta-6-reveals-new-protagonist-lucia-is-from-gtas-new-york"],
         "main": True},
        {"claim": "Rockstar's character descriptions (via GTA BOOM): 'Lucia's father taught her to fight as soon as "
                  "she could walk.' She was incarcerated at the Leonida Penitentiary for a crime connected to "
                  "'fighting for her family'; Rockstar describes her release as 'sheer luck'; her line: 'only smart "
                  "moves from here'. Lucia 'grew up in Liberty City, the GTA universe's version of New York'; she is "
                  "'prepared to take matters into her own hands', unlike her mother's 'half-baked fantasies'.",
         "sources": ["https://www.gtaboom.com/everything-confirmed-about-jason-and-lucia-in-gta-6-cc2c",
                     "https://www.gtaboom.com/every-gta-6-character-confirmed-so-far-156f"], "main": True},
    ],
    description="Lucia isn't from Vice City: Rockstar's bio says she came from Liberty City, GTA's New York. Her "
                "father taught her to fight, fighting for her family put her in the Leonida Penitentiary, and she "
                "wants the good life her mom dreamed of.\nSources: Rockstar Games character text via GamesRadar+ "
                "and GTA BOOM.",
    hashtags=["#GTA6", "#LuciaCaminos", "#LibertyCity"],
)

S["gta6-money-glitch"] = dict(
    title="GTA 6's money glitch survived the new update",
    thumb_text="MONEY GLITCH LIVES",
    hook_card="THE GLITCH SURVIVED",
    cover_lines=["MONEY GLITCH", "SURVIVED THE UPDATE?", "HOW IT WORKS"],
    cover_frame={"shot": "trailer_2_01418", "f": 0.5, "x": 0.42},   # Jason on a motorbike, plane overhead (24 Nov check)
    beats=[
        ("GTA 6 just got a new update, and the infinite money glitch survived it.", "CLIP:extended_look_10132",
         None, "surprised"),
        ("On PS5 it's about six hundred megabytes. On Xbox, about 1.6 gigs.", "CLIP:extended_look_11192",
         "PS5 604MB / XBOX 1.6GB", None),
        ("It fixes crashes, the weather, autosaves, phone calls and wanted levels.", "CLIP:extended_look_09432",
         None, None),
        ("But the money glitch is completely untouched.", "CLIP:extended_look_09994", None, None),
        ("Here's how it works. In an abandoned red barn northeast of Hamlet, there are drugs and a bag of cash to grab.",
         "CLIP:extended_look_02513", "RED BARN, NE OF HAMLET", None),
        ("Players load up to four stash bags into their trunk, then save and reload.", "CLIP:extended_look_10037",
         "UP TO 4 BAGS", None),
        ("The loot comes back, but the bags stay in the car.", "CLIP:trailer_2_00452", None, None),
        ("Sell it at a fence like Brian's Lockup, and that's roughly eight to eleven thousand dollars a run.",
         "CLIP:extended_look_06719", "$8K-$11K PER RUN", None),
        ("So why are so many players skipping it?", "CLIP:trailer_2_00795", None, None),
        ("Early GTA 6 leans on the feeling of being broke, and some players call the glitch an easy way to ruin "
         "the experience.", "CLIP:extended_look_05543", None, None),
        ("TweakTown also reports that some of that farmed cash can get restricted later.", "CLIP:extended_look_09166",
         None, "amused"),
        ("So: glitch your way rich, or grind it out? Which side are you on?", "CLIP:extended_look_03021",
         None, None),
    ],
    facts=[
        {"claim": "Notebookcheck (Chibuike Okpara, 23 Nov 2026): the new GTA 6 update 'leaves the lucrative infinite "
                  "money glitch completely untouched'; download 603.8 MB on PlayStation 5 and 1.6 GB on Xbox Series "
                  "X|S; Rockstar's patch notes list crash fixes and fixes for weather, autosave, phone calls, Wanted "
                  "Level, the deadlift bar and partners handing bags to fences. The glitch: an apparently abandoned "
                  "red barn northeast of Hamlet with cocaine bundles and a cash-filled stash bag; up to four stash "
                  "bags fit in a vehicle trunk; players save and immediately reload with the trunk's cargo intact; "
                  "'up to $10,000 per run'.",
         "sources": ["https://www.notebookcheck.net/New-GTA-6-update-leaves-infinite-money-glitch-untouched.1457986.0.html"],
         "main": True},
        {"claim": "TweakTown (Hamid Murtaza, 22 Nov 2026): 'GTA 6 already has an infinite money glitch, but many "
                  "players are skipping it'; loot the red barn northeast of Hamlet, load the bags into a car, drive "
                  "away and return or save and reload so the loot respawns while the bags stay in the vehicle, sell "
                  "at a fence such as Brian's Lockup; 'roughly $8,000 to $11,000 per run'; 'Early GTA 6 leans heavily "
                  "on the feeling of being broke'; some replies call it 'an easy way to ruin the experience'; "
                  "'certain funds become restricted later' for players who farmed early.",
         "sources": ["https://www.tweaktown.com/news/114814/gta-6-already-has-an-infinite-money-glitch-but-many-players-are-skipping-it/index.html"],
         "main": True},
        {"claim": "ComicBook.com (Logan Moore, 23 Nov 2026): Rockstar hasn't patched the infinite money glitch; it "
                  "is mentioned nowhere in the update's patch notes.",
         "sources": ["https://comicbook.com/gaming/news/gta-6-money-infinite-glitch-bug-update/"], "main": False},
    ],
    description="GTA 6's 23 November update (about 604 MB on PS5, 1.6 GB on Xbox) fixed crashes and more, but not "
                "the red-barn money glitch: roughly $8,000-$11,000 a run. Why many players skip it.\n"
                "Sources: Notebookcheck, TweakTown, ComicBook.com.",
    hashtags=["#GTA6", "#GTA6Tips", "#GTA6Update"],
)

S["gta6-jason-landlord"] = dict(
    title="GTA 6's Jason lives rent-free. Here's the catch",
    thumb_text="JASON'S LANDLORD",
    hook_card="NO RENT? REALLY?",
    cover_lines=["JASON LIVES", "RENT-FREE?", "MEET HIS LANDLORD"],
    cover_frame={"shot": "trailer_2_00188", "f": 0.2, "x": 0.54},   # Jason in cap + sunglasses at his house (24 Nov check)
    beats=[
        ("In GTA 6, Jason has a place in the Keys, and he lives there rent-free.", "CLIP:trailer_2_00188",
         None, "curious"),
        ("Sounds like a dream, until you meet his landlord.", "CLIP:trailer_2_00081", None, None),
        ("His name is Brian.", "CLIP:trailer_2_00851", "BRIAN HEDER", None),
        ("Rockstar calls him \"a classic drug runner from the golden age of smuggling in the Keys.\"",
         "CLIP:trailer_1_00183", "QUOTE: ROCKSTAR GAMES", None),
        ("And he's still at it, moving product through his boat yard with his third wife, Lori.",
         "CLIP:launch_trailer_00026", None, "amused"),
        ("So what does Jason pay instead of rent? He helps with local shakedowns.", "CLIP:extended_look_10330",
         None, None),
        ("Rockstar says Jason grew up around grifters and crooks, so none of this is new to him.",
         "CLIP:extended_look_05543", None, None),
        ("His friend Cal works with Brian too.", "CLIP:extended_look_11437", None, None),
        ("Rockstar says Cal \"feels safest hanging at home, snooping on Coast Guard comms with a few beers and some "
         "private browser tabs open.\"", "CLIP:trailer_2_01293", "QUOTE: ROCKSTAR GAMES", "laughs softly"),
        ("So the house is free. The job just comes with it.", "CLIP:trailer_2_00114", None, None),
        ("A free house in the Keys, but you work for a smuggler: deal or no deal?", "CLIP:extended_look_07899",
         None, None),
    ],
    facts=[
        {"claim": "GamesRadar+ (Anna Koselke, 6 May 2025), quoting Rockstar's character text: Brian is 'still moving "
                  "product through his boat yard with his third wife, Lori'; Jason lives at his place 'so long as he "
                  "helps with local shakedowns'; 'Cal feels safest hanging at home, snooping on Coast Guard comms with "
                  "a few beers and some private browser tabs open.' Cal is friends with Jason.",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/rockstar-gives-us-our-best-look-at-the-gta-6-characters-yet-from-a-beer-loving-conspiracy-believing-hermit-to-a-rap-duo-with-a-relentless-social-media-presence"],
         "main": True},
        {"claim": "GTA BOOM: Jason works 'for local drug runners' in the Leonida Keys, living rent-free with a "
                  "veteran trafficker named Brian Heder. Rockstar: 'Brian's a classic drug runner from the golden age "
                  "of smuggling in the Keys.' (Jason's landlord, boat yard). PSU: Cal is a friend of Jason and an "
                  "associate of Brian.",
         "sources": ["https://www.gtaboom.com/everything-confirmed-about-jason-and-lucia-in-gta-6-cc2c",
                     "https://www.gtaboom.com/every-gta-6-character-confirmed-so-far-156f",
                     "https://www.psu.com/news/grand-theft-auto-vi-details-jason-lucias-backgrounds-introduces-cal-boobie-drequan-more"],
         "main": True},
        {"claim": "GamesRadar+ (5 Oct 2026): Rockstar introduced Jason as someone who 'grew up around grifters and "
                  "crooks'.",
         "sources": ["https://gamesradar.com/games/grand-theft-auto/gta-6-story-lead-insists-rockstar-didnt-want-to-make-any-kind-of-statement-with-jasons-ex-military-background"],
         "main": False},
    ],
    description="Jason lives rent-free in the Keys, at a place owned by Brian Heder, a classic drug runner who still "
                "moves product through his boat yard. The rent: local shakedowns. Plus Cal, in Rockstar's words.\n"
                "Sources: Rockstar Games character text via GamesRadar+, GTA BOOM, PSU.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Story"],
)

S["gta6-44-million"] = dict(
    title="GTA 6 sold 44.9 million in four days, analyst says",
    thumb_text="44.9M IN 4 DAYS?",
    hook_card="BIGGER THAN MOVIES?",
    cover_lines=["44.9 MILLION SOLD", "IN FOUR DAYS?", "VS TWO BLOCKBUSTERS"],
    cover_frame={"shot": "extended_look_11609", "f": 0.5, "x": 0.8},   # Jason in a dark suit, airport lounge (24 Nov check)
    beats=[
        ("In four days, GTA 6 made about as much as two blockbuster movies combined.", "CLIP:extended_look_11609",
         None, "surprised"),
        ("That's the estimate from Rhys Elliott at Alinea Analytics.", "CLIP:extended_look_07446",
         "ALINEA ANALYTICS", None),
        ("He estimates it sold 44.9 million copies by the end of its first weekend.", "CLIP:extended_look_15524",
         "44.9M COPIES (EST.)", None),
        ("That's more than four billion dollars in four days.", "CLIP:extended_look_15485", "$4B+ IN 4 DAYS", None),
        ("Spider-Man: Brand New Day made over two and a half billion at the box office.", "CLIP:extended_look_07351",
         "SPIDER-MAN: $2.5B+", None),
        ("Christopher Nolan's The Odyssey made about 1.8 billion.", "CLIP:extended_look_15698",
         "THE ODYSSEY: $1.8B", None),
        ("Together, that's about 4.3 billion. GTA 6 roughly matched it in one long weekend.",
         "CLIP:extended_look_09432", "MOVIES: ~$4.3B", None),
        ("The report even says it made twice as much as Taylor Swift's entire Eras Tour.",
         "CLIP:extended_look_06422", "2x THE ERAS TOUR", "amused"),
        ("Rockstar's own number is 3.79 billion dollars on day one.", "CLIP:launch_trailer_00026",
         "OFFICIAL DAY 1: $3.79B", None),
        ("The 44.9 million is an estimate. Neither Rockstar nor Take-Two has confirmed it.",
         "CLIP:trailer_2_00452", None, None),
        ("The same estimate puts about three in four of those copies on PS5.", "CLIP:extended_look_11192",
         "PS5: 75.1% (EST.)", None),
        ("Elliott calls it the biggest entertainment launch of all time. Do you agree, yes or no?",
         "CLIP:extended_look_07899", None, None),
    ],
    facts=[
        {"claim": "LevelUp (23 Nov 2026): 'Analyst Rhys Elliott from Alinea Analytics estimates that, by the end of "
                  "its first weekend, GTA 6 had already sold a staggering 44.9 million copies worldwide' (PS5 and Xbox "
                  "Series X|S); approximately $4 billion USD in 4 days; 'roughly equal to the combined box office' of "
                  "Spider-Man: Brand New Day ('surpassed $2.5 billion USD') and Christopher Nolan's The Odyssey "
                  "('reached $1.8 billion USD'), 'Together, both productions generated approximately $4.3 billion "
                  "USD'; 'generated twice as much revenue as Taylor Swift's entire Eras Tour'; Elliott calls it the "
                  "biggest entertainment launch of all time; the figures 'have not been officially confirmed'.",
         "sources": ["https://www.levelup.com/en/news/gta-6-has-reportedly-sold-more-than-44-million-copies-and-its-revenue-nearly-matches-the-combined-box-office-earnings-of-spider-man-and-the-odyssey/"],
         "main": True},
        {"claim": "Gadget Review via Yahoo Finance (Rex Edison, 23 Nov 2026): Alinea Analytics put launch-weekend "
                  "sell-through at 44.9 million copies between the 19 November release and the end of 22 November, "
                  "'more than $4 billion in consumer revenue'; 'Neither number has been confirmed by Rockstar Games or "
                  "parent company Take-Two Interactive.' Rockstar's own figure: '$3.79 billion in worldwide first-day "
                  "retail sales'. PS5 '33.7 million copies, or 75.1%'; Xbox '11.2 million copies, representing 24.9%'.",
         "sources": ["https://finance.yahoo.com/media-advertising/articles/gta-vi-launch-weekend-sales-190418068.html"],
         "main": True},
    ],
    description="Alinea Analytics estimates GTA 6 sold 44.9 million copies and made over $4 billion by the end of "
                "its first weekend - about the box office of Spider-Man: Brand New Day and The Odyssey combined. "
                "Rockstar and Take-Two haven't confirmed it; their own day-one figure is $3.79 billion.\n"
                "Sources: LevelUp, Gadget Review (Yahoo Finance).",
    hashtags=["#GTA6", "#GTA6Sales", "#GrandTheftAuto"],
)

S["gta6-fortnite-drop"] = dict(
    title="GTA 6 pulled players away from Fortnite, analyst says",
    thumb_text="FORTNITE FEELS IT",
    hook_card="FORTNITE DOWN 28%?",
    cover_lines=["FORTNITE PLAYERS", "LEAVING FOR GTA?", "THE NUMBERS"],
    cover_frame={"shot": "extended_look_06943", "f": 0.5, "x": 0.49},   # Lucia in a red bandana, robbery (24 Nov check)
    beats=[
        ("GTA 6 has been out for one week, and Fortnite is already feeling it.", "CLIP:extended_look_10196",
         None, "curious"),
        ("Rhys Elliott at Alinea Analytics estimates 40.8 million people logged in to play it last Sunday.",
         "CLIP:extended_look_07446", "40.8M ON SUNDAY (EST.)", None),
        ("So where did all those players come from?", "CLIP:trailer_2_00452", None, None),
        ("The same analyst says Fortnite's player base is down about twenty-eight percent.",
         "CLIP:extended_look_15524", "FORTNITE: ABOUT -28%", None),
        ("And Call of Duty is down forty-two percent.", "CLIP:extended_look_09432", "CALL OF DUTY: -42%",
         "surprised"),
        ("Before launch, Sensor Tower predicted this. It said other games could lose more than ten percent of their "
         "daily players in GTA 6's first month.", "CLIP:extended_look_06719", "PREDICTED: OVER -10%", None),
        ("And it named Fortnite as one of the most exposed.", "CLIP:extended_look_05648", None, None),
        ("None of these numbers have been officially confirmed. They're analyst estimates.", "CLIP:extended_look_15698", None, None),
        ("So, back to Fortnite when the hype fades, or is GTA 6 your new main? Which side are you on?",
         "CLIP:extended_look_03021", None, None),
    ],
    facts=[
        {"claim": "LevelUp (23 Nov 2026), reporting Alinea Analytics (analyst Rhys Elliott): about 40.8 million people "
                  "logged in on Sunday, November 22; Fortnite's player base down about 28%; Call of Duty down 42%; "
                  "these figures 'have not been officially confirmed'.",
         "sources": ["https://www.levelup.com/en/news/gta-6-has-reportedly-sold-more-than-44-million-copies-and-its-revenue-nearly-matches-the-combined-box-office-earnings-of-spider-man-and-the-odyssey/"],
         "main": True},
        {"claim": "GTA BOOM (Ray Ampoloquio, 17 Nov 2026): Sensor Tower projected that daily active player numbers "
                  "across games other than GTA VI 'could fall more than 10% in the month after launch'; it 'names "
                  "Fortnite and single-player AAA titles as the most exposed'.",
         "sources": ["https://www.gtaboom.com/sensor-tower-says-fortnite-stands-to-lose-the-most-players-after-gta-vi-launches-7982"],
         "main": True},
    ],
    description="An analyst estimate says 40.8 million people played GTA 6 on its first Sunday, while Fortnite fell "
                "about 28% and Call of Duty 42%. Sensor Tower predicted the dip before launch. None of it is "
                "official.\nSources: LevelUp (Alinea Analytics), GTA BOOM (Sensor Tower).",
    hashtags=["#GTA6", "#Fortnite", "#GTA6News"],
)

# ---- 26 Nov 2026 batch (written 25 Nov by the daily run; slots 12:00 / 14:00 / 17:00 / 20:00 / 02:00 UTC) ----

S["gta6-lucia-looks"] = dict(
    title="GTA 6: Lucia's hidden looks are in magazines. Here's how",
    thumb_text="LUCIA'S HIDDEN LOOKS",
    hook_card="15 HIDDEN LOOKS",
    cover_lines=["LUCIA HAS 15", "HIDDEN LOOKS?", "HERE'S HOW TO GET THEM"],
    cover_frame={"shot": "trailer_1_00084", "f": 0.6, "x": 0.5},   # Lucia in prison orange, face clear (25 Nov preview)
    experiment="E4-lucia",
    beats=[
        ("Lucia has fifteen hidden looks in GTA 6, and they're tucked away inside magazines.",
         "CLIP:extended_look_10132", None, "curious"),
        ("Players found magazines hidden all over Leonida.", "CLIP:extended_look_04786", None, None),
        ("Get close to one, and your Waink app pops up. Scan it, and the style unlocks.",
         "CLIP:extended_look_03894", "SCAN IT WITH WAINK", None),
        ("Then you'll find it at the salon or the tattoo parlor.", "CLIP:extended_look_04115", None, None),
        ("Community guides count fifteen magazine styles just for Lucia, with hair and makeup.",
         "CLIP:extended_look_07899", "LUCIA: 15 STYLES", None),
        ("Jason gets thirteen.", "CLIP:trailer_2_00188", "JASON: 13 STYLES", "amused"),
        ("There are also seventeen tattoos and thirty-four luxury watches to collect.",
         "CLIP:extended_look_12606", "17 TATTOOS, 34 WATCHES", None),
        ("That's seventy-nine unlockables in total, by the guides' count.", "CLIP:extended_look_07446",
         "79 UNLOCKABLES", "surprised"),
        ("And Rockstar didn't publish any instructions for this. Players worked it out themselves.",
         "CLIP:extended_look_02968", None, None),
        ("Want new makeup and nails? Look for the lip icon. That's a beauty parlour.",
         "CLIP:trailer_1_00728", "LIP ICON = MAKEUP", None),
        ("So: Lucia's trailer look, or a brand new style? Which side are you on?",
         "CLIP:extended_look_10196", None, None),
    ],
    facts=[
        {"claim": "Notebookcheck (Karan Sharma, 24 Nov 2026): players 'have discovered that scanning hidden magazines "
                  "across Leonida can unlock exclusive hairstyles for Jason and hairstyles and makeup options for "
                  "Lucia'; magazines are scanned with the Waink app, whose pop-up shows up when the player is close to "
                  "one; after scanning, the style 'will become accessible through the salon or tattoo parlor'. "
                  "'According to community guides, there are 79 different cosmetic unlockable items, which include 13 "
                  "Jason magazine styles, 15 Lucia magazine styles, 17 magazine tattoos, and 34 luxury watches.' "
                  "Rockstar 'did not publish official instructions explaining how the Waink magazine unlocks would "
                  "work'.",
         "sources": ["https://www.notebookcheck.net/GTA-6-Waink-app-unlocks-new-hairstyles-and-makeup-for-Jason-and-Lucia.1458943.0.html"],
         "main": True},
        {"claim": "VGC (Jordan Middler, 18 Nov 2026): change hair at barber shops or stylists around Leonida; for "
                  "Lucia, 'if you go to a beauty parlour (indicated by a lip icon when hovering over the location "
                  "icon) you can change her makeup and nails'; Jason and Lucia each have signature hairstyles.",
         "sources": ["https://www.videogameschronicle.com/guide/how-to-change-hair-in-gta-6"], "main": True},
    ],
    description="Lucia's extra hairstyles and makeup hide in magazines across Leonida: scan them with the Waink app, "
                "then pick the style at a salon. Community guides count 15 Lucia styles, 13 for Jason, 17 tattoos "
                "and 34 watches.\nSources: Notebookcheck, VGC.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTA6Tips"],
)

S["gta6-ps-record"] = dict(
    title="GTA 6 is PlayStation's biggest launch ever, Sony says",
    thumb_text="39 MILLION PLAYERS",
    hook_card="SONY'S NEW RECORD",
    cover_lines=["39 MILLION PLAYERS", "IN FOUR DAYS?", "SONY'S NEW RECORD"],
    cover_frame={"shot": "launch_trailer_00119", "f": 0.5, "x": 0.67},   # 26 Nov fix: 10330 at f 0.2 showed a hoop, face under the logo
    beats=[
        ("Sony just called GTA 6 the biggest launch in PlayStation history.", "CLIP:trailer_2_00188", None,
         "excited"),
        ("That's across three decades and five console generations.", "CLIP:extended_look_07501",
         "5 CONSOLE GENERATIONS", None),
        ("More than thirty-nine million people played it on PS5 in its first four days.",
         "CLIP:extended_look_12606", "39M+ PS5 PLAYERS", None),
        ("Together, they played six hundred and eighty-three million hours.", "CLIP:extended_look_09432",
         "683M HOURS", None),
        ("That's about seventy-eight thousand years of GTA, in four days.", "CLIP:extended_look_15698",
         "~78,000 YEARS", "surprised"),
        ("The average player put in seventeen point four hours.", "CLIP:extended_look_11437", "17.4 HOURS EACH",
         "amused"),
        ("It also set PlayStation's record for the highest number of players in one game at the same time.",
         "CLIP:extended_look_12735", None, None),
        ("That beat the old records for multiplayer and free-to-play games too.", "CLIP:extended_look_10618",
         None, None),
        ("And seventy percent of brand-new PS5s played GTA 6 first.", "CLIP:extended_look_11192",
         "70% OF NEW PS5s", None),
        ("One thing Sony didn't share: the actual peak number.", "CLIP:extended_look_02226", None, "short pause"),
        ("And remember, that's PlayStation alone. Xbox players aren't counted.", "CLIP:extended_look_09166",
         None, None),
        ("So where did you play it first: PS5 or Xbox? Pick a side.", "CLIP:extended_look_10132", None, None),
    ],
    facts=[
        {"claim": "Sony (PlayStation Blog, 23 Nov 2026, quoted by GamesRadar+, Anna Koselke, 24 Nov 2026): 'becoming "
                  "the biggest game launch in PlayStation history, across three decades and five console "
                  "generations'; 'More than 39 million unique players have experienced Jason and Lucia's story in "
                  "Grand Theft Auto 6 on PlayStation 5'; 'GTA 6 set a new record for the highest number of concurrent "
                  "players for any game on PlayStation, surpassing previous records across multiplayer, free-to-play, "
                  "and single-player titles'; 'players cumulatively logged an incredible 683 million hours'; 'an "
                  "average of 17.4 hours'; 'GTA 6 was the first game played on 70% of new PS5 consoles'.",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-6-is-the-biggest-launch-in-playstation-history-with-sony-reporting-more-than-39-million-unique-players-playing-rockstars-new-game-on-ps5/"],
         "main": True},
        {"claim": "Player.One (Theo Stering, 24 Nov 2026): Sony's figures cover November 19 to 22, 'its first four "
                  "days'; 'Sony didn't publish the actual peak concurrent count or name the previous record holder'; "
                  "the 39 million counts unique players on PS5 and 'doesn't include anyone playing on Xbox Series "
                  "X|S'. Push Square (Liam Croft, 24 Nov 2026): from launch on 19 November through the opening "
                  "weekend, over 39 million unique players; PlayStation's post: 'the biggest launch in PlayStation "
                  "history'. Calculated: 683 million hours / 8,766 hours a year = about 77,900 years.",
         "sources": ["https://www.player.one/gta-6-breaks-playstation-launch-record-over-39m-ps5-players-log-683m-hours-70-new-ps5s-run-it-164608",
                     "https://www.pushsquare.com/news/2026/11/gta-6-officially-the-biggest-launch-in-playstation-history-with-over-39-million-players"],
         "main": True},
    ],
    description="Sony says GTA 6 is the biggest launch in PlayStation history: 39 million+ PS5 players in four days, "
                "683 million hours (about 78,000 years), and a new record for players at once. Xbox isn't counted."
                "\nSources: Sony via GamesRadar+, Player.One, Push Square.",
    hashtags=["#GTA6", "#PS5", "#PlayStation"],
)

S["gta6-steal-cars"] = dict(
    title="GTA 6 won't let you steal every car. Here's how",
    thumb_text="2 TOOLS YOU NEED",
    hook_card="CARS YOU CAN'T STEAL?",
    cover_lines=["SOME CARS WON'T", "LET YOU STEAL THEM?", "THE 2 TOOLS YOU NEED"],
    cover_frame={"shot": "launch_trailer_00263", "f": 0.5, "x": 0.25},   # 26 Nov fix: 00604 at f 0.8 showed no face
    beats=[
        ("It's called Grand Theft Auto, but some GTA 6 cars won't let you steal them. Not yet.",
         "CLIP:extended_look_07899", None, "curious"),
        ("Rockstar North's Rob Nelson put it like this: \"Previously, you could just press triangle to automatically hotwire and "
         "steal any vehicle that you wanted and take off.\"", "CLIP:extended_look_07501", "QUOTE: ROCKSTAR", None),
        ("Now some parked cars stay locked until you get the right tools.", "CLIP:extended_look_08740", None, None),
        ("Tool one: the Slim Jim, from Chapter 2.", "CLIP:trailer_1_00702", "SLIM JIM: CHAPTER 2", None),
        ("It opens locks quietly, and the trunk opens without the alarm. Some have cash inside.",
         "CLIP:extended_look_09994", None, "amused"),
        ("But it can't start a keyless car. That needs tool two: the key cloner, from Chapter 3.",
         "CLIP:extended_look_04835", "KEY CLONER: CHAPTER 3", None),
        ("Stand by the door, pick Clone Key, and find the sweet spot.", "CLIP:extended_look_11192", None, None),
        ("Nelson says you can smash the window and get in, \"but you can't start it without the key cloner.\"",
         "CLIP:extended_look_09166", "QUOTE: ROCKSTAR", None),
        ("One old trick still works: \"You can always carjack any driver you see.\"", "CLIP:extended_look_09432",
         "QUOTE: ROCKSTAR", "excited"),
        ("A grabbed car might still have a tracker. Advanced ones tell the cops where you are.",
         "CLIP:extended_look_09766", None, None),
        ("So: smash the window, or Slim Jim and sneak? Which side are you on?", "CLIP:extended_look_03021",
         None, None),
    ],
    facts=[
        {"claim": "GamesRadar+ (Dustin Bailey, 27 Aug 2026), quoting Rockstar North's Rob Nelson to IGN: 'Previously, "
                  "you could just press triangle to automatically hotwire and steal any vehicle that you wanted and "
                  "take off.' 'you start off the game and there are certain parked cars that are not accessible to you "
                  "until you get a bit further along with the story and you acquire certain tools to get into them.' "
                  "'You can always carjack any driver you see.'",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/rockstar-says-gta-6-wont-let-you-magically-hotwire-every-car-you-acquire-certain-tools-to-get-into-them/"],
         "main": True},
        {"claim": "Kotaku (Zack Zwiezen, 28 Aug 2026): Nelson told TGG: 'You can smash the window and get in, but you "
                  "can't start it without the key cloner.' A carjacked car 'might still have a tracker in it'.",
         "sources": ["https://kotaku.com/for-the-first-time-in-25-years-gta-6-will-make-stealing-cars-hard-2000729419"],
         "main": True},
        {"claim": "PC Gamer (Andrea Shearon, 18 Nov 2026): 'You get the slim jim from Moses during Chapter 2'; "
                  "'Unlocking a car with a slim jim also lets you pop the trunk without setting off an alarm, and you "
                  "might find some goodies in car trunks like weapons, drugs, or cash'; 'A slim jim won't start a car "
                  "with keyless ignition', that needs a key cloner. 'You get the key cloner in Chapter 3'; stand next "
                  "to the door, select 'Clone Key', use the stick to find the sweet spot; advanced trackers 'relay your "
                  "exact location to the cops'.",
         "sources": ["https://www.pcgamer.com/games/grand-theft-auto/gta-6-slim-jim/",
                     "https://www.pcgamer.com/games/grand-theft-auto/gta-6-clone-keys/"], "main": True},
    ],
    description="GTA 6 locks some parked cars until you get the right tools: the Slim Jim (Chapter 2) opens them "
                "quietly, the key cloner (Chapter 3) starts keyless cars, and carjacking still works.\nSources: "
                "Rockstar's Rob Nelson via GamesRadar+ and Kotaku; PC Gamer.",
    hashtags=["#GTA6", "#GTA6Tips", "#GrandTheftAuto"],
)

S["gta6-mario-caps"] = dict(
    title="GTA 6 hides Mario-style caps for Jason and Lucia",
    thumb_text="MARIO-STYLE CAPS",
    hook_card="A MARIO SECRET?",
    cover_lines=["MARIO CAPS FOR", "JASON AND LUCIA?", "HOW TO FIND THEM"],
    cover_frame={"shot": "extended_look_10081", "f": 0.2, "x": 0.55},   # Jason in a cap by the van, face clear at f 0.2 (25 Nov preview)
    beats=[
        ("Players found a secret in GTA 6 that gives Jason and Lucia Mario and Luigi-style caps.",
         "CLIP:extended_look_10081", None, "excited"),
        ("It's in the far north of Leonida, past Mount Kalaga, at some old stone ruins.", "CLIP:trailer_1_00183",
         "NORTH OF MOUNT KALAGA", None),
        ("First, find a purple tarp near the ruins and interact with it.", "CLIP:extended_look_04675",
         "1. PURPLE TARP", None),
        ("Then climb the ruins, and stand in the smoke rising from one of the broken columns.",
         "CLIP:trailer_2_01113", "2. STAND IN THE SMOKE", None),
        ("A hidden block appears above your head.", "CLIP:extended_look_10330", "3. HIT THE BLOCK", "curious"),
        ("The player who found it, xGarbett, couldn't break it by jumping, so they shot it instead.",
         "CLIP:extended_look_02968", None, "amused"),
        ("It still worked. A familiar little tune plays, and two caps pop out.", "CLIP:extended_look_13887",
         None, None),
        ("A red one with a J for Jason, and a green one with an L for Lucia.", "CLIP:extended_look_03869",
         "RED J + GREEN L", None),
        ("Kotaku's Zach Zwiezen tested it, then tried the caps on at a clothing store.", "CLIP:trailer_2_00416",
         None, None),
        ("So who wears it better: Jason in red, or Lucia in green? Pick a side.", "CLIP:extended_look_10196",
         None, None),
    ],
    facts=[
        {"claim": "VGTimes (Arkadiy Andrienko, 24 Nov 2026): in Lammox County, 'north of Leonida beyond Mount Kalaga', "
                  "players 'have found a hidden Easter egg that unlocks red and green caps for Jason and Lucia'; "
                  "'players must interact with a purple tarp, climb the ruins, and stand in smoke rising from one of "
                  "the columns'; a hidden block appears above the character; hitting it plays a familiar tune and "
                  "releases two caps, one with a J (Jason) and one with an L (Lucia); the secret 'does not use "
                  "Nintendo's names or symbols'; the discoverer, xGarbett, couldn't break the block by jumping, so "
                  "they shot it instead, and that still revealed the caps; Kotaku's Zach Zwiezen also tested the find "
                  "and went to a clothing store to try on the accessories.",
         "sources": ["https://vgtimes.com/gaming-news/175580-gta-6-easter-egg-lets-jason-and-lucia-wear-mario-and-luigi-style-caps.html"],
         "main": True},
        {"claim": "KhelNow (Mahaksh Chouhan, 24 Nov 2026): the Easter egg is in northern Leonida, beyond Mount Kalaga, "
                  "at abandoned stone ruins; interact with the item on a purple tarp, climb to the top of the nearby "
                  "ruins, stand inside the plume of smoke rising from one of the broken columns; a floating invisible "
                  "block appears above the character; rewards: a red cap with the letter 'J' for Jason and a green cap "
                  "with the letter 'L' for Lucia; DiscussingFilm (23 Nov): 'A Mario easter egg has been found in GTA "
                  "6.'",
         "sources": ["https://khelnow.com/gaming/gta-6-mario-luigi-easter-egg-location-202611"], "main": True},
    ],
    description="Players found a Mario-style secret in GTA 6: past Mount Kalaga, use the purple tarp, stand in the "
                "smoke on the ruins and hit the hidden block for a red J cap (Jason) and a green L cap (Lucia).\n"
                "Sources: VGTimes, KhelNow.",
    hashtags=["#GTA6", "#GTA6Secrets", "#EasterEgg"],
)

S["gta6-lose-cash"] = dict(
    title="GTA 6 takes all your cash when you die. Keep it like this",
    thumb_text="KEEP YOUR CASH",
    hook_card="DIE = LOSE IT ALL?",
    cover_lines=["DIE AND LOSE", "ALL YOUR CASH?", "3 WAYS TO KEEP IT"],
    cover_frame={"shot": "launch_trailer_00670", "f": 0.5, "x": 0.6},   # Jason + Lucia embracing on a balcony at sunset (25 Nov preview)
    beats=[
        ("Die in GTA 6, and every dollar in your pocket is gone.", "CLIP:extended_look_03021", None, "serious"),
        ("In older GTA games, you only lost part of it. Not anymore.", "OFFICIAL:v_24ba6644de", None, None),
        ("And money matters more this time. Rockstar says you need enough of it to move the story forward.",
         "CLIP:extended_look_09994", None, None),
        ("Here's how to keep it. One: a BuckMe bank account, from an early Chapter 1 mission.",
         "CLIP:extended_look_03894", "1. BUCKME ACCOUNT", None),
        ("You can't move cash in the app. You have to visit an ATM.", "CLIP:extended_look_10699",
         None, "amused"),
        ("Banked money isn't totally safe: one guide says you still lose a little of it when you die.",
         "CLIP:extended_look_09432", None, None),
        ("Two: Family Savings. Money you put in there can't be withdrawn, and it can't be lost.",
         "CLIP:extended_look_07446", "2. FAMILY SAVINGS", None),
        ("Three: the floorboards in Jason's bedroom. Cash stashed there survives death and arrest.",
         "CLIP:trailer_2_00188", "3. FLOORBOARD STASH", None),
        ("One catch: later story events can affect that stash.", "CLIP:trailer_2_00996", None, "short pause"),
        ("And big buys need the bank anyway. Anything over a thousand dollars has to come from BuckMe.",
         "CLIP:extended_look_04835", "OVER $1,000 = BUCKME", None),
        ("So: carry your cash and risk it, or bank every dollar? Which side are you on?",
         "CLIP:extended_look_10132", None, None),
    ],
    facts=[
        {"claim": "GamesFuze (Andrés, 19 Nov 2026, updated 22 Nov): 'In previous games in the series, you would only "
                  "lose a part of your money. However, in GTA 6, you lose everything you have on hand.' Stash: at "
                  "Jason's House, interact with 'the floorboards in the bedroom'; stashed money and items are kept on "
                  "death or arrest; 'Later story events can affect your stash.' BuckMe unlocks by completing the 'Buck "
                  "Me' mission, one of the first missions in Chapter 1; 'you cannot transfer funds between your on-hand "
                  "cash and BuckMe account within the app itself. You will need to go to ATMs every time'; on death or "
                  "arrest 'you'll still lose a small amount of your BuckMe money' as a small 'maintenance fee'; Family "
                  "Savings: 'You can no longer withdraw or lose money from Family Savings'; 'all purchases higher than "
                  "$1000 require BuckMe funds'.",
         "sources": ["https://gamesfuze.com/guides/gta-6-how-to-avoid-losing-money-when-you-die/"], "main": True},
        {"claim": "eGamers (George Tsagkarakis, 19 Nov 2026): 'Money in Family Savings is never lost, and meeting "
                  "savings goals raises your checking limit and unlocks discounts.'",
         "sources": ["https://egamers.io/gta-6-buckme-guide-how-family-savings-checking-limits-and-perks-work/"],
         "main": False},
        {"claim": "TweakTown (Derek Strickland, 31 Aug 2026): 'Making cash isn't optional though--you'll need to make "
                  "enough money to progress the story, Rockstar confirms.'",
         "sources": ["https://www.tweaktown.com/news/113368/gta-6s-illicit-criminal-economy-robberies-and-money-explained-by-rockstar/index.html"],
         "main": True},
    ],
    description="In GTA 6 you lose all the cash you carry when you die. Keep it in BuckMe (ATMs only), Family "
                "Savings (can't be lost) or the floorboard stash in Jason's bedroom.\nSources: GamesFuze, eGamers, "
                "TweakTown.",
    hashtags=["#GTA6", "#GTA6Tips", "#GTA6Money"],
)

S["gta6-lucia-svu"] = dict(
    title="GTA 6's Lucia actress played a boxer on Law & Order",
    thumb_text="LUCIA'S ACTRESS",
    hook_card="SHE PLAYED A BOXER",
    cover_lines=["LUCIA'S ACTRESS", "WAS ON LAW & ORDER?", "HER BIG BREAK"],
    cover_frame={"image": "img2", "zone": "lower"},   # 27 Nov fix: Lucia in boxing gloves (official still), face clear above the logo (10387 put her face under it)
    experiment="E4-lucia",
    beats=[
        ("Lucia's actress played a boxer on Law and Order, years before GTA 6.", "CLIP:extended_look_10132", None,
         "excited"),
        ("Her name is Manni L. Perez. In a twenty-twenty episode of Special Victims Unit, she played Esperanza "
         "Morales.", "OFFICIAL:vi_Lucia_Caminos_09", "MANNI L. PEREZ", None),
        ("Esperanza is a young boxer who ends up facing a murder charge.", "CLIP:extended_look_10387",
         "SVU: A YOUNG BOXER", None),
        ("Perez says of that part: I basically just played myself, but a bit less animated.",
         "OFFICIAL:vi_Lucia_Caminos_10", None, "amused"),
        ("She calls it her big break, and says it won her an Imagen Award for Best Supporting Actress.",
         "OFFICIAL:vi_Lucia_Caminos_02", "IMAGEN AWARD", None),
        ("After that came Chicago P.D., The Blacklist, Blindspot and Jessica Jones.", "OFFICIAL:vi_Lucia_Caminos_03",
         "4 MORE TV SHOWS", None),
        ("And in GTA 6, her Lucia starts out in prison.", "OFFICIAL:vi_Lucia_Caminos_05", None, None),
        ("Now that role has her nominated for Best Performance at The Game Awards.", "OFFICIAL:vi_Lucia_Caminos_14",
         "GAME AWARDS NOMINEE", "excited"),
        ("So: should Lucia's actress win it? Yes or no, pick a side.", "OFFICIAL:vi_Jason_and_Lucia_01", None, None),
    ],
    facts=[
        {"claim": "TVLine (Michael Boyle, 23 Nov 2026), 'GTA 6's Lucia Actress Had A Role On Law & Order: Special "
                  "Victims Unit': Lucia Caminos is played by Manni L. Perez; she starred in the 2020 SVU episode "
                  "'Redemption in Her Corner' as Esperanza Morales, a young boxer who accidentally kills her coach and "
                  "faces murder charges; Perez: 'I basically just played myself, but a bit less animated'; she calls "
                  "the role her 'big break' that 'led me to win an Imagen Award ... for Best Supporting Actress in a "
                  "TV Series' (quoted from the Hollywood Times); later roles in 'Chicago P.D.', 'The Blacklist', "
                  "'Blindspot' and 'Jessica Jones'; her Lucia performance earned 'a nomination for Best Performance at "
                  "The Game Awards 2026'.",
         "sources": ["https://www.tvline.com/2325622/gta-6-lucia-actress-manni-l-perez-law-and-order-special-victims-unit-role/"],
         "main": True},
        {"claim": "Notebookcheck (Darryl Linington, 25 Nov 2026): the game opens with 'Lucia's prison prologue'.",
         "sources": ["https://www.notebookcheck.net/GTA-6-PC-ports-reach-gameplay-despite-Take-Two-s-GitHub-DMCA.1459752.0.html"],
         "main": False},
    ],
    description="Before GTA 6, Lucia's actress Manni L. Perez played a young boxer, Esperanza Morales, in a 2020 "
                "Law & Order: SVU episode - her 'big break'. Now she's nominated for Best Performance at The Game "
                "Awards.\nSources: TVLine, Notebookcheck.",
    hashtags=["#GTA6", "#LuciaCaminos", "#MannILPerez"],
)

S["gta6-cut-tennis"] = dict(
    title="GTA 6 cut tennis, a GTA 5 favourite. Rockstar says why",
    thumb_text="TENNIS WAS CUT",
    hook_card="WHAT ROCKSTAR CUT",
    cover_lines=["GTA 5 HAD TENNIS.", "WHY DID 6 CUT IT?", "ROCKSTAR EXPLAINS"],
    cover_frame={"shot": "extended_look_03869", "f": 0.5, "x": 0.32},   # Jason in a tank top (R3: face)
    experiment="E5-gta5-callback",
    beats=[
        ("GTA 5 had tennis.", "OFFICIAL:vi_Jason_Duval_02", None, "curious"),   # 27 Nov v3: the 03869 crop cut Jason's face off
        ("GTA 6 was going to have it too, until Rockstar cut it.", "CLIP:trailer_2_00188", None, None),
        ("Rob Nelson and Scott Mitchell from Rockstar North told the German magazine PC Games what didn't make it.",
         "CLIP:extended_look_12920", "PC GAMES INTERVIEW", None),
        ("Tennis was planned, but it didn't meet the studio's standards.", "OFFICIAL:v_24ba6644de",
         "CUT: TENNIS", None),
        ("Trips to the cinema and the theatre were cut too. They weren't interactive enough.",
         "CLIP:extended_look_04501", "CUT: CINEMA + THEATRE", None),
        ("So were home decorating and crafting.", "CLIP:extended_look_03826", "CUT: HOME DECORATING", None),
        ("Even crawling got cut.", "CLIP:extended_look_02968", "CUT: CRAWLING", "amused"),
        ("Those didn't fit the story or the gameplay well enough.", "OFFICIAL:vi_Jason_and_Lucia_07", None, None),
        ("But one game made it: mini golf.", "OFFICIAL:vi_Cal_Hampton_01", "KEPT: MINI GOLF", "excited"),
        ("And nothing in the interview says the cut features are coming back in an update.",
         "CLIP:extended_look_07501", None, None),
        ("So: which cut hurts more, tennis or home decorating? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_03",
         None, None),
    ],
    facts=[
        {"claim": "Dexerto (Dylan Horetski, 25 Nov 2026): in an interview with German outlet PC Games, Rockstar North's "
                  "Rob Nelson and design producer Scott Mitchell revealed cut features: tennis, cinema and theatre "
                  "visits, crawling, home decorating and crafting; tennis 'players could participate in throughout GTA "
                  "5'; Rockstar planned to bring it back for GTA 6 but its implementation failed to meet the "
                  "developer's standards; 'Cinema and theater visits were also removed, as Rockstar felt the activities "
                  "were not interactive enough'; mini golf 'made it into the finished game'.",
         "sources": ["https://www.dexerto.com/gta/gta-6-devs-reveal-major-gameplay-features-that-didnt-make-the-final-cut-3431334/"],
         "main": True},
        {"claim": "Rockstar Report (25 Nov 2026): 'a PC Games interview with Rockstar North development lead Rob Nelson "
                  "and design producer Scott Mitchell'; 'Rockstar North planned a full tennis minigame for Grand Theft "
                  "Auto VI, then removed it'; crafting, home furnishing and crawling were discarded when they did not "
                  "fit the story or gameplay well enough; the studio retained minigolf; the interview does not suggest "
                  "the cut features return in an update.",
         "sources": ["https://rockstarreport.com/news/rockstar-explains-gta-6-cut-tennis-cinemas"], "main": True},
    ],
    description="Rockstar North's Rob Nelson and Scott Mitchell told PC Games what GTA 6 cut: tennis (a GTA 5 "
                "activity), cinema and theatre trips, home decorating, crafting and crawling. Mini golf stayed.\n"
                "Sources: Dexerto, Rockstar Report.",
    hashtags=["#GTA6", "#GTA5", "#Rockstar"],
)

S["gta6-black-friday"] = dict(
    title="GTA 6 on Black Friday: where it's actually cheaper",
    thumb_text="BLACK FRIDAY",
    hook_card="NOT ON SALE?",
    cover_lines=["GTA ON SALE FOR", "BLACK FRIDAY?", "WHERE IT'S CHEAPER"],
    cover_frame={"shot": "trailer_1_00625", "f": 0.5, "x": 0.44},   # Lucia with cash in a car (R3: face; money)
    beats=[
        ("It's Black Friday. So is GTA 6 cheaper yet? Here's where to look.", "CLIP:extended_look_07899",
         None, "serious"),
        ("This week, GameRant and GamingHQ found no discount on the UK PlayStation or Xbox stores.",
         "CLIP:extended_look_09166", "NO STORE DISCOUNT", None),
        ("In the US, the normal price is seventy-nine ninety-nine, or ninety-nine ninety-nine for the Ultimate Edition.",
         "OFFICIAL:vi_ULTIMATE_EDITION_02", "$79.99 / $99.99", None),
        ("But in the UK, one shop is cheaper. Here's how to save.", "CLIP:extended_look_10699", None, "excited"),
        ("One: ShopTo sells the Xbox digital code for fifty-five eighty-five, instead of sixty-nine ninety-nine.",
         "CLIP:extended_look_09766", "1. XBOX: £55.85", None),
        ("Two: the Ultimate Edition on Xbox is sixty-nine eighty-five, about twenty-two percent off.",
         "OFFICIAL:vi_ULTIMATE_EDITION_SQUALO_03", "2. ULTIMATE: £69.85", None),
        ("Three: on PlayStation, buy seventy pounds of credit for sixty pounds eighty-five, then use it on the game.",
         "CLIP:extended_look_04835", "3. PS CREDIT: £60.85", None),
        ("Boxed codes are sixty-one eighty-five on both consoles.", "CLIP:extended_look_07238", "BOXED: £61.85", None),
        ("Deals change fast on Black Friday, so check the price before you pay.", "CLIP:extended_look_09432", None,
         None),
        ("So: buy GTA 6 now, or hold out for a real sale? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_14", None,
         None),
    ],
    facts=[
        {"claim": "GameRant (Dominik Bošnjak, 25 Nov 2026): 'Grand Theft Auto 6 is already available at discounts of "
                  "up to 22% as part of some early Black Friday offers'; 'The Standard and Ultimate Editions of GTA 6 "
                  "are regularly priced at $79.99 and $99.99, respectively. Their UK prices are £69.99 ... and "
                  "£89.99'; ShopTo: Standard (Digital) Xbox £55.85 (20%), Ultimate (Digital) Xbox £69.85 (22%), "
                  "Standard boxed code £61.85 on Xbox and PlayStation (12%); 'The retailer is currently offering £70 "
                  "gift cards for £60.85'; 'Neither Sony nor Microsoft is currently offering discounts on the game "
                  "through its respective UK digital storefront.'",
         "sources": ["https://gamerant.com/gta-6-black-friday-sale-deal/"], "main": True},
        {"claim": "GamingHQ (26 Nov 2026), 'GTA 6 Black Friday Deals Slash Prices by Up to 22%': ShopTo Xbox digital "
                  "Standard '£55.85, representing a discount of approximately 20%'; Ultimate '£69.85, offering savings "
                  "of around 22%'; boxed '£61.85 on both consoles'; '£70 worth of PlayStation wallet credit for "
                  "£60.85'; 'the official UK PlayStation and Xbox storefronts have yet to introduce comparable offers'.",
         "sources": ["https://gaminghq.eu/2026/11/26/gta-6-black-friday-deals/"], "main": True},
        {"claim": "Nacionale (16 Nov 2026): no Black Friday price cut announced; GTA VI 'costs $79.99 for the Standard "
                  "Edition and $99.99 for the Ultimate Edition in the US'; Best Buy: 'still $79.99 at checkout'.",
         "sources": ["https://www.nacionale.com/en/articles/will-gta-6-be-on-sale-black-friday-price-79-99-ultimate-edition-deals"],
         "main": False},
    ],
    description="GTA 6 on Black Friday: no discount on the PlayStation or Xbox stores this week ($79.99 / $99.99 in "
                "the US). In the UK, ShopTo had it for £55.85 on Xbox, £69.85 Ultimate, or £60.85 via PS credit. Check "
                "prices before you buy.\nSources: GameRant, GamingHQ, Nacionale.",
    hashtags=["#GTA6", "#BlackFriday", "#GTA6Deals"],
)

S["gta6-niko-cameo"] = dict(
    title="GTA 6 hides a GTA 4 legend near the end. Rockstar explains",
    thumb_text="SPOILER: GTA 4 LEGEND",
    hook_card="SPOILER WARNING",
    cover_lines=["SPOILER: A GTA 4", "LEGEND IS BACK?", "ROCKSTAR EXPLAINS"],
    cover_frame={"shot": "trailer_2_00795", "f": 0.5, "x": 0.31},   # Lucia + Jason with drinks at a bar (R3: faces)
    experiment="E5-gta5-callback",
    beats=[
        ("Spoiler warning: a GTA 4 legend is hiding in GTA 6.", "OFFICIAL:vi_Lucia_Caminos_10", None, "serious"),   # 27 Nov v3: the 00728 crop showed lamps, not faces
        ("It's Niko Bellic, the hero of GTA 4.", "CLIP:trailer_1_00300", "NIKO BELLIC", "excited"),
        ("Near the end, he turns up as a hitman for a Balkan cartel, sent to deal with a character called Giorgio.",
         "CLIP:extended_look_12920", None, None),
        ("Rockstar's Rob Nelson told Kotaku it just grew very organically.", "CLIP:trailer_2_00346",
         "QUOTE: ROCKSTAR", None),
        ("Even Niko's original voice actor came back for it.", "CLIP:extended_look_06719", None, None),
        ("And listen when that mission ends. The jingle is the one from GTA 4.", "CLIP:extended_look_10510",
         "GTA 4'S JINGLE", "amused"),
        ("Nelson called it a late addition. For a long time, it was a normal GTA 6 sound.",
         "CLIP:extended_look_07501", None, None),
        ("So is Niko gone for good? He's still kicking around, Nelson said. He's still in play.",
         "CLIP:extended_look_12327", None, "curious"),
        ("He also confirmed Niko goes back to Liberty City afterwards, but won't say which GTA 4 ending is the real "
         "one.", "CLIP:extended_look_04180", None, None),
        ("Nelson hoped the cameo would stay secret for a bit. Players posted it in under three days.",
         "CLIP:extended_look_12606", "POSTED IN < 3 DAYS", None),
        ("So: should Niko get a bigger part in GTA 6's future? Yes or no, pick a side.",
         "OFFICIAL:vi_Jason_and_Lucia_09", None, None),
    ],
    facts=[
        {"claim": "Kotaku (Zack Zwiezen, 25 Nov 2026), 'GTA 6 Boss Reveals How That Very Surprising Cameo Happened And "
                  "What It Means For The Character' (spoilers): near the end of the main story, Niko Bellic, GTA IV's "
                  "protagonist, appears as a Balkan cartel hitman sent to deal with Giorgio; Rockstar head of production "
                  "Rob Nelson: 'It just grew very organically', the Balkan-cartel storyline started early in "
                  "development; original voice actor returned for the role; the mission-complete jingle after the "
                  "cameo is from GTA IV, which Nelson called a 'late addition': 'For a long time it was like a normal "
                  "[GTA 6] stinger'; on Niko: 'He's still kicking around. He's still in play'; Nelson confirmed Niko "
                  "returns to Liberty City after these events but would not say which GTA IV ending is canon; Nelson "
                  "hoped the cameo 'stays secret for a bit'; many players posted videos of it less than three days "
                  "after launch.",
         "sources": ["https://kotaku.com/gta-6-boss-reveals-how-that-very-surprising-cameo-happened-and-what-it-means-for-the-character-2000758616"],
         "main": True},
    ],
    description="Spoilers: Niko Bellic, GTA 4's hero, appears near the end of GTA 6 as a Balkan cartel hitman. "
                "Rockstar's Rob Nelson told Kotaku how it happened, why the GTA 4 jingle plays, and that Niko is "
                "'still in play'.\nSources: Kotaku.",
    hashtags=["#GTA6", "#GTA4", "#NikoBellic"],
)

S["gta6-pc-port"] = dict(
    title="GTA 6 fan PC ports hit 5 fps. Take-Two shut one down",
    thumb_text="FAN PC PORTS",
    hook_card="NO PC VERSION YET",
    cover_lines=["FANS PUT IT ON PC?", "3,007 COPIES", "SHUT DOWN"],
    cover_frame={"image": "img3", "zone": "lower"},   # 27 Nov fix: hooded Jason close-up (official still; 00882 was a 23 Nov cover)
    beats=[
        ("Fans are trying to put GTA 6 on PC without Rockstar, and Take-Two is shutting them down.",
         "CLIP:extended_look_10081", None, "serious"),
        ("On November twenty-fourth, a takedown notice published by GitHub disabled the most prominent project, "
         "called Leonida.", "CLIP:extended_look_12920", "PROJECT: LEONIDA", None),
        ("It covered the project's whole network: three thousand and seven copies.", "OFFICIAL:vi_Jason_Duval_10",
         "3,007 REPOS DOWN", "surprised"),
        ("The notice argues it's built on stolen files from a leaked Xbox version, and breaks Rockstar's ban on "
         "reverse engineering.", "CLIP:extended_look_08201", None, None),
        ("Discord servers organising the work have gone offline too.", "CLIP:extended_look_02226", None, None),
        ("And here's the catch: the builds barely run.", "CLIP:extended_look_09166", None, "amused"),
        ("The fastest ones reported so far reach three to five frames a second.", "CLIP:extended_look_09766",
         "3-5 FPS", None),
        ("One clip runs Lucia's prison opening at one to three frames a second, on an RTX fifty seventy Ti.",
         "OFFICIAL:vi_Lucia_Caminos_05", "1-3 FPS", None),
        ("And Rockstar still hasn't announced a PC version.", "CLIP:extended_look_15698", None, None),
        ("So: wait for Rockstar's own PC version, or buy a console now? Pick a side.",
         "OFFICIAL:vi_Jason_and_Lucia_13", None, None),
    ],
    facts=[
        {"claim": "Notebookcheck (Darryl Linington, 25 Nov 2026), 'GTA 6 PC ports reach gameplay despite Take-Two's "
                  "GitHub DMCA': 'A DMCA notice published by GitHub on November 24 disabled Leonida, the most prominent "
                  "project working from the Xbox Series build leaked by Cyberleek earlier this month. GitHub says the "
                  "takedown covered the project's full network of 3,007 repositories.' The notice argues 'the project "
                  "is a derivative work built on stolen files and that it violates Rockstar's ban on reverse "
                  "engineering.' 'the fastest builds reported so far only reach 3 to 5 FPS'; one clip shows the "
                  "prologue 'at just 1 to 3 FPS on an RTX 5070 Ti'; builds have 'cleared Lucia's prison prologue'; "
                  "Discord coordination servers have gone offline; 'Rockstar has not announced a PC version.'",
         "sources": ["https://www.notebookcheck.net/GTA-6-PC-ports-reach-gameplay-despite-Take-Two-s-GitHub-DMCA.1459752.0.html"],
         "main": True},
        {"claim": "KitGuru (Matthew Wilson, 26 Nov 2026): 'DMCA notices began targeting GitHub repositories associated "
                  "with the projects'; Discord communities organising reverse-engineering efforts were shut down by "
                  "legal notices from Take-Two's legal team (per PC Gamer); clips show the game running 'at unplayable "
                  "frame rates'.",
         "sources": ["https://www.kitguru.net/gaming/matthew-wilson/rockstar-begins-taking-down-unofficial-gta-6-pc-port-efforts-on-github-and-discord/"],
         "main": False},
    ],
    description="Unofficial GTA 6 PC ports built from a leaked Xbox version: Take-Two's DMCA took down Leonida's 3,007 "
                "GitHub repositories, and the best builds run at 3-5 fps. Rockstar hasn't announced a PC version.\n"
                "Sources: Notebookcheck, KitGuru.",
    hashtags=["#GTA6", "#GTA6PC", "#PCGaming"],
)

S["gta6-ages"] = dict(
    title="GTA 6 fans found Jason and Lucia's ages. Lucia's twist",
    thumb_text="THEIR REAL AGES",
    hook_card="FANS FOUND THEIR IDS",
    cover_lines=["JASON 30, LUCIA 26?", "FANS FOUND THEIR IDS", "AND A BIRTHDAY TWIST"],
    cover_frame={"image": "img5", "zone": "lower"},   # Lucia_Caminos_07: Lucia close-up, face above the logo (27 Nov preview; E6 still cover)
    experiment="E5-older-gta+E6-still-cover",
    beats=[
        ("Fans just found Jason and Lucia's driver's licences in GTA 6.", "CLIP:extended_look_10196", None, "excited"),
        ("And the dates on them are making a lot of people feel old.", "OFFICIAL:vi_Jason_and_Lucia_01", None, "amused"),
        ("Jason was born on May the first, nineteen ninety-six. That makes him thirty.",
         "OFFICIAL:vi_Jason_Duval_02", "JASON: 30", None),
        ("His licence says he's six foot three, and he lives down in Key Lento.", "CLIP:trailer_2_00188",
         "6'3\", KEY LENTO", None),
        ("Lucia is twenty-six. She's a full foot shorter, at five foot three.", "OFFICIAL:vi_Lucia_Caminos_07",
         "LUCIA: 26, 5'3\"", None),
        ("And her licence wasn't issued in Leonida. It was issued in Liberty City, the city from GTA 4.",
         "OFFICIAL:vi_Lucia_Caminos_03", "ISSUED: LIBERTY CITY", "curious"),
        ("Now look at her birthday: November the twentieth, two thousand.", "OFFICIAL:vi_Lucia_Caminos_06",
         "BORN: 20 NOV 2000", None),
        ("GTA 6 came out on November the nineteenth. So Lucia turned twenty-six the very next day.",
         "CLIP:extended_look_12606", "LAUNCH: 19 NOV", "surprised"),
        ("Rockstar hasn't announced any of this. Fans read it off the licences in the game.",
         "OFFICIAL:vi_Jason_and_Lucia_17", None, None),
        ("So: Jason at thirty, Lucia at twenty-six. Who's really in charge? Pick a side.",
         "OFFICIAL:vi_Jason_and_Lucia_14", None, None),
    ],
    facts=[
        {"claim": "UNILAD (Callum Jones, 26 Nov 2026), 'GTA 6 fans have discovered Jason and Lucia's ages': from the "
                  "in-game driver's licenses, Jason Duval was born May 1, 1996, so he is 30, height 6 ft 3 in, resides "
                  "in Key Lento; Lucia Caminos is 26, date of birth November 20, 2000, height 5 ft 3 in, license issued "
                  "in Liberty City. A player discovery; the article does not say Rockstar confirmed the numbers.",
         "sources": ["https://www.unilad.com/technology/gta-6-players-discover-jason-lucia-ages-202979-20261126"],
         "main": True},
        {"claim": "LAFM (27 Nov 2026) and Pulptastic (27 Nov 2026): fans tracked down the in-game driver's licences; Jason "
                  "born 1 May 1996 (30), 6 ft 3 in, Key Lento; Lucia born 20 November 2000 (26), 5 ft 3 in, licence "
                  "issued in Liberty City; a fan post on 23 Nov said Lucia 'celebrated her 26th birthday just 3 days "
                  "ago'. TechWiser: Rockstar hasn't revealed their exact ages officially.",
         "sources": ["https://www.lafm.com.au/trending/gaming/gta-6-fans-just-found-jason-and-lucias-ages-and-now-everyone-feels-ancient/",
                     "https://pulptastic.com/gta-6-fans-have-discovered-jason-and-lucias-ages-and-its-making-them-feel-old/"],
         "main": True},
        {"claim": "Rockstar: GTA 6 releases at 'midnight local time on November 19, 2026, in all regions' (Forbes, 12 Nov "
                  "2026). Liberty City is the setting of Grand Theft Auto IV (Wikipedia).",
         "sources": ["https://www.forbes.com/sites/brianmazique/2026/11/12/gta-6-unlocks-at-midnight-on-november-19-but-millions-of-americans-can-start-playing-the-night-before/",
                     "https://en.wikipedia.org/wiki/Grand_Theft_Auto_IV"], "main": False},
    ],
    description="Fans found Jason and Lucia's in-game driver's licences: Jason, born 1 May 1996, is 30 and 6'3\"; "
                "Lucia, born 20 November 2000, is 26, 5'3\", with a licence from Liberty City. She turned 26 the day "
                "after GTA 6 came out. Rockstar hasn't announced these numbers.\nSources: UNILAD, LAFM, Pulptastic.",
    hashtags=["#GTA6", "#LuciaCaminos", "#JasonDuval"],
)

S["gta6-four-heroes"] = dict(
    title="GTA 6 nearly had four heroes. Rockstar explains why not",
    thumb_text="FOUR HEROES?",
    hook_card="4 HEROES, NOT 2?",
    cover_lines=["4 HEROES INSTEAD", "OF JASON + LUCIA?", "ROCKSTAR EXPLAINS"],
    cover_frame={"image": "img7", "zone": "lower"},   # Jason_Duval_02: Jason close-up (27 Nov preview; E6 still cover)
    experiment="E5-older-gta+E6-still-cover",
    beats=[
        ("Rockstar thought about giving GTA 6 four main characters, not two.", "OFFICIAL:vi_Lucia_Caminos_12", None,
         "curious"),
        ("Remember, GTA 5 let you switch between three: Michael, Franklin and Trevor.", "OFFICIAL:v_c670974867",
         "GTA 5: 3 HEROES", None),
        ("Rockstar North's Rob Nelson told IGN what they asked themselves after GTA 5.", "CLIP:trailer_2_00346",
         None, None),
        ("How do we follow up three characters? Is it four characters now?", "CLIP:extended_look_07446",
         "QUOTE: ROCKSTAR", None),
        ("But, he said, we worried about diluting the amount of player time with each, and therefore player "
         "connection with those characters.", "CLIP:extended_look_07501", "QUOTE: ROCKSTAR", "serious"),
        ("So, in his words, we decided to step in this direction of two characters in a relationship.",
         "OFFICIAL:vi_Jason_and_Lucia_13", "2 HEROES, 1 COUPLE", None),
        ("Then the question became: how do you make players feel like, I love them both?",
         "OFFICIAL:vi_Jason_Duval_02", None, None),
        ("Nelson admits chemistry is a notoriously hard thing to do in any sort of entertainment.",
         "OFFICIAL:vi_Lucia_Caminos_09", None, None),
        ("Either the characters and the actors that embody them have it, or they don't. His verdict? I think "
         "we've got it.", "OFFICIAL:vi_Jason_and_Lucia_09", None, "amused"),
        ("So: two heroes in love, or four to switch between? Which side are you on?",
         "OFFICIAL:vi_Jason_and_Lucia_01", None, None),
    ],
    facts=[
        {"claim": "Dexerto (Dylan Horetski, 27 Aug 2026), from an IGN interview with Rockstar North co-studio head Rob "
                  "Nelson: 'After doing GTA 5, we talked about different ideas of' 'How do we follow up three "
                  "characters? Is it four characters now?' 'But we worried about diluting the amount of player time "
                  "with each and therefore player connection with those characters.' 'So we decided to step in this "
                  "direction of two characters in a relationship.' 'But then the question became: how do you make "
                  "players feel like, 'I love them both?'' 'Chemistry is a notoriously hard thing to do in any sort of "
                  "entertainment.' 'Either the characters and the actors that embody them have it - or they don't.' "
                  "'I think we've got it.' GTA 5 let players switch between Michael, Franklin and Trevor.",
         "sources": ["https://www.dexerto.com/gta/gta-6-almost-had-four-playable-characters-instead-of-just-jason-and-lucia-3403255/"],
         "main": True},
        {"claim": "GamesRadar+ (Ashley Bardhan, 27 Aug 2026) and PC Gamer (29 Aug 2026): Rockstar considered giving "
                  "GTA 6 four protagonists; Nelson to IGN: 'How do we follow up three characters? Is it four characters "
                  "now?'; 'we worried about diluting the amount of player time with each'.",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/rockstar-considered-giving-gta-6-four-protagonists-before-deciding-it-would-suck-we-worried-about-diluting-the-amount-of-player-time-with-each/",
                     "https://www.pcgamer.com/games/grand-theft-auto/rockstar-considered-having-four-protagonists-in-grand-theft-auto-6-but-the-studio-worried-about-diluting-the-amount-of-player-time-with-each-character/"],
         "main": True},
    ],
    description="Rockstar North's Rob Nelson told IGN the team asked 'Is it four characters now?' after GTA 5's three, "
                "but worried about 'diluting the amount of player time with each' - so GTA 6 has two, Jason and Lucia, "
                "in a relationship.\nSources: Dexerto, GamesRadar+, PC Gamer (IGN interview).",
    hashtags=["#GTA6", "#GTA5", "#Rockstar"],
)

S["gta6-snap-gun"] = dict(
    title="GTA 6's snap gun opens locked doors quietly. Get it",
    thumb_text="THE SNAP GUN",
    hook_card="NO MORE KICKING DOORS",
    cover_lines=["OPEN LOCKED DOORS", "WITHOUT THE ALARM?", "THE TOOL YOU NEED"],
    cover_frame={"image": "img3", "zone": "lower"},   # Jason_Duval_08: Jason in a cap with a pistol (27 Nov preview; E6 still cover)
    experiment="E6-still-cover",
    beats=[
        ("Tired of kicking doors open in GTA 6? There's a quieter way.", "CLIP:extended_look_10132", None,
         "curious"),
        ("It's called the snap gun. It makes picking locks faster and quieter.", "CLIP:extended_look_07238",
         "THE SNAP GUN", None),
        ("Here's how to get it. One: play the story through to Chapter 3.", "OFFICIAL:vi_Jason_Duval_08",
         "1. REACH CHAPTER 3", None),
        ("Two: finish the jewelry heist in the mission Dubious Provenance. Yasmani gives you the snap gun.",
         "CLIP:extended_look_07057", "2. DUBIOUS PROVENANCE", None),
        ("Three: equip it, walk up to a locked door, and choose Use snap gun.", "CLIP:extended_look_06860",
         "3. USE SNAP GUN", None),
        ("Then find the sweet spot with the left stick, and press the right trigger until the meter fills.",
         "CLIP:extended_look_02968", "STICK, THEN TRIGGER", None),
        ("Now the catch: the alarm is still active. Kicking open other doors, breaking display cases, or a store "
         "employee can still set it off.", "CLIP:extended_look_09166", "ALARM STILL ON", "serious"),
        ("The pro move: use it on the back door, get to the office, and you can disable the alarm altogether.",
         "CLIP:trailer_2_00996", "BACK DOOR -> OFFICE", "excited"),
        ("So: snap gun and stay quiet, or kick the door in? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_02", None,
         None),
    ],
    facts=[
        {"claim": "PC Gamer (Andrea Shearon, 18 Nov 2026), 'How to get a snap gun in GTA 6': the snap gun is 'a handy "
                  "little device that makes picking locks faster and quieter'; 'You get the snap gun from Yasmani in "
                  "Chapter 3 after completing the jewelry heist in the Dubious Provenance mission.' 'Approach a locked "
                  "door with the tool equipped, and the \"Use snap gun\" option will appear.' 'Use the left analogue "
                  "stick to find the lock's sweet spot, then press the right trigger until the meter fills.' 'While "
                  "the snap gun circumvents alarms, the alarm itself is still active. It may still be set off by "
                  "kicking open other doors, breaking display cases, or by a store employee.' Using it on an "
                  "establishment's back door gives access to the office to 'completely disable the alarm altogether'.",
         "sources": ["https://www.pcgamer.com/games/grand-theft-auto/gta-6-snap-gun/"], "main": True},
    ],
    description="How to get GTA 6's snap gun: reach Chapter 3, finish the jewelry heist in Dubious Provenance and "
                "Yasmani gives it to you. Equip it at a locked door, find the sweet spot with the left stick, then "
                "hold the right trigger. The alarm is still active - use the back door to reach the office and turn "
                "it off.\nSource: PC Gamer.",
    hashtags=["#GTA6", "#GTA6Tips", "#GTAVI"],
)

S["gta6-break-up"] = dict(
    title="GTA 6: can Jason and Lucia break up? Rockstar answers",
    thumb_text="CAN THEY BREAK UP?",
    hook_card="CAN THEY BREAK UP?",
    cover_lines=["CAN JASON AND LUCIA", "BREAK UP?", "ROCKSTAR ANSWERS"],
    cover_frame={"image": "img1", "zone": "lower"},   # Lucia_Caminos_06 (also beat 1): Lucia at a party, face above the logo (27 Nov preview; E6 still cover)
    experiment="E6-still-cover",
    beats=[
        ("Can Jason and Lucia actually break up in GTA 6?", "OFFICIAL:vi_Lucia_Caminos_06", None, "curious"),
        ("Even the gaming press can't agree. One headline says yes. Another says no.",
         "OFFICIAL:vi_Jason_and_Lucia_06", None, "amused"),
        ("Rockstar's Rob Nelson told Edge magazine: we start them wanting to be together.",
         "CLIP:extended_look_07446", "QUOTE: ROCKSTAR", None),
        ("And then: it's yours to keep or yours to lose.", "CLIP:trailer_2_00346", "QUOTE: ROCKSTAR", "serious"),
        ("GamesRadar says if you ignore one too many late-night phone calls from your partner, things may go awry.",
         "CLIP:extended_look_03894", "IGNORE THE CALLS?", None),
        ("But here's the twist. Nelson also told IGN: they will remain partners in crime.",
         "CLIP:launch_trailer_00026", "QUOTE: ROCKSTAR", "excited"),
        ("Whether they're romantically close or not doesn't change that. They will still work together.",
         "OFFICIAL:vi_Jason_and_Lucia_08", None, None),
        ("And whether you've nurtured the relationship or not will definitely have a bearing on how their story "
         "plays out.", "CLIP:extended_look_07899", "IT CHANGES THE STORY", None),
        ("So the romance is yours to keep or lose. But they stay partners in crime.", "CLIP:extended_look_10833",
         None, None),
        ("Would you keep Jason and Lucia together, or let it fall apart? Pick a side.",
         "OFFICIAL:vi_Jason_and_Lucia_13", None, None),
    ],
    facts=[
        {"claim": "GamesRadar+ (Kaan Serin, 1 Nov 2026), 'GTA 6 lets you break up Jason and Lucia if you want': Rockstar "
                  "North's Rob Nelson told Edge Magazine 'We start them wanting to be together' and 'it's yours to keep "
                  "or yours to lose'; the writer: they 'can become a romantic couple and then break up entirely' and "
                  "'ignore one too many late-night phone calls from your partner and things may go awry'.",
         "sources": ["https://gamesradar.com/games/grand-theft-auto/gta-6-lets-you-break-up-jason-and-lucia-if-you-want-and-we-can-thank-red-dead-redemption-2s-arthur-morgan-for-the-choice"],
         "main": True},
        {"claim": "GamesRadar+ (Ashley Bardhan, 27 Aug 2026), 'GTA 6 won't let you break up Lucia and Jason': Nelson to "
                  "IGN: 'They will remain partners in crime,' 'You will always have the benefit of working together and "
                  "having each other's back' 'whether they're romantically close or not doesn't change that. They will "
                  "still work together.' 'Whether you've nurtured the relationship or not will definitely have a "
                  "bearing on how their story plays out.' The writer: 'There's no way for them to break up, Rockstar "
                  "says.' TechRadar (28 Aug 2026), same IGN interview: 'It's not something that we want to foist upon "
                  "players.'",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-6-wont-let-you-break-up-lucia-and-jason-no-matter-how-poorly-you-treat-them-they-will-remain-partners-in-crime/",
                     "https://www.techradar.com/gaming/rockstar-says-if-you-want-gta-6s-romance-between-jason-and-lucia-to-flourish-you-have-to-nurture-it-but-its-completely-optional-its-not-something-that-we-want-to-foist-upon-players"],
         "main": True},
    ],
    description="Can Jason and Lucia break up in GTA 6? Rob Nelson told Edge the romance is 'yours to keep or yours "
                "to lose', and told IGN 'They will remain partners in crime' - and that nurturing the relationship "
                "'will definitely have a bearing on how their story plays out'.\nSources: GamesRadar+, TechRadar.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GTAVI"],
)

S["gta6-patch-fix"] = dict(
    title="GTA 6's first update fixed the cops you couldn't lose",
    thumb_text="THE UPDATE FIXED IT",
    hook_card="COULDN'T LOSE THE COPS?",
    cover_lines=["STUCK WITH COPS", "ON YOUR TAIL?", "THE UPDATE FIXED IT"],
    cover_frame={"image": "img1", "zone": "lower"},   # Jason_Duval_01 (also beat 1): Jason with a pistol under palms, face above the logo (27 Nov preview: 07 put his eyes under the logo; E6 still cover)
    experiment="E6-still-cover",
    beats=[
        ("Couldn't lose the cops in GTA 6?", "OFFICIAL:vi_Jason_Duval_01", None, "curious"),
        ("It wasn't just you. It was a bug.", "CLIP:extended_look_09432", None, "amused"),
        ("On November the twenty-third, Rockstar released an update for PS5 and Xbox.", "CLIP:trailer_2_00452",
         "UPDATE 1.002.002", None),
        ("Its notes list a fix for players being unable to lose their wanted level.", "CLIP:extended_look_09166",
         "FIXED: WANTED LEVEL", None),
        ("It also fixed the game not autosaving correctly.", "CLIP:extended_look_07501", "FIXED: AUTOSAVE", None),
        ("And partners not handing over bags, so you couldn't sell them to fences.", "CLIP:extended_look_09994",
         "FIXED: LOOT BAGS", None),
        ("Plus several crashes, and weather that didn't change for long stretches.", "CLIP:extended_look_07446",
         "FIXED: CRASHES, WEATHER", None),
        ("It even fixed the deadlift bar in the gym.", "CLIP:extended_look_10387", "FIXED: DEADLIFT BAR", "amused"),
        ("It's small: about six hundred megabytes on PS5, and about one point six gigabytes on Xbox.",
         "CLIP:extended_look_09766", "PS5 604MB / XBOX 1.6GB", None),
        ("Some players still report problems, so keep your game updated.", "CLIP:extended_look_10037", None, None),
        ("So: did the cop bug get you, or did it pass you by? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_19",
         None, None),
    ],
    facts=[
        {"claim": "Beebom (Sagnik Adhikary, GTA 6 patch notes tracker, updated 23 Nov 2026): version 01.002.002, "
                  "November 23, 2026, PS5 603.8 MB, Xbox Series X|S 1.6 GB; notes: 'Fixed several issues that caused "
                  "the game to crash', 'Fixed an issue that resulted in the weather not changing for extended periods', "
                  "'Fixed an issue that resulted in the game not autosaving correctly', 'Fixed an issue that resulted "
                  "in the players being unable to lose their Wanted Level', 'Fixed an issue that resulted in the player "
                  "being unable to use the deadlift bar in the Gym', partners 'not handing over bags so that players "
                  "could sell them to fences'.",
         "sources": ["https://beebom.com/gta-6-patch-notes-updates-tracker/"], "main": True},
        {"claim": "Timesaver (updated 26 Nov 2026): 'The latest GTA 6 update is 1.002.002 on PS5 (1.0.2.2 on Xbox), "
                  "released November 23, 2026', with the same fixes, quoted from Rockstar Support's 'Grand Theft Auto "
                  "VI Launch Updates'; PS5 603.8 MB, Xbox about 1.6 GB; players on r/GTA6 still report some problems "
                  "(weather, autosave, a PS5 crash).",
         "sources": ["https://timesaver.gg/blog/gta-6-update-patch-notes"], "main": True},
    ],
    description="GTA 6 update 1.002.002 (23 Nov 2026, PS5 and Xbox) fixed players being unable to lose their Wanted "
                "Level, autosave, partners not handing over bags for fences, crashes, stuck weather and the gym's "
                "deadlift bar. About 604 MB on PS5, 1.6 GB on Xbox.\nSources: Beebom, Timesaver (Rockstar Support notes).",
    hashtags=["#GTA6", "#GTA6Update", "#GTAVI"],
)

S["gta6-lucia-flowers"] = dict(
    title="GTA 6 is making real men buy flowers. Here's why",
    thumb_text="FLOWERS FOR LUCIA",
    hook_card="TRAINING THE MEN?",
    cover_lines=["REAL MEN BUYING", "FLOWERS BECAUSE", "OF LUCIA?"],
    cover_frame={"image": "img5", "zone": "lower"},   # Lucia_Caminos_02: Lucia at a rooftop pool, face above the logo (28 Nov preview)
    open="motion",
    experiment="E7-send-first",
    beats=[
        ("A real husband just bought his wife flowers, because of GTA 6.", "CLIP:extended_look_10196", None,
         "amused"),
        ("Early on, Jason gets little prompts: buy flowers, get groceries, fix up the home.",
         "CLIP:trailer_2_00188", "FLOWERS. GROCERIES.", None),
        ("Lucia's coming home from prison, and each says: Lucia will appreciate this.",
         "CLIP:trailer_2_00631", None, None),
        ("One wife says her husband went out for cat food and came home with flowers and ice cream.",
         "CLIP:extended_look_06535", "FLOWERS + ICE CREAM", None),
        ("His reason? If he gets Lucia flowers, he has to get her some too.", "OFFICIAL:vi_Lucia_Caminos_02",
         None, "laughs softly"),
        ("One reply: they're training the men.", "CLIP:extended_look_03869", "TRAINING THE MEN", None),
        ("Is GTA 6 training the men? Yes or no? Send this to someone who owes you flowers.",
         "OFFICIAL:vi_Jason_and_Lucia_13", None, None),
    ],
    facts=[
        {"claim": "Open Magazine (Mahima Pandey, updated 26 Nov 2026) and Screen Realm (Guillermo Troncoso, 26-27 Nov "
                  "2026): when players control Jason, in-game prompts suggest buying flowers, picking up groceries, "
                  "getting jewellery and home improvements, each with the message 'Lucia will appreciate this.'; early "
                  "in the game Jason prepares the home for Lucia's return from prison.",
         "sources": ["https://openthemagazine.com/lifestyle/gta-6s-lucia-is-making-boyfriends-and-husbands-step-up-meet-the-actor-behind-the-viral-sensation",
                     "https://screenrealm.com/gta-6-lucia-internet-obsession-relationship-memes-grand-theft-auto/"],
         "main": True},
        {"claim": "IBTimes UK (Jim Manzon, 27 Nov 2026): Monroe Cammack shared on Threads that her husband left a gaming "
                  "session to buy cat food and came home with flowers and ice cream, crediting Lucia ('if I have to get "
                  "Lucia flowers' he had to get her flowers too); a reply: 'They're Training the Men'.",
         "sources": ["https://www.ibtimes.co.uk/gta-6-lucia-inspires-flowers-ice-cream-gesture-1835112"], "main": True},
        {"claim": "Newsweek (19 Nov 2026): Mike From PA on X: 'GTA VI might be training men on the skills necessary to be "
                  "a better boyfriend', viewed 1.4 million times.",
         "sources": ["https://newsweek.com/in-gta-6-the-ultimate-male-fantasy-is-being-a-good-boyfriend-12741017"],
         "main": False},
    ],
    description="GTA 6 gives Jason prompts to buy Lucia flowers, groceries and home upgrades - 'Lucia will appreciate "
                "this.' Now a wife on Threads says her husband came home with flowers and ice cream because of it. "
                "One reply: 'They're Training the Men'.\nSources: IBTimes UK, Open Magazine, Screen Realm, Newsweek.",
    hashtags=["#GTA6", "#Lucia", "#GTAVI"],
)

S["gta6-lucia-files-1"] = dict(
    title="GTA 6 Lucia Files #1: Lucia's heist friend Vicki",
    thumb_text="LUCIA FILES #1",
    hook_card="LUCIA FILES #1",
    cover_lines=["LUCIA FILES #1", "HER HEIST FRIEND", "IS A NETFLIX STAR?"],
    cover_frame={"image": "img1", "zone": "lower"},   # Lucia_Caminos_12 (also beat 1): Lucia aiming from a car, face above the logo (28 Nov preview)
    experiment="E8-lucia-files",
    beats=[
        ("Lucia Files, number one: the friend who helps Lucia plan a heist.", "OFFICIAL:vi_Lucia_Caminos_12", None,
         "curious"),
        ("Her name is Vicki, and you meet her in Chapter 2.", "CLIP:extended_look_10132", "CHAPTER 2", None),
        ("She works at Delights, a club in Kelly County, as a bartender and dancer.", "CLIP:extended_look_10510",
         "DELIGHTS, KELLY COUNTY", None),
        ("By the time you meet her, Jason and Lucia are finally back together.", "OFFICIAL:vi_Jason_and_Lucia_14",
         None, None),
        ("But Jason isn't around for Vicki's missions. This part of the story is Lucia's.",
         "OFFICIAL:vi_Lucia_Caminos_08", None, None),
        ("And Vicki helps her plan a heist.", "OFFICIAL:vi_Jason_and_Lucia_15", "A HEIST PLAN", "excited"),
        ("No, you can't romance her, whatever your relationship level. But you can still text or call her.",
         "CLIP:extended_look_03894", "NO ROMANCE", "amused"),
        ("Now the twist. Players say Vicki is played by Taryn Manning.", "CLIP:extended_look_07446",
         "VICKI: TARYN MANNING", "surprised"),
        ("That's Pennsatucky, from the Netflix prison show Orange Is the New Black.", "CLIP:trailer_2_00518",
         "PENNSATUCKY, OITNB", None),
        ("Rockstar hasn't confirmed it. But if it's her, it's her first video game.", "OFFICIAL:vi_Lucia_Caminos_09",
         None, None),
        ("Fitting, because Lucia's own story starts in prison too.", "CLIP:trailer_2_00631", None, None),
        ("Vicki or Jason: who's the better partner for Lucia's heists? Pick a side.",
         "OFFICIAL:vi_Jason_and_Lucia_02", None, None),
    ],
    facts=[
        {"claim": "VGC (Jordan Middler, 19 Nov 2026), 'GTA 6 Vicki: Can you romance Vicki in GTA 6?': Vicki is a "
                  "Chapter 2 side character; 'She works at Delights, the strip club in Kelly County'; when you meet her "
                  "'Lucia and Jason are finally reunited'; 'Jason is not around for the missions with Vicki'; 'No, you "
                  "can't romance Vicki in GTA 6', 'no matter what relationship level you are at'; you can still text or "
                  "phone her.",
         "sources": ["https://www.videogameschronicle.com/guide/gta-6-vicki-can-you-romance-vicki-in-gta-6/"],
         "main": True},
        {"claim": "PlayStation LifeStyle (Rahul Majumdar, 23 Nov 2026): Vicky is 'a bartender and dancer working at "
                  "Delights Cabaret'; players meet her in chapter 2, where she has a supporting role 'to help Lucia plan "
                  "a heist'; not confirmed by Rockstar; 'Players have discovered that Vicky is played by Taryn Manning, who played Pennsatucky in "
                  "Orange Is the New Black'; 'GTA 6 marks her first performance in a video game'. No confirmation from "
                  "Rockstar (based on a Culture Crave post). The Tab (19 Nov) and Maxim (19 Nov, citing Polygon) also "
                  "list 'Vicki: Taryn Manning'. Orange Is the New Black is a Netflix series set in a women's prison.",
         "sources": ["https://www.playstationlifestyle.net/2026/11/23/gta-6-orange-is-the-new-black-star-cabaret-bar",
                     "https://thetab.com/2026/11/19/side-by-side-gta-vis-vibey-voice-actors-and-their-characters-as-thirst-for-mandy-ramps-up",
                     "https://www.maxim.com/entertainment/lucia-caminos-in-grand-theft-auto-vi/"],
         "main": True},
        {"claim": "Notebookcheck (25 Nov 2026): the game opens with 'Lucia's prison prologue'.",
         "sources": ["https://www.notebookcheck.net/GTA-6-PC-ports-reach-gameplay-despite-Take-Two-s-GitHub-DMCA.1459752.0.html"],
         "main": False},
    ],
    description="The Lucia Files #1: Vicki, Lucia's friend from Delights in Kelly County, helps her plan a heist in "
                "Chapter 2 - and you can't romance her. Players say she's played by Taryn Manning, Pennsatucky in "
                "Orange Is the New Black (not confirmed by Rockstar).\nSources: VGC, PlayStation LifeStyle, The Tab, Maxim.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTAVI"],
)

S["gta6-hunting"] = dict(
    title="GTA 6 pays Jason $2,500 for one boar. Here's how",
    thumb_text="$2,500 FOR A BOAR",
    hook_card="ONE BOAR = $2,500?",
    cover_lines=["ONE BOAR = $2,500?", "JASON'S HUNTING JOB", "AND THE CATCH"],
    cover_frame={"image": "img1", "zone": "lower"},   # Jason_Duval_18 (also beat 1): Jason at a fuel pump, face high and lit (28 Nov preview)
    beats=[
        ("One wild boar paid a PC Gamer writer two and a half thousand dollars in GTA 6.",
         "OFFICIAL:vi_Jason_Duval_18", None, "surprised"),
        ("It's a side job for Jason, from a hunter called Bret Vogel, in Lummox County. Here's how to start.",
         "OFFICIAL:vi_Jason_Duval_14", "BRET VOGEL", None),
        ("One: in Chapter 2, after the mission Coffee Break, Bret texts you.", "CLIP:launch_trailer_00119",
         "1. CHAPTER 2", None),
        ("Two: go as Jason, without Lucia, and do his first hunt, Veteran Hunted. You get a rifle, the SM-69.",
         "OFFICIAL:vi_Jason_Duval_17", "2. VETERAN HUNTED", None),
        ("Three: open his Target Decks: fifteen contracts for animals like deer and wild boar.",
         "CLIP:extended_look_04645", "3. 15 TARGET DECKS", None),
        ("Now the catch. Bret only accepts animals in pristine or good condition.", "CLIP:trailer_1_00183",
         "PRISTINE OR GOOD ONLY", "serious"),
        ("A damaged carcass doesn't count. So go for one clean shot, to the head or the heart.",
         "OFFICIAL:vi_Jason_Duval_05", "HEAD OR HEART", None),
        ("The pro move: the small W-22 for small animals. The wrong weapon can ruin them.",
         "CLIP:extended_look_10298", "SMALL GAME: W-22", None),
        ("And bring a pickup to carry them.", "CLIP:trailer_1_00499", None, None),
        ("Big ones, like boars, Bret's team collects for you.", "CLIP:extended_look_04645", None, None),
        ("Hunting or robbing stores: which is the better way to get rich in GTA 6? Pick a side.",
         "OFFICIAL:vi_Jason_and_Lucia_04", None, None),
    ],
    facts=[
        {"claim": "GTABase, 'Bret's Hunting Decks' (Strangers & Freaks): mission giver Bret Vogel, Killtelligence "
                  "Provisions cabin in northern Lummox County; 'Bret Vogel's hunting jobs are exclusive to Jason'; Bret "
                  "invites you to Veteran Hunted some time after the Chapter 2 main mission Coffee Break; go 'as Jason, "
                  "without Lucia'; the tutorial hunt gives the Killtelligence SM-69 rifle; then the Target Decks: '15 "
                  "hunting contracts, each asking for a few specific animals' (deck 1 whitetail deer, deck 2 includes "
                  "Wild Boar); 'Bret only accepts animals in Pristine or Good condition: a damaged carcass doesn't "
                  "count'; 'go for one clean shot to the head or heart'; Wortham W-22 for small animals, 'The wrong "
                  "weapon can ruin a small carcass'; large animals such as bears and boars are collected by 'Bret's "
                  "team'; smaller ones are carried in a vehicle - 'bring a pickup with an open bed'.",
         "sources": ["https://www.gtabase.com/gta-6/strangers/brets-hunting-decks"], "main": True},
        {"claim": "PC Gamer (Christopher Livingston, 18 Nov 2026), 'GTA 6: The fastest ways to make money': hunting for "
                  "Bret in Lummox County from Chapter 2, Jason only; take 'From hundreds to thousands, depending on the "
                  "kill'; 'Bret paid me $2,500' for a wild boar the writer shot. The same guide lists robbing stores "
                  "with back doors at $6,000-$15,000.",
         "sources": ["https://www.pcgamer.com/games/grand-theft-auto/gta-6-how-to-make-money/"], "main": True},
    ],
    description="How to start hunting for Bret Vogel in GTA 6: Chapter 2 after Coffee Break, Veteran Hunted as Jason "
                "(you get the SM-69), then 15 Target Decks. Bret only takes animals in Pristine or Good condition - one "
                "clean shot to the head or heart, the W-22 for small game. PC Gamer's writer got $2,500 for one "
                "boar.\nSources: GTABase, PC Gamer.",
    hashtags=["#GTA6", "#GTA6Tips", "#GTAVI"],
)

S["gta6-tourist-trap"] = dict(
    title="GTA 6 wipes your cash after Chapter 1. Save $5,000",
    thumb_text="SAVE $5,000 FIRST",
    hook_card="MOVE YOUR MONEY",
    cover_lines=["CHAPTER 1 ENDS", "AND YOUR CASH IS GONE?", "SAVE $5,000 FIRST"],
    cover_frame={"image": "img4", "zone": "lower"},   # Jason_Duval_15: Jason lifting a barbell, face high and lit (28 Nov preview)
    open="motion",
    experiment="E7-send-first",
    beats=[
        # 29 Nov: was trailer_2_00188, whose kept piece opened on a porch and a stranger for 2.5 s (E7 needs a face
        # from frame 1); launch_trailer_00119 = Jason face-forward on the phone at a marina (previewed 29 Nov)
        ("Before you finish GTA 6's first chapter, move your money. Here's why.", "CLIP:launch_trailer_00119", None,
         "serious"),
        ("In the mission Tourist Trap, Jason's house in Key Lento burns.", "OFFICIAL:vi_Jason_and_Lucia_08",
         "TOURIST TRAP", None),
        ("You lose your pocket cash, BuckMe balance, the house and the cars there.",
         "CLIP:extended_look_04835", "CASH, HOUSE, CARS: GONE", None),
        ("Jason is hurt too, and his fitness drops.", "OFFICIAL:vi_Jason_Duval_15", None, None),
        ("The fix: in the BuckMe app, pick Buck Yourself.", "CLIP:extended_look_10037", "BUCKME: BUCK YOURSELF",
         "curious"),
        ("Move up to five thousand dollars into Family Savings. That money carries over.",
         "OFFICIAL:vi_Jason_and_Lucia_17", "FAMILY SAVINGS: $5,000", None),
        ("Clothes, tattoos and guns you bought stay with you.", "OFFICIAL:vi_Jason_Duval_17", None, None),
        ("Send this to a friend still in Chapter 1. Did the fire get you? Yes or no?",
         "OFFICIAL:vi_Jason_and_Lucia_01", None, None),
    ],
    facts=[
        {"claim": "GTABase (Adam, 19 Nov 2026), 'How to Keep Your Money Safe in GTA 6': at Tourist Trap you lose pocket "
                  "cash, the BuckMe checking balance, the floorboard stash, the Key Lento house and 'your personal "
                  "vehicles'; 'Jason is also badly hurt' and his fitness drops at the start of Chapter 2; kept: Family "
                  "Savings '(up to $5,000)'; in the BuckMe app, 'Buck Yourself' moves money into Family Savings; "
                  "Tourist Trap is the point of no return.",
         "sources": ["https://www.gtabase.com/gta-6/articles/how-to-keep-your-money-safe-in-gta-6"], "main": True},
        {"claim": "SSBCrack (23 Nov 2026) and MovieWeb (Jake Dee, 22 Nov 2026): Tourist Trap, a mandatory mission at "
                  "the end of Chapter 1, takes place as Jason's house on Key Lento burns; players lose cash, access to "
                  "the BuckMe balance, the house and 'any personal vehicles stored there'; the fire leaves him "
                  "bedridden for two days and his fitness drops; Family Savings takes up to $5,000 and carries over to "
                  "Chapter 2; 'Clothing, tattoos and weapons bought in Chapter 1 carry over'. KeenGamer (23 Nov 2026): "
                  "'Open BuckMe, select Checking Account, then Buck Yourself, and transfer up to the $5,000 cap'; "
                  "Family Savings kept, max $5,000; purchased guns, clothes and tattoos kept.",
         "sources": ["https://news.ssbcrack.com/gta-6s-tourist-trap-mission-wipes-out-cash-cars-and-fitness-heres-how-to-save-5000/",
                     "https://movieweb.com/gta-6-chapter-1-mistake/",
                     "https://www.keengamer.com/articles/guides/gta-6-chapter-2-lost-money-what-carries-over-and-how-to-get-it-back/"],
         "main": True},
    ],
    description="GTA 6's Tourist Trap mission (end of Chapter 1) burns Jason's Key Lento house: you lose pocket cash, "
                "your BuckMe balance, the house and your cars. Before it, open BuckMe -> Buck Yourself and move up to "
                "$5,000 into Family Savings - it carries over. Clothes, tattoos and bought guns stay.\n"
                "Sources: GTABase, SSBCrack, MovieWeb, KeenGamer.",
    hashtags=["#GTA6", "#GTA6Tips", "#GTAVI"],
)

S["gta6-lose-cops"] = dict(
    title="GTA 6 cops remember your car. Here's how to vanish",
    thumb_text="HOW TO VANISH",
    hook_card="THEY REMEMBER YOU",
    cover_lines=["COPS KNOW YOUR FACE,", "CLOTHES AND CAR?", "HOW TO VANISH"],
    cover_frame={"image": "img1", "zone": "lower"},   # Lucia_Caminos_10 (also beat 1): Lucia close-up in a car, neon light (28 Nov preview)
    beats=[
        ("In GTA 6, the cops don't just chase you. They remember you.", "OFFICIAL:vi_Lucia_Caminos_10", None,
         "serious"),
        ("Little icons show what they know: your face, your clothes, your car, and whether you two are together.",
         "CLIP:extended_look_09432", "FACE, CLOTHES, CAR", None),
        ("And the wanted level now goes up to six stars. GTA 5 stopped at five.", "OFFICIAL:vi_Jason_Duval_07",
         "6 STARS (GTA 5: 5)", None),
        ("Here's how to vanish. One: swap cars.", "CLIP:launch_trailer_00263", "1. SWAP CARS", None),
        ("A cop car that doesn't know your new ride rolls right on by.", "CLIP:trailer_2_00452", None, None),
        ("Two: split up. That also lowers what the police think they know.", "CLIP:extended_look_10081",
         "2. SPLIT UP", None),
        ("Three: if they know who you are, but not your car, hold Circle on PlayStation to hide in it.",
         "OFFICIAL:vi_Jason_and_Lucia_06", "3. HOLD CIRCLE: HIDE", "curious"),
        ("The catch: they must not know your car yet.", "OFFICIAL:vi_Lucia_Caminos_07", None, None),
        ("Rockstar's Rob Nelson says: one star is not going to be too difficult to get away from.",
         "CLIP:extended_look_07446", "QUOTE: ROCKSTAR", None),
        ("But at three stars in the city, getting away in a car gets harder, unless it's very fast, or a sports "
         "bike.", "OFFICIAL:vi_Jason_Duval_11", None, None),
        ("So: hide in the car, or floor it on a sports bike? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_09", None,
         None),
    ],
    facts=[
        {"claim": "GamesRadar+ (Dustin Bailey, 27 Aug 2026), 'GTA 6 wanted system goes up to 6 stars and lets police "
                  "track your face, your clothes, and your car': icons show 'their clothes, their faces, their car, and "
                  "the fact that they're together'; 'the wanted level can go up to six stars - GTA 5 had previously "
                  "been capped at five stars'; swapping vehicles removes the car icon and a cop car that 'doesn't "
                  "recognize the new vehicle' will 'roll right on by'; 'You could split up, and that will also help "
                  "lower the police's perception of you'; Rob Nelson (Rockstar North, to IGN): 'One star is not going "
                  "to be too difficult to get away from'; 'If you get three stars in the city, it can sometimes be "
                  "challenging to get away in a vehicle, unless it's a very fast vehicle or a sports bike'.",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-6-wanted-system-goes-up-to-6-stars-and-lets-police-track-your-face-your-clothes-and-your-car/"],
         "main": True},
        {"claim": "Push Square (Sammy Barker, 25 Nov 2026), 'GTA 6: Secret Controls the Game Doesn't Tell You' (Default "
                  "control scheme): when police know your identity but not your car, 'hold Circle to hide from any "
                  "pursuing police'.",
         "sources": ["https://www.pushsquare.com/guides/gta-6-secret-controls-the-game-doesnt-tell-you"], "main": True},
    ],
    description="GTA 6's police remember your face, clothes and car, and the wanted level goes up to six stars. Swap "
                "cars, split up, and - if they know you but not your car - hold Circle (PS5, default controls) to hide "
                "in it.\nSources: GamesRadar+ (Rockstar's Rob Nelson to IGN), Push Square.",
    hashtags=["#GTA6", "#GTA6Tips", "#GTAVI"],
)

S["gta6-lucia-files-2"] = dict(
    title="GTA 6 Lucia Files #2: the Lucia scene you can miss",
    thumb_text="LUCIA FILES #2",
    hook_card="LUCIA FILES #2",
    cover_lines=["LUCIA FILES #2", "A LUCIA SCENE YOU", "CAN MISS FOREVER?"],
    cover_frame={"image": "img1", "zone": "lower"},   # 30 Nov fix: Lucia_Caminos_09 (beat 1, bright, face high); 00065 at f 0.5 was a dark backlit profile
    experiment="E8-lucia-files",
    beats=[
        ("Lucia Files, number two: a Lucia moment you can miss forever.", "OFFICIAL:vi_Lucia_Caminos_09", None,
         "curious"),
        ("It's in Chapter 1, at Jason's house in Key Lento.", "OFFICIAL:vi_Leonida_Keys_01", "CHAPTER 1, KEY LENTO",
         None),
        ("After the mission Down to Earth, go back to the house in the morning.", "OFFICIAL:vi_Leonida_Keys_03",
         "1. AFTER DOWN TO EARTH", None),
        ("Find Lucia in the kitchen and talk to her.", "CLIP:extended_look_03869", "2. TALK TO LUCIA", None),
        ("Wait until she says she's going to meditate.", "CLIP:extended_look_10196", None, None),
        ("Follow her to the balcony with the workout gear, and accept.", "CLIP:extended_look_10387",
         "3. BALCONY: ACCEPT", None),
        ("Then Lucia guides Jason through a meditation session.", "OFFICIAL:vi_Jason_and_Lucia_13", None, "softly"),
        ("Now the catch. Once you're in Chapter 2, it's gone for good.", "OFFICIAL:vi_Lucia_Caminos_08",
         "GONE IN CHAPTER 2", "serious"),
        ("And at launch, GTA 6 has no mission replay, so you can't go back for it.",
         "OFFICIAL:vi_Jason_and_Lucia_08", None, None),
        ("Why bother? Meditations count toward one hundred percent. You need fifteen of the eighteen.",
         "OFFICIAL:vi_Lucia_Caminos_03", "15 OF 18 FOR 100%", None),
        ("Whether this one counts for the trophy isn't confirmed yet. So just do it.",
         "OFFICIAL:vi_Lucia_Caminos_02", None, None),
        ("Calm Lucia on the balcony, or Lucia with a bandana robbing a store: which is the real Lucia? Pick a side.",
         "CLIP:extended_look_07171", None, None),   # 30 Nov fix: _15 is an "avoid" still and showed masked Jason
    ],
    facts=[
        {"claim": "GameRiv (Ali Ahmed Akib, 18 Nov 2026), 'GTA 6: Don't Miss This Secret Lucia Activity in Chapter 1': "
                  "the meditation is at Jason's house in Key Lento in Chapter 1; it can appear in the morning after the "
                  "main mission 'Down to Earth'; return to Jason's house, find Lucia in the kitchen, talk to her and "
                  "wait for her to say she's going to meditate, follow her to the balcony with the workout equipment, "
                  "look at her (L2/LT) and select 'Accept'; Lucia then guides Jason through a meditation session; it "
                  "is exclusive to Chapter 1 and 'becomes permanently unavailable after Chapter 1'; 18 meditation "
                  "activities, the 100% checklist needs 15 of 18; whether it counts for the Positive Mental Attitude "
                  "trophy is unconfirmed; GTA 6 has no traditional mission replay system.",
         "sources": ["https://gameriv.com/gta-6-dont-miss-this-secret-lucia-activity-in-chapter-1/"], "main": True},
        {"claim": "FinalBoss (19-20 Nov 2026), GTA 6 missables guide: GTA 6 has no mission replay at launch; Lucia's "
                  "balcony meditation: after Down to Earth, check Jason's house in morning free roam, follow Lucia to "
                  "the balcony by the workout equipment, face her and accept; 15 meditation credits are needed for 100%.",
         "sources": ["https://finalboss.io/gta-6-missables"], "main": True},
    ],
    description="The Lucia Files #2: after Down to Earth, find Lucia in the kitchen at Jason's Key Lento house in the "
                "morning, follow her to the balcony and accept - she guides Jason through a meditation. It's Chapter 1 "
                "only, and there's no mission replay at launch. 100% needs 15 of 18 meditations.\n"
                "Sources: GameRiv, FinalBoss.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTAVI"],
)

S["gta6-michael-boat"] = dict(
    title="GTA 6 hides Michael's boat from GTA 5 at Jason's house",
    thumb_text="MICHAEL'S BOAT",
    hook_card="MICHAEL'S BOAT?",
    cover_lines=["MICHAEL'S STOLEN", "BOAT FROM GTA 5", "IS IN JASON'S YARD?"],
    cover_frame={"shot": "trailer_2_00631", "f": 0.5, "x": 0.43},   # Lucia in the prison yard (faces list; last cover 23 Nov)
    experiment="R9-older-gta",
    beats=[
        ("Jason's yard in GTA 6 hides a boat stolen in GTA 5.", "CLIP:extended_look_10330", None, "curious"),
        ("It's parked by his stilt house in Key Lento, from the start of the game.", "OFFICIAL:vi_Leonida_Keys_01",
         "KEY LENTO", None),
        ("It's a Marquis, the same model of boat Michael owned in GTA 5.", "OFFICIAL:v_9ca23774eb",
         "SAME BOAT AS MICHAEL'S", None),
        ("Here's the proof. In Chapter 1, walk up to it and look at the GPS on the dashboard.",
         "OFFICIAL:vi_Jason_and_Lucia_17", "CHECK THE GPS", None),
        ("It doesn't show Leonida. It shows the map of Los Santos.", "OFFICIAL:v_3360902d78", "MAP: LOS SANTOS",
         "surprised"),
        ("Remember the GTA 5 mission Father/Son? Michael's son Jimmy tries to sell that boat.",
         "OFFICIAL:v_24ba6644de", "GTA 5: FATHER/SON", None),
        ("The buyers tow it away, and Michael and Franklin chase it down the highway.", "OFFICIAL:v_9ca23774eb",
         None, None),
        ("After that, it's gone for good. Now we know where it ended up.", "CLIP:launch_trailer_00026", None, None),
        ("Fans spotted it in the second trailer, and Michael's actor, Ned Luke, joked: I'm coming, Jason, for my boat.",
         "OFFICIAL:v_07edb091bb", "QUOTE: NED LUKE", "amused"),
        ("One tip: don't mix it up with the fishing boat at the dock. Jason uses that one for early jobs.",
         "OFFICIAL:vi_Jason_Duval_03", "NOT THE FISHING BOAT", None),
        ("So should Jason keep Michael's boat, or give it back? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_01",
         None, None),
    ],
    facts=[
        {"claim": "GameRant (Sarah Fields, 20 Nov 2026): outside Jason's safe house at the start of the game is a "
                  "Marquis, the same model Michael De Santa owned in GTA 5; the boat's GPS shows the map of Los Santos, "
                  "not Leonida; Michael loses the boat early in GTA 5 when his son tries to sell it and it is stolen; "
                  "it was briefly seen in GTA 6 trailers.",
         "sources": ["https://gamerant.com/grand-theft-auto-6-gta-5-easter-egg-michael-boat/"], "main": True},
        {"claim": "KeenGamer, '11 Biggest GTA Series Easter Eggs in GTA 6': the Marquis is parked beside Jason's stilt "
                  "house in Key Lento; its dashboard GPS shows Los Santos; in GTA 5's 'Father/Son' Jimmy tries to sell "
                  "it, buyers take it on a trailer and Michael and Franklin chase it down the highway; it is gone for "
                  "good; walk up to it during Chapter 1 and check the GPS; do not confuse it with the fishing boat tied "
                  "to the dock, which Jason uses for early jobs; Ned Luke replied on X: 'I'm coming Jason... for my boat.'",
         "sources": ["https://www.keengamer.com/articles/guides/11-biggest-gta-series-easter-eggs-in-gta-6-from-michaels-boat-to-vice-city/"],
         "main": True},
        {"claim": "Sportskeeda and Dexerto: fans spotted the boat outside Jason's house in GTA 6's second trailer; Ned "
                  "Luke (Michael's actor) replied 'I'm coming Jason...For my boat', which the outlets call a joke.",
         "sources": ["https://www.sportskeeda.com/gta/he-s-coming-boat-gta-6-fans-speculate-gta-5-s-michael-return-in-vice-city",
                     "https://jamtest.dexerto.com/gta/gta-6-fans-discover-michael-connection-in-trailer-the-voice-actor-is-on-board-3193455"],
         "main": False},
    ],
    description="The boat by Jason's stilt house in Key Lento is a Marquis - Michael's boat from GTA 5. Check its GPS "
                "in Chapter 1: it shows Los Santos. In GTA 5's Father/Son, Jimmy tried to sell it and it was towed "
                "away. Ned Luke joked on X: 'I'm coming Jason... for my boat.'\nSources: GameRant, KeenGamer, "
                "Sportskeeda, Dexerto.",
    hashtags=["#GTA6", "#GTA5", "#GTAVI"],
)

S["gta6-sheriff-truck"] = dict(
    title="GTA 6 lets you keep a sheriff's truck. Here's how",
    thumb_text="KEEP A SHERIFF TRUCK",
    hook_card="SHERIFF TRUCK",
    cover_lines=["OWN A SHERIFF'S", "TRUCK WITH SIRENS?", "THE ONE CATCH"],
    cover_frame={"image": "img4", "zone": "lower"},   # vi_Jason_Duval_19: Jason driving at night, face high (29 Nov preview)
    open="motion",
    experiment="E7-send-first",
    beats=[
        ("You can own a sheriff's truck in GTA 6, sirens and all.", "CLIP:extended_look_10132", None, "excited"),
        ("In Mariana County, a construction Bison sometimes spawns as a Sheriff version.", "CLIP:trailer_2_00136",
         "SHERIFF BISON", None),
        ("The game counts it as a normal truck, so register it at a vehicle shop.", "CLIP:extended_look_09432",
         "1. REGISTER IT", None),
        ("Not there? Split Jason and Lucia far apart, then switch to reroll it.", "OFFICIAL:vi_Jason_Duval_19",
         "2. SWITCH TO REROLL", None),
        ("It keeps its livery and working sirens.", "CLIP:trailer_2_00452", "SIRENS WORK", None),
        ("The catch: never respray it. That look is gone for good.", "OFFICIAL:vi_Jason_Duval_07", "NEVER RESPRAY",
         "serious"),
        ("And traffic won't pull over for you.", "CLIP:trailer_2_00346", None, None),   # 30 Nov fix: 04835 = a man at a garage
        ("Sheriff truck or supercar: which would you drive? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_09", None,
         None),
    ],
    facts=[
        {"claim": "ComicBook.com (Darrus Myles Jr., 28 Nov 2026), 'GTA 6 Secret Lets You Own a Police Car', from a "
                  "post by Reddit user u/Fireboy759: in Mariana County a Construction Bison can sometimes spawn as a "
                  "Sheriff-equipped version; the game treats it as an ordinary Bison, so it can be taken to a vehicle "
                  "shop and registered as the player's own; it keeps its Sheriff livery and working sirens; switching "
                  "between Jason and Lucia rerolls the spawn if the two are separated and far enough apart; respraying "
                  "removes the livery and the game warns it cannot be bought again; the sirens do not make other "
                  "vehicles pull over.",
         "sources": ["https://comicbook.com/gaming/news/gta-6-secret-lets-you-own-a-police-car/"], "main": True},
        {"claim": "GTABase lists the Bravado Bison 1800 Police (class Emergency), a variant of the standard Bison 1800.",
         "sources": ["https://www.gtabase.com/vehicles/gta-6/bison-1800-police"], "main": False},
    ],
    description="In Mariana County a construction Bison sometimes spawns as a Sheriff version. The game counts it as a "
                "normal Bison, so you can register it at a vehicle shop and keep the livery and sirens. Not spawning? "
                "Split Jason and Lucia far apart and switch to reroll. Never respray it - the look can't be bought "
                "back.\nSources: ComicBook.com (via Reddit u/Fireboy759), GTABase.",
    hashtags=["#GTA6", "#GTA6Tips", "#GTAVI"],
)

S["gta6-love-meter"] = dict(
    title="GTA 6 punishes you for leaving your partner alone",
    thumb_text="LOVE METER DROPS",
    hook_card="TOO CLINGY?",
    cover_lines=["ONE DAY APART", "AND LUCIA COOLS OFF?", "IS THE GAME CLINGY?"],
    cover_frame={"shot": "trailer_1_00728", "f": 0.5, "x": 0.3},   # Lucia leaning over Jason (faces list; last cover 22 Nov)
    open="motion",
    experiment="E7-send-first",
    beats=[
        ("Players say one day apart from your partner costs you in GTA 6.", "CLIP:trailer_1_00728", None,
         "surprised"),
        ("Jason and Lucia have four levels, from Hot Together down to Running on Empty.",
         "OFFICIAL:vi_Jason_and_Lucia_06", "4 LEVELS", None),
        ("Time apart and ignoring their calls make it drop.", "CLIP:extended_look_02226", None, None),
        ("One player was apart for less than a day and lost a level.", "OFFICIAL:vi_Lucia_Caminos_04", None, None),
        ("And it matters: some story paths need the top two levels.", "OFFICIAL:vi_Jason_and_Lucia_14",
         "TOP 2 LEVELS", "serious"),
        ("The fix: check in on the phone, and do crimes together.", "OFFICIAL:vi_Jason_and_Lucia_02",
         "CALL + ROB TOGETHER", None),
        ("Is GTA 6 too clingy, or is that just a real relationship? Pick a side, and send this to your partner.",
         "OFFICIAL:vi_Jason_and_Lucia_07", None, None),
    ],
    facts=[
        {"claim": "VIP Game News (Leon Green, 27 Nov 2026): four relationship levels - 4/4 Hot Together, 3/4 Crazy in "
                  "Love, 2/4 Not So Hot, 1/4 Running on Empty; the meter falls through extended time apart, ignoring "
                  "communication and abandoning a partner during shared travel; a 24 Nov r/GTA6 thread describes losing "
                  "a level after less than a full in-game day apart; the exact decay window is not established; it "
                  "rises through time together, robberies as a pair, and answering calls or messages.",
         "sources": ["https://vipgamenews.com/gta-6-jason-lucia-relationship-decay"], "main": True},
        {"claim": "GameRant (Daniel Morris, 24 Nov 2026): a Reddit thread says the relationship drops too fast when "
                  "playing solo (about one in-game day apart); certain story paths need the couple at 'Crazy in Love' "
                  "or 'Hot Together'; to recover, hang out and commit crimes together; checking in with the other "
                  "partner via the in-game phone helps.",
         "sources": ["https://gamerant.com/gta-6-jason-lucia-relationship-deterioration-quickly/"], "main": True},
    ],
    description="Jason and Lucia's relationship has four levels, from Hot Together to Running on Empty. Players report "
                "losing a level after less than an in-game day apart, and some story paths need the top two levels. "
                "The fix: check in on the phone and do crimes together.\nSources: GameRant, VIP Game News.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GTAVI"],
)

S["gta6-skunk-ape"] = dict(
    title="GTA 6 has a Bigfoot hunter. Here's what he finds",
    thumb_text="GTA 6'S BIGFOOT",
    hook_card="BIGFOOT IN GTA 6?",
    cover_lines=["BIGFOOT IN LEONIDA?", "A HUNTER TRACKS IT", "AT NIGHT. THEN THIS"],
    cover_frame={"image": "img1", "zone": "lower"},   # vi_Jason_Duval_05: Jason aiming a rifle at night, face high (29 Nov preview)
    experiment="R9-older-gta",
    beats=[
        ("GTA 6 has its own Bigfoot, and one man is obsessed with catching it.", "OFFICIAL:vi_Jason_Duval_05", None,
         "curious"),
        ("The game calls it a Skunk Ape, named Mister Mangrove.", "CLIP:trailer_1_00183",
         "MR. MANGROVE", None),
        ("One writer heard a screech in the wetlands south of Hamlet, then saw it run, leaving a stench behind.",
         "OFFICIAL:vi_Grassrivers_08", "SOUTH OF HAMLET", None),
        ("The hunt starts with a flyer, like the one at Skeeter's bar in Hamlet.", "OFFICIAL:vi_Grassrivers_01",
         "SKEETER'S BAR", None),
        ("It's from Kirk, a Skunk Ape hunter. Call him, and he'll only meet you at night.",
         "OFFICIAL:vi_Grassrivers_02", "KIRK: NIGHT ONLY", None),
        ("He tracks it with a drone, out in the swamps of Mariana County.", "OFFICIAL:vi_Grassrivers_03", None, None),
        ("You find where it feeds, and claw marks on a tree.", "OFFICIAL:vi_Grassrivers_05", None, None),
        ("Then you chase it. But you can't catch Mister Mangrove.", "OFFICIAL:vi_Grassrivers_04", None, "excited"),
        ("At the edge of the woods, there's an effigy carved into a tree. Kirk thinks it's a warning to scare him off.",
         "OFFICIAL:vi_Grassrivers_06", None, None),   # 30 Nov: the still is a hunter, not the effigy
        ("And then something charges you. Not Bigfoot. A huge wild boar.", "CLIP:extended_look_04646",
         None, "laughs softly"),   # 30 Nov: the shot ends on an elk, so no "boar" label
        ("KeenGamer calls the Skunk Ape a nod to San Andreas.", "OFFICIAL:v_3360902d78", None, None),
        ("So is Mister Mangrove real, or is Kirk losing it? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_01", None,
         None),
    ],
    facts=[
        {"claim": "GTABase, 'Skunk Apeology 101 (Search Skunk Ape)': a Strangers & Freaks side mission given by Kirk; "
                  "read one of Kirk's Skunk Ape flyers (one at Skeeter's bar in Hamlet), which adds him to your phone, "
                  "and call him; the mission can only be played at night; marker in the swamps of Mariana County; Kirk "
                  "hunts the 'Skunk Ape, or Mr. Mangrove' with a drone; check the feeding site and claw marks on a tree; "
                  "you can't catch Mr. Mangrove; at the edge of the woods inspect an effigy carved on a tree; Kirk "
                  "thinks Mr. Mangrove left it to scare him off; a huge wild boar appears and rams you.",
         "sources": ["https://www.gtabase.com/gta-6/strangers/search-for-the-skunk-ape"], "main": True},
        {"claim": "Esports.gg (Matt Pryor): GTA 6 has a skunk ape named Mr. Mangrove, 'sort of' a Bigfoot; in the "
                  "wetlands south of Hamlet the writer heard a screech and saw the creature, with a stench trailing "
                  "behind it; it fled; Kirk offers a quest to search for tree effigies.",
         "sources": ["https://esports.gg/guides/grand-theft-auto-6/bigfoot-in-gta-6/"], "main": True},
        {"claim": "KeenGamer, '11 Biggest GTA Series Easter Eggs in GTA 6', lists 'Skunk Ape (Bigfoot)' as a San "
                  "Andreas reference, near Cottonmouth Lake, with a side quest from Kirk, a Skunk Ape hunter.",
         "sources": ["https://www.keengamer.com/articles/guides/11-biggest-gta-series-easter-eggs-in-gta-6-from-michaels-boat-to-vice-city/"],
         "main": False},
    ],
    description="GTA 6's Bigfoot is a Skunk Ape called Mr. Mangrove. Find Kirk's flyer (one is at Skeeter's bar in "
                "Hamlet), call him and hunt it at night in the Mariana County swamps: a feeding site, claw marks, a "
                "carved tree effigy - and a huge wild boar. KeenGamer calls it a nod to San Andreas.\n"
                "Sources: GTABase, Esports.gg, KeenGamer.",
    hashtags=["#GTA6", "#GTAVI", "#Bigfoot"],
)

# ---- 1 Dec 2026 batch (written 30 Nov; first long-form cuts: lucia-files-3 + lucia-fear from "Who Is Lucia?") ----
S["gta6-lucia-files-3"] = dict(
    title="GTA 6 Starts With Lucia in PRISON. Here's What She Did",
    thumb_text="LUCIA FILES #3",
    hook_card="LUCIA FILES #3",
    cover_lines=["LOCKED UP", "ON DAY ONE.", "WHAT DID SHE DO?"],
    cover_frame={"image": "img1", "zone": "lower"},   # Lucia_Caminos_05 (beat 1): Lucia in prison orange, face lit and high (30 Nov preview)
    experiment="E8-lucia-files+cut",
    beats=[
        ("Lucia Files, number three: GTA 6 starts with Lucia locked up. So what did she do?",
         "OFFICIAL:vi_Lucia_Caminos_05", None, "curious"),
        ("The game opens with her prison prologue, in the Leonida Penitentiary.", "CLIP:trailer_2_00498",
         "LEONIDA PENITENTIARY", None),
        ("Rockstar keeps the reason short. Fighting for her family landed her there.", "CLIP:trailer_1_00065",
         "FOR HER FAMILY", "serious"),
        ("And it fits: her father taught her to fight as soon as she could walk.",
         "CLIP:extended_look_10387", None, None),
        ("So how did she get out? Rockstar's answer is two words: sheer luck.", "OFFICIAL:vi_Lucia_Caminos_08",
         "SHEER LUCK", None),
        ("Outside, Jason gets his house ready for her: groceries, repairs, flowers.", "CLIP:trailer_2_00188",
         "JASON PREPS THE HOUSE", None),
        ("Then he waits for her call, and picks her up from prison himself.", "OFFICIAL:vi_Jason_Duval_02", None, None),
        ("And her promise to herself? Only smart moves from here.", "OFFICIAL:vi_Lucia_Caminos_03",
         "ONLY SMART MOVES", "amused"),
        ("But Rockstar's own footage shows her robbing a store in a red bandana.", "CLIP:extended_look_07171", None,
         None),
        ("Her whole story is in our long video on the channel, Who Is Lucia?", "OFFICIAL:vi_Jason_and_Lucia_03",
         None, None),
        ("So is Lucia fighting for her family, or is that just a good excuse? Pick a side.",
         "OFFICIAL:vi_Lucia_Caminos_09", None, None),
    ],
    facts=[
        {"claim": "Rockstar's character descriptions (via GTA BOOM): 'Lucia's father taught her to fight as soon as "
                  "she could walk.' She was incarcerated at the Leonida Penitentiary for a crime connected to "
                  "'fighting for her family'; Rockstar describes her release as 'sheer luck'; her line: 'only smart "
                  "moves from here'. In the trailers she robs a convenience store in a red bandana mask.",
         "sources": ["https://www.gtaboom.com/everything-confirmed-about-jason-and-lucia-in-gta-6-cc2c"], "main": True},
        {"claim": "Notebookcheck (25 Nov 2026): the game opens with 'Lucia's prison prologue'.",
         "sources": ["https://www.notebookcheck.net/GTA-6-PC-ports-reach-gameplay-despite-Take-Two-s-GitHub-DMCA.1459752.0.html"],
         "main": True},
        {"claim": "IBTimes UK (Seneca Cabrera, 23 Nov 2026): optional tasks in the opening chapter while Jason prepares "
                  "for Lucia's return from prison include flowers, groceries and repairs (steps, roof, railing, a "
                  "wall); once the errands are done, Jason waits for Lucia's call before collecting her from prison.",
         "sources": ["https://www.ibtimes.co.uk/gta-6-viral-video-jason-lucia-relationship-tasks-1833967"], "main": True},
        {"claim": "Our long video 'Who Is Lucia? The Full Story of GTA 6's Real Main Character' (public 29 Nov 2026) "
                  "tells the full story.",
         "sources": ["https://youtu.be/ozF6h3E9sKA"], "main": False},
    ],
    description="The Lucia Files #3: GTA 6 opens with Lucia's prison prologue. Rockstar's bio says fighting for her "
                "family put her in the Leonida Penitentiary and sheer luck got her out - now it's only smart moves. "
                "Jason gets the house ready and picks her up himself. Full story: our long video Who Is Lucia? "
                "(https://youtu.be/ozF6h3E9sKA)\nSources: Rockstar Games character text via GTA BOOM, Notebookcheck, "
                "IBTimes UK.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTAVI"],
)

S["gta6-lucia-fear"] = dict(
    title="Lucia's Actress Had ONE Fear. Did GTA 6 Make It Real?",
    thumb_text="LUCIA'S BIGGEST FEAR",
    hook_card="HER BIGGEST FEAR",
    cover_lines=["HER BIGGEST FEAR:", "SAVED BY A MAN", "DID GTA 6 DO IT?"],
    cover_frame={"shot": "trailer_2_00882", "f": 0.5, "x": 0.39},   # Lucia in the kitchen (faces list; last cover 23 Nov; Lucia_14 previewed 30 Nov: hair hides her face)
    open="motion",
    experiment="E7-send-first+cut",
    beats=[
        ("Lucia's actress once said her biggest fear was playing a woman who needs to be saved by a man.",
         "CLIP:extended_look_10196", None, "curious"),
        ("That's Manni L. Perez, back in 2018.", "CLIP:extended_look_10132",
         "MANNI L. PEREZ, 2018", None),
        ("Now Lucia: her father taught her to fight as soon as she could walk.", "CLIP:extended_look_10387",
         None, None),
        ("And Perez trains in Muay Thai, jiu-jitsu and MMA.",
         "OFFICIAL:vi_Lucia_Caminos_03", "MUAY THAI, BJJ, MMA", None),
        ("But it's Jason who picks her up from prison.",
         "OFFICIAL:vi_Jason_and_Lucia_09", None, None),
        ("Her full story is on our channel: Who Is Lucia?", "OFFICIAL:vi_Jason_and_Lucia_03", None, None),
        ("So does Lucia need Jason, or does Jason need Lucia? Pick a side, and send this to someone who'll argue.",
         "OFFICIAL:vi_Jason_and_Lucia_07", None, None),
    ],
    facts=[
        {"claim": "Yahoo (19 Nov 2026): Lucia's voice actor is Manni Perez; in a 2018 Paz Magazine interview she said "
                  "'my biggest fear is to play a woman that needs to be saved by a man'.",
         "sources": ["https://www.yahoo.com/entertainment/celebrity/article/the-gta-6-voice-actor-for-lucia-has-finally-been-revealed-what-to-know-about-manni-perez-161144388.html"],
         "main": True},
        {"claim": "LADbible (19 Nov 2026): Lucia is played by Manni L Perez, who trains Muay Thai, Brazilian jiu-jitsu "
                  "and MMA.",
         "sources": ["https://www.ladbible.com/entertainment/gaming/gta-6-jason-lucia-manni-perez-dylan-rourke-484374-20261119"],
         "main": True},
        {"claim": "Rockstar's character text (via GTA BOOM): 'Lucia's father taught her to fight as soon as she could "
                  "walk.' IBTimes UK (23 Nov 2026): Jason waits for Lucia's call before collecting her from prison. "
                  "Rob Nelson (Rockstar North) to IGN: Rockstar built the game on two characters in a relationship.",
         "sources": ["https://www.gtaboom.com/everything-confirmed-about-jason-and-lucia-in-gta-6-cc2c",
                     "https://www.ibtimes.co.uk/gta-6-viral-video-jason-lucia-relationship-tasks-1833967",
                     "https://www.dexerto.com/gta/gta-6-almost-had-four-playable-characters-instead-of-just-jason-and-lucia-3403255/"],
         "main": True},
        {"claim": "Our long video 'Who Is Lucia?' (public 29 Nov 2026).", "sources": ["https://youtu.be/ozF6h3E9sKA"],
         "main": False},
    ],
    description="In 2018, Manni L. Perez - now the voice and face of Lucia - said her biggest fear was playing a woman "
                "who needs to be saved by a man. She trains Muay Thai, BJJ and MMA, and Rockstar's Lucia was taught to "
                "fight as soon as she could walk. Full story: our long video Who Is Lucia? "
                "(https://youtu.be/ozF6h3E9sKA)\nSources: Yahoo (Paz Magazine 2018 quote), LADbible, GTA BOOM, "
                "IBTimes UK, Dexerto.",
    hashtags=["#GTA6", "#LuciaCaminos", "#ManniPerez"],
)

S["gta6-ufo-trophy"] = dict(
    title="A UFO ABDUCTS You in GTA 6 for 3 Days. Here's Where",
    thumb_text="UFO IN GTA 6",
    hook_card="A REAL UFO?",
    cover_lines=["ABDUCTED", "FOR 3 DAYS", "BY A UFO?!"],
    cover_frame={"shot": "trailer_2_00976", "f": 0.2, "x": 0.46},   # Jason close-up in a car (30 Nov preview: face clear; last cover 24 Nov)
    experiment="R9-older-gta",
    beats=[
        ("GTA 5 players chased a UFO mystery for almost twelve years. GTA 6 just lets a UFO take you.",
         "OFFICIAL:vi_Jason_Duval_02", None, "curious"),
        ("GTA 5's Mount Chiliad mural showed a UFO, an egg and a jetpack.", "OFFICIAL:v_3360902d78",
         "GTA 5: MOUNT CHILIAD", None),
        ("In GTA 6, the UFO is out in Kelly County, near the Starlet Motel, east of Port Gellhorn.",
         "OFFICIAL:vi_Port_Gellhorn_01", "1. NEAR STARLET MOTEL", None),
        ("Drive out there after two in the morning, once Chapter 1 is done.", "OFFICIAL:vi_Jason_and_Lucia_06",
         "2. AFTER 2 AM", None),
        ("Look for a parked car by the road, with flashing lights, open doors and clothes on the ground.",
         "OFFICIAL:vi_Ambrosia_05", "3. FIND THE CAR", None),   # 1 Dec: was Port_Gellhorn_04 (strip-club sign, F37); the uploaded v2 has extended_look_06960 (a masked gunman, mis-described; now avoid)
        ("Follow the trail into the woods, toward a bright light.", "OFFICIAL:vi_Grassrivers_08", None, None),
        ("There's a UFO, pulling a woman up into its beam.", "CLIP:launch_trailer_00685", None, "surprised"),
        ("Help her, and she asks you to bring back her car.", "OFFICIAL:vi_Lucia_Caminos_14", None, None),
        ("But on the way, the UFO comes back and takes you instead.", "CLIP:trailer_1_00300", None, None),
        ("That unlocks a secret trophy, The Truth Is Out There.", "OFFICIAL:vi_Jason_and_Lucia_20",
         "TRUTH IS OUT THERE", None),
        ("And when you wake up as Jason, Lucia calls, asking where you've been for three whole days.",
         "OFFICIAL:vi_Lucia_Caminos_10", "3 DAYS GONE", "amused"),
        ("GTA 5's mural or GTA 6's abduction: which UFO secret is better? Pick a side.",
         "OFFICIAL:vi_Jason_and_Lucia_01", None, None),
    ],
    facts=[
        {"claim": "Beebom (Bipradeep Biswas, 19 Nov 2026): the UFO is in Kelly County, east of Port Gellhorn in a rural "
                  "area, near the Starlet Motel safehouse; at night, at 2:00 AM in-game; Chapter 2 must be unlocked; a "
                  "parked car with flashing lights and open doors, scattered clothes, a beam of light from the UFO; help "
                  "the stranger, who asks you to retrieve their vehicle; completing it earns The Truth Is Out There "
                  "(bronze trophy); heading back to the car, 'the UFO comes back and abducts you instead'; you wake up "
                  "as Jason and Lucia calls asking where you have been 'for three whole days'.",
         "sources": ["https://beebom.com/gta-6-ufo-location-trophy-guide/"], "main": True},
        {"claim": "GamesFuze (Haider Hassan, 19 Nov 2026, updated 25 Nov): complete Chapter 1; after 2 AM in-game; "
                  "rural road in Kelly County near the Starlet Motel outside Port Gellhorn; a parked car with flashing "
                  "lights, doors open, trunk open, clothes scattered; follow the trail into the woods toward a bright "
                  "blue light; a UFO with a woman being pulled into it; agree to help, return to the car; the UFO "
                  "abducts your character and the trophy unlocks; you wake with several in-game days passed; the spawn "
                  "has a random element.",
         "sources": ["https://gamesfuze.com/guides/gta-6-ufo-event-location-the-truth-is-out-there-trophy/"],
         "main": True},
        {"claim": "GamesRadar+ (Catherine Lewis, 14 Aug 2025): GTA 5's Mount Chiliad mystery - a mural whose three main "
                  "symbols are a UFO, an egg and a jetpack - was chased by players for almost 12 years.",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-5-sleuths-finally-work-out-the-infamous-mount-chiliad-mystery-after-12-years-in-the-most-anticlimatic-way-possible-right-before-gta-6-likely-gives-them-another-mystery-to-solve"],
         "main": True},
    ],
    description="GTA 6's UFO: after Chapter 1, drive to Kelly County near the Starlet Motel (east of Port Gellhorn) "
                "after 2 AM. Find the parked car with flashing lights, follow the trail to the light, help the woman - "
                "and the UFO takes you instead. Trophy: The Truth Is Out There. The spawn can be random: if the car "
                "isn't there, come back later.\nSources: Beebom, GamesFuze, GamesRadar+ (GTA 5's Mount Chiliad).",
    hashtags=["#GTA6", "#GTAVI", "#UFO"],
)

S["gta6-hell-mission"] = dict(
    title="You Can FIGHT SATAN in GTA 6. Here's the Secret Mission",
    thumb_text="FIGHT SATAN",
    hook_card="FIGHT SATAN?",
    cover_lines=["YOU CAN FIGHT", "SATAN IN GTA 6?!", "SECRET MISSION"],
    cover_frame={"image": "img9", "zone": "lower"},   # Lucia_Caminos_03 (beat 9): Lucia in a leather jacket, face lit at the top (30 Nov preview)
    beats=[
        ("GTA 6 has a secret mission where you fight Satan himself.", "OFFICIAL:vi_Jason_Duval_10",
         None, "curious"),
        ("It starts in northern Port Gellhorn, in Kelly County, at a house with an open garage.",
         "OFFICIAL:vi_Port_Gellhorn_06", "1. NORTH PORT GELLHORN", None),
        ("Go at night. If the garage is closed, come back later.", "OFFICIAL:vi_Jason_Duval_09",
         None, None),
        ("Two metalheads hang out there, and one of them is called Beelzebub.", "OFFICIAL:vi_Port_Gellhorn_02",
         "MEET BEELZEBUB", "amused"),
        ("Ask if they're having fun, answer that it's good, and a van pulls up.", "OFFICIAL:vi_Port_Gellhorn_03",
         "2. \"IT'S GOOD\"", None),
        ("Climb in the back. It drives you to a camp of Satanists around a fire.", "OFFICIAL:vi_Port_Gellhorn_05",
         None, None),
        ("Stare into the flames, and you're sent to Hell.", "CLIP:trailer_2_01113", "3. STARE INTO THE FIRE",
         "serious"),
        ("Satan can't be hurt while his health bar is black. Shoot the exploding minions, then hit him when it turns "
         "red.", "OFFICIAL:vi_Ambrosia_02", "BLACK BAR = NO DAMAGE", None),
        ("Win, and you get a shotgun by his throne, a Circles of Hell top, and reportedly a tattoo.",
         "OFFICIAL:vi_Lucia_Caminos_03", None, None),
        ("Walkthroughs also list a permanent health upgrade, but the exact boost isn't verified.",
         "OFFICIAL:vi_Jason_Duval_15", "+ MAX HEALTH?", None),
        ("You need Port Gellhorn open, from Chapter 2. You don't have to finish the story.",
         "OFFICIAL:vi_Jason_and_Lucia_07", None, None),
        ("Genius secret, or a step too far for Rockstar? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_05",
         None, None),
    ],
    facts=[
        {"claim": "GamingBible (Richard Breslin, 23 Nov 2026), 'GTA 6's secret Hell mission...', as highlighted by The "
                  "GTA 6 Bulletin: northern Port Gellhorn (Kelly County), a house with an open garage, the 'Circles of "
                  "Hell House'; appears only at night (if the garage is closed, return later); speak to two metalheads, "
                  "Beelzebub and another; select 'Having Fun?', then 'It's Good'; a van arrives; climb into the back "
                  "to a campsite of Satanists around a fire; hold L2/LT to stare into the flames to be transported to "
                  "Hell; Satan's health bar is invulnerable when black - shoot the exploding minions to make him "
                  "vulnerable, attack when it turns red; rewards: the 'Hellspawn Comshot 12' shotgun beside the "
                  "throne, the 'Circles of Hell' top, an exclusive tattoo design that 'can reportedly be accessed', and "
                  "a permanent maximum health upgrade 'listed as a reward in several walkthroughs, although the exact "
                  "increase hasn't been independently verified'; earliest at Chapter 2 'Paradise Lost' when Port "
                  "Gellhorn opens; finishing the main story is not required.",
         "sources": ["https://www.gamingbible.com/news/gta-6-secret-hell-mission-satan-location-rewards-623661-20261123"],
         "main": True},
    ],
    description="GTA 6's secret Hell mission: at night in northern Port Gellhorn (Kelly County), find the house with "
                "the open garage, talk to Beelzebub and his friend ('Having Fun?' -> 'It's Good'), ride the van to the "
                "campfire and stare into the flames. Satan only takes damage when his bar is red. Rewards include a "
                "shotgun and a Circles of Hell top; a max-health upgrade is listed by walkthroughs but not verified. "
                "From Chapter 2.\nSources: GamingBible (via The GTA 6 Bulletin).",
    hashtags=["#GTA6", "#GTAVI", "#GTA6Secrets"],
)

S["gta6-love-lock"] = dict(
    title="The HIDDEN GTA 6 Trick That Stops Lucia Falling Out of Love",
    thumb_text="LOVE METER LOCK",
    hook_card="LOCKED LOVE",
    cover_lines=["LOCK LUCIA'S", "LOVE FOR GOOD", "(HIDDEN TRICK)"],
    cover_frame={"shot": "extended_look_07899", "f": 0.5, "x": 0.62},   # Lucia in a car (faces list, checked 21 Nov; last cover 24 Nov)
    open="motion",
    experiment="E7-send-first",
    beats=[
        ("GTA 6 hides a feature that stops Jason and Lucia's love meter dropping.",
         "CLIP:extended_look_07899", None, "curious"),
        ("Normally it falls if you ignore their calls, or spend too long apart.", "OFFICIAL:vi_Jason_and_Lucia_20",
         None, None),
        ("But beat the story, and load your postgame save.", "OFFICIAL:vi_Jason_and_Lucia_06", "1. BEAT THE STORY",
         None),
        ("A padlock appears on their relationship status. It's locked.", "OFFICIAL:vi_Jason_and_Lucia_14",
         "2. LOOK FOR THE PADLOCK", None),
        ("Now it won't go down, so you can roam as either one with no date nights.",
         "OFFICIAL:vi_Jason_and_Lucia_09", None, None),
        ("The game never tells you. A Redditor spotted it.",
         "OFFICIAL:vi_Jason_Duval_02", None, "amused"),
        ("Locked love: a cheat code, or a killjoy? Pick a side, and send this to your gaming partner.",
         "OFFICIAL:vi_Jason_and_Lucia_13", None, None),
    ],
    facts=[
        {"claim": "TheGamer (George Foster, 29 Nov 2026), 'GTA 6 Locks In Jason And Lucia's Relationship Status After A "
                  "Certain Point', as pointed out by Redditor THUNDERZVO1CE on the GTA subreddit: after beating the "
                  "story and loading a pre-finale, postgame save, the relationship status is locked, shown by a padlock "
                  "on the status screen; in free roam it no longer declines, so you can play as either character "
                  "without romance upkeep; the game never tells you; the author's 100 hours of play, many after the "
                  "story: 'I had no idea this was a thing.'",
         "sources": ["https://www.thegamer.com/gta-6-jason-lucia-relationship-status-lock-postgame-mechanic/"],
         "main": True},
        {"claim": "GTABase relationship guide (updated 24 Nov 2026): the relationship is lowered by ignoring your "
                  "partner's calls and messages, spending lots of time apart, and abandoning your partner while "
                  "travelling together.",
         "sources": ["https://www.gtabase.com/articles/gta-6/gta-6-jason-and-lucia-s-relationship-system-explained"],
         "main": True},
    ],
    description="GTA 6 quietly locks Jason and Lucia's relationship once you beat the story: load the postgame save "
                "and a padlock appears on their status, so it can't drop in free roam. Before that, ignoring calls "
                "and time apart lower it.\nSources: TheGamer (via Reddit u/THUNDERZVO1CE), GTABase.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GTAVI"],
)

# ---- 2 Dec 2026 batch (written 1 Dec; BOLD MODE R10: 5 formats; the older-GTA secret format doubled after Michael's
# boat got 13.3 sends per 1,000 reached, F41) ----
S["gta6-belville-house"] = dict(
    title="This GTA 6 House Was HIDDEN in San Andreas Since 2021",
    thumb_text="HIDDEN SINCE 2021",
    hook_card="HIDDEN IN 2021",
    cover_lines=["HIDDEN IN", "SAN ANDREAS", "5 YEARS EARLY?!"],
    cover_frame={"shot": "extended_look_10132", "f": 0.5, "x": 0.4},   # Lucia crop top + Jason (faces list; not a cover since 22 Nov)
    open="motion",
    experiment="R10-jaw-drop-secret",
    beats=[
        ("Rockstar hid a GTA 6 house inside a San Andreas remaster, five years early.",
         "CLIP:extended_look_03021", None, "curious"),
        ("In 2021, fans spotted a photo: a house, palm trees and a UFO.",
         "FACT", "SAN ANDREAS, 2021|HOUSE + PALMS + UFO", None),
        ("Fans guessed it was the first GTA 6 screenshot.", "OFFICIAL:vi_Vice_City_03",
         "THE FIRST GTA 6 PIC?", None),
        ("They were right. It's in Belville, right down to the garage.",
         "OFFICIAL:vi_Jason_Duval_09", "BELVILLE, LEONARD CO.", "surprised"),
        ("Break in, and the man inside thinks he lives in a video game.",
         "FACT", "THE MAN INSIDE|THINKS IT'S A GAME", None),
        ("His notes: people can't die, there are no children, nobody can leave.",
         "FACT", "NO DEATH. NO KIDS.|NO WAY OUT.", "serious"),
        ("Only two people seem free. He calls them J and L.", "OFFICIAL:vi_Jason_and_Lucia_03",
         "WHO IS J? WHO IS L?", None),
        ("Crazy, or the only one who sees it? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_09",
         None, None),
    ],
    facts=[
        {"claim": "Dexerto (Michael Gwilliam, 19 Nov 2026): in 2021 a picture in the Lil' Probe'Inn, a UFO-themed bar in "
                  "the San Andreas remaster (Definitive Edition), showed 'a suburban house with palm trees and a UFO "
                  "flying overhead'; fans theorized 'that Rockstar had secretly included the first-ever GTA 6 "
                  "screenshot'; the house is in Belville, Leonard County, 'almost identical to its 2021 appearance, "
                  "right down to the garage'; 'players who break into the garage will discover' 'the hideout of a "
                  "conspiracy theorist who has seemingly figured out that he's living inside a video game'; he names "
                  "'two individuals, known only as J and L, who appear immune to the strange limitations of his world'.",
         "sources": ["https://www.dexerto.com/gta/gta-6-screenshot-hidden-in-san-andreas-back-in-2021-was-real-and-the-house-has-a-dark-secret-3429837/"],
         "main": True},
        {"claim": "Beebom (Ishan Adhikary, updated 23 Nov 2026), 'San Andreas Mystery House': southwest of Belville in "
                  "Leonard County; break into the garage; the NPC believes 'there are no children, people cannot die, "
                  "the number 6 holds special significance, and they cannot leave'; his notes ask 'Who is L? Who is J?'.",
         "sources": ["https://beebom.com/gta-6-easter-eggs/"], "main": True},
        {"claim": "Red Bull (Phil Briel, 24 Nov 2026): the photograph of a suburban house with two palm trees appeared in "
                  "the Lil' Probe Inn in the remastered version of GTA: San Andreas; break into the garage.",
         "sources": ["https://www.redbull.com/us-en/gta-6-easter-eggs"], "main": False},
    ],
    description="In 2021, fans found a photo of a suburban house with palm trees and a UFO in the San Andreas remaster's "
                "Lil' Probe'Inn and guessed it was the first GTA 6 screenshot. The house is in GTA 6: Belville, Leonard "
                "County. Break into the garage to meet a man who thinks he lives in a video game - and only 'J' and 'L' "
                "are free.\nSources: Dexerto, Beebom, Red Bull.",
    hashtags=["#GTA6", "#GTAVI", "#SanAndreas"],
)

S["gta6-vice-portal"] = dict(
    # 1 Dec 2026 (owner: "experiment with Hindi commentary"; picked Raunak after samples): first Hinglish Short (H1).
    # Vice City was huge in India, and 14:00 UTC is 19:30 IST, the evening slot for Indian viewers.
    title="GTA 6 Mein CHHUPA Hai 2002 Vice City Ka SECRET Portal (Hindi)",
    thumb_text="PORTAL TO 2002",
    hook_card="2002 MEIN WAPAS",
    cover_lines=["2002 VICE CITY KA", "SECRET PORTAL", "LEONIDA MEIN?!"],
    cover_frame={"shot": "launch_trailer_00119", "f": 0.5, "x": 0.67},   # 2 Dec fix: Jason on the phone at the marina (00232 rendered dark, face cut)
    open="motion",
    voice="raunak",
    lang="hinglish",
    experiment="H1-hinglish",
    beats=[
        ("Bhai, GTA 6 mein 2002 wali Vice City ka secret portal chhupa hai.",
         "CLIP:extended_look_10132", None, "excited",
         "भाई, GTA 6 में 2002 वाली Vice City का secret portal छुपा है।"),
        ("Shuru ek radio tower se, jahan TV par Malibu Club ka logo chamakta hai.",
         "FACT", "1. RADIO TOWER|MALIBU CLUB LOGO", None,
         "शुरू एक radio tower से, जहाँ TV पर Malibu Club का logo चमकता है।"),
        ("Phir Leonida ke barah substations par jao.", "OFFICIAL:vi_Ambrosia_04",
         "2. 12 SUBSTATIONS", None,
         "फिर Leonida के बारह substations पर जाओ।"),
        ("Unke clues se banta hai purana Vice City cheat: life is passing me by.",
         "FACT", "THE 2002 CHEAT|LIFEISPASSINGMEBY", "curious",
         "उनके clues से बनता है पुराना Vice City cheat: life is passing me by."),
        ("Phir text aata hai: raat mein Reactor 2 par jao.",
         "OFFICIAL:vi_Ambrosia_02", "3. REACTOR 2, 7PM-6AM", None,
         "फिर text आता है: रात में Reactor 2 पर जाओ।"),
        ("Wahan purple portal khulta hai, seedha purane Malibu Club mein, Kent Paul ke saath.",
         "OFFICIAL:vi_Vice_City_17", None, "surprised",
         "वहाँ purple portal खुलता है, सीधा पुराने Malibu Club में, Kent Paul के साथ।"),
        ("Wapas aao, to milti hai Tommy Vercetti ki shirt.", "FACT",
         "REWARD|TOMMY'S SHIRT", None,
         "वापस आओ, तो मिलती है Tommy Vercetti की shirt।"),
        ("Best easter egg ever, ya ek shirt ke liye itni mehnat? Comment mein batao.",
         "OFFICIAL:vi_Jason_and_Lucia_09", None, None,
         "Best easter egg ever, या एक shirt के लिए इतनी मेहनत? Comment में बताओ।"),
    ],
    facts=[
        {"claim": "VICE (Brent Koepp, 23 Nov 2026): 'the secret quest starts at the Badger R&D Radio Tower in Key "
                  "Lento'; flipping a switch and pressing a button 'makes the Malibu Club logo flash on a TV'; 'the "
                  "puzzle sends players to 12 LPL substations scattered across Leonida'; the clues spell 'LIFE IS "
                  "PASSING ME BY', 'a cheat code from the original GTA: Vice City that sped up the in-game clock'; a "
                  "text 'U-235 REACTOR2 19-06' points to Reactor 2 at the LPL Turtle Head Power Station, where 'a "
                  "purple portal opens between 7 PM and 6 AM in-game'; inside, the Malibu Club 'complete with PS2-style "
                  "graphics and an appearance from Kent Paul'; 'Once you return, you'll unlock Tommy Vercetti's blue "
                  "Hawaiian shirt'; 'you may need to progress the game at least to GTA 6 Chapter 3'.",
         "sources": ["https://www.vice.com/en/article/gta-6-tommy-vercetti-shirt-vice-city-easter-egg/"], "main": True},
        {"claim": "Beebom (Ishan Adhikary, updated 23 Nov 2026), 'Old 2002 Vice City Portal': Badger R&D Radio Tower in "
                  "Key Lento; 'you need to visit 12 LPL power stations across the GTA 6 map and either pull down a lever "
                  "or press a button'; the writings 'spell out LIFEISPASSINGMEBY'; it 'transports you back to the "
                  "original 2002 low-poly Vice City' with Kent Paul at the Malibu Club; reward: Tommy Vercetti's "
                  "Hawaiian shirt.",
         "sources": ["https://beebom.com/gta-6-easter-eggs/"], "main": True},
    ],
    description="GTA 6 mein 2002 wali Vice City ka secret portal (Hindi). GTA 6's Vice City portal: start at the "
                "Badger R&D Radio Tower in Key Lento, activate the 12 LPL substations (they spell the 2002 cheat "
                "LIFEISPASSINGMEBY), then go to Reactor 2 at the Turtle Head Power Station between 7 PM and 6 AM. "
                "Reward: Tommy Vercetti's shirt. Avoid fast travel mid-puzzle; you may need Chapter 3.\n"
                "Sources: VICE, Beebom.",
    hashtags=["#GTA6", "#GTA6Hindi", "#ViceCity"],
)

S["gta6-eat-first"] = dict(
    title="You're Playing GTA 6 WRONG If You Skip Meals",
    thumb_text="EAT FIRST",
    hook_card="EAT FIRST",
    cover_lines=["PLAYING GTA 6", "WRONG?!", "EAT BEFORE MISSIONS"],
    cover_frame={"shot": "extended_look_10387", "f": 0.5, "x": 0.5},   # Lucia bench pressing, face up (faces list; never a cover)
    open="motion",
    experiment="R10-playing-wrong",
    beats=[
        ("You're playing GTA 6 wrong if you skip meals.", "CLIP:trailer_2_00795", None, "curious"),
        ("Food and drinks buff your health, stamina and focus, Kotaku says.", "OFFICIAL:vi_Jason_Duval_06",
         "HEALTH, STAMINA, FOCUS", None),
        ("So you take more damage, run longer, and slow time down more in a fight.",
         "OFFICIAL:vi_Jason_Duval_11", None, None),
        ("Eat before a big mission. You can even eat while you run, shoot or drive.",
         "OFFICIAL:vi_Jason_Duval_19", "1. EAT BEFORE MISSIONS", None),
        ("Hurt mid-fight? Pop Zombix. If it's not on the shelf, ask the clerk.",
         "OFFICIAL:vi_Vice_City_22", "2. ZOMBIX HEALS", None),
        ("But don't binge. Too much food without the gym, and you gain body fat.", "OFFICIAL:vi_Jason_Duval_15",
         "3. HIT THE GYM", "amused"),
        ("Snack first, or play hungry? Pick a side, and send this to the friend who never eats.",
         "CLIP:extended_look_04707", None, None),
    ],
    facts=[
        {"claim": "Kotaku (Zack Zwiezen, 18 Nov 2026), '32 spoiler-free tips': 'These items will buff your health, "
                  "stamina, and focus meter', 'letting you take more damage, run longer, and slow down time more during "
                  "combat'; 'you can move, shoot, run, hold hands, and even drive while holding and eating food'; "
                  "'Zombix is the in-game medicine that you can pop during combat to heal up'; 'Just talk to the clerk "
                  "to buy some, as it's often not stocked in the store like food and drinks.'",
         "sources": ["https://kotaku.com/32-spoiler-free-tips-as-you-hop-into-grand-theft-auto-6-2000758016"],
         "main": True},
        {"claim": "Inven Global (Kyuman Kim, 18 Nov 2026): 'Eating food temporarily increases max health, while drinks "
                  "help raise maximum stamina and focus'; 'Before heading into intense combat or missions, consider what "
                  "to eat and drink'; 'bingeing endlessly on food is not recommended, as excessive consumption leads to "
                  "body fat gain'; 'regular exercise kept body fat from rising easily'.",
         "sources": ["https://www.invenglobal.com/articles/28810/13-beginner-tips-for-gta-6-i-wish-i-knew-from-the-start"],
         "main": True},
    ],
    description="Food and drinks in GTA 6 buff health, stamina and focus (Kotaku); one guide says food raises max health "
                "and drinks raise max stamina and focus (Inven Global). Eat before missions, carry Zombix (ask the "
                "clerk), and don't binge without the gym.\nSources: Kotaku, Inven Global.",
    hashtags=["#GTA6", "#GTAVI", "#GTA6Tips"],
)

S["gta6-first-person"] = dict(
    title="Rockstar Just KILLED GTA 6's First-Person Trick",
    thumb_text="FIRST-PERSON GONE",
    hook_card="PATCHED OUT",
    cover_lines=["FIRST-PERSON", "PATCHED OUT", "FANS WANT IT BACK"],
    cover_frame={"shot": "trailer_1_00625", "f": 0.5, "x": 0.44},   # 2 Dec fix: Lucia with cash in a car (09026 rendered dark)
    open="motion",
    experiment="R10-rockstar-vs-fans",
    beats=[
        ("Rockstar just patched out the trick players used to play GTA 6 in first person.",
         "CLIP:extended_look_07899", None, "serious"),
        ("The game has no first-person option, and Rockstar hasn't announced one.", "OFFICIAL:vi_Jason_and_Lucia_06",
         None, None),
        ("So players found a phone trick in cars that locked the camera in first person.",
         "OFFICIAL:vi_Jason_Duval_19", None, None),
        ("Then came the November 30 update.", "FACT", "NOV 30 UPDATE|930.087.001", None),
        ("The notes say they fixed players getting stuck in first person after using the phone.",
         "FACT", "FIXED: STUCK IN|FIRST-PERSON VIEW", "amused"),
        ("To Rockstar, a bug. To players, a feature.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("Fans fired back: no fun allowed. It's a single-player game.", "CLIP:extended_look_15524",
         "FANS: NO FUN ALLOWED", None),
        ("Right call, or should first person be a menu option? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_07",
         None, None),
    ],
    facts=[
        {"claim": "Dexerto (Joe Pring, 30 Nov 2026), 'GTA 6 players demand first-person mode after Rockstar patches out "
                  "glitch to access it': the glitch used 'a combination of inputs while accessing the in-game phone "
                  "inside a vehicle' and locked the camera in first person; Rockstar's notes: 'Fixed an issue that "
                  "resulted in the player being stuck in a first-person view after using the in-game phone'; Rockstar "
                  "'hasn't outlined any such plans' for a first-person mode; player comments quoted: 'No fun allowed', "
                  "'honestly why do they care so much? It's a single-player game.'",
         "sources": ["https://www.dexerto.com/gaming/gta-6-players-demand-first-person-mode-after-rockstar-patches-out-glitch-to-access-it-3432167/"],
         "main": True},
        {"claim": "Title Update 930.087.001 for PS5 and Xbox Series X|S was released on 30 Nov 2026 (Rockstar Support "
                  "notes; reported by GamingBible and Mixed-News).",
         "sources": ["https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s",
                     "https://www.gamingbible.com/news/gta-6-patch-notes-update-930087001-framerate-autosave-017690-20261130"],
         "main": True},
    ],
    description="GTA 6's 30 Nov update (930.087.001) fixed 'the player being stuck in a first-person view after using "
                "the in-game phone' - the trick players used to get first person. GTA 6 has no first-person option and "
                "Rockstar hasn't announced plans for one.\nSources: Dexerto, Rockstar Support, GamingBible.",
    hashtags=["#GTA6", "#GTAVI", "#FirstPerson"],
)

S["gta6-billboard-no1"] = dict(
    title="GTA 6's Album Just BEAT Olivia Rodrigo to No. 1",
    thumb_text="NO. 1 ON BILLBOARD",
    hook_card="NO. 1 IN AMERICA",
    cover_lines=["GAME MUSIC", "BEAT OLIVIA RODRIGO", "ON BILLBOARD?!"],
    cover_frame={"shot": "launch_trailer_00631", "f": 0.2, "x": 0.56},   # Lucia on a rooftop at sunset (faces list; not a cover since 24 Nov)
    open="motion",
    experiment="R10-brain-number",
    beats=[
        ("For the first time ever, a video game soundtrack is number one in America.",
         "CLIP:extended_look_10196", None, "excited"),
        ("Grand Theft Auto Six: The Album just topped the Billboard 200.", "OFFICIAL:vi_DreQuan_Priest_04",
         "BILLBOARD 200: NO. 1", None),
        ("It earned 165,000 units in one week. Olivia Rodrigo came second with 64,000.",
         "FACT", "165,000 UNITS|OLIVIA RODRIGO: 64,000", "surprised"),   # 2 Dec fix: Real Dimez was under Olivia's name
        ("Fans bought 57,000 vinyl records, the biggest vinyl week for a multi-artist soundtrack since 1991.",
         "FACT", "57,000 VINYLS|BEST SINCE 1991", None),   # 2 Dec fix: the still showed a man by spray cans, not vinyl
        ("And almost 81 million streams in the US.", "OFFICIAL:vi_Vice_City_13", "80.79M STREAMS", None),
        ("The last game soundtrack this high? Clair Obscur, at number 29, in February.",
         "FACT", "BEFORE: CLAIR OBSCUR|NO. 29", None),
        ("Best game music ever, or just hype? Pick a side, and send this to a friend.",
         "OFFICIAL:vi_Jason_and_Lucia_06", None, None),
    ],
    facts=[
        {"claim": "Complex (Mark Elibert, 30 Nov 2026), citing Billboard/Luminate: Grand Theft Auto VI: The Album 'leads "
                  "the chart dated Dec. 5 with 165,000 equivalent album units earned in the U.S. in the week ending Nov. "
                  "26'; 'becoming the first video game soundtrack ever to claim the top spot'; 'vinyl made up 57,000 of "
                  "that across 11 variants', 'the biggest vinyl week for a multi-artist soundtrack since tracking began "
                  "in 1991'; 'SEA units added 78,000, equal to 80.79 million on-demand streams'; Olivia Rodrigo 'sits "
                  "at No. 2 with 64,000 units'.",
         "sources": ["https://www.complex.com/music/a/markelibert/gta-6-album-billboard-200-number-one-debut",
                     "https://www.billboard.com/music/chart-beat/gta-6-album-first-game-soundtrack-number-one-billboard-200-1236390682/"],
         "main": True},
        {"claim": "Dexerto (James Busby, 30 Nov 2026): 'the first video game soundtrack to reach No. 1 on the Billboard "
                  "200'; earlier game soundtracks on the chart include Clair Obscur: Expedition 33 (No. 29, Feb 2026), "
                  "BTS World (No. 26, 2019) and Halo 4 (No. 50, 2012).",
         "sources": ["https://www.dexerto.com/gta/gta-6-becomes-first-video-game-soundtrack-to-top-billboard-200-3432065/"],
         "main": True},
    ],
    description="Grand Theft Auto VI: The Album is No. 1 on the Billboard 200 (chart dated 5 Dec): 165,000 units, the "
                "first video game soundtrack ever to top it. Olivia Rodrigo is No. 2 with 64,000. 57,000 vinyl sales - "
                "the biggest vinyl week for a multi-artist soundtrack since 1991 - and 80.79 million US streams.\n"
                "Sources: Complex (Billboard/Luminate), Dexerto.",
    hashtags=["#GTA6", "#GTAVI", "#Billboard"],
)

S["gta6-trailer-songs"] = dict(
    title="GTA 6's trailers brought two old songs back to life",
    thumb_text="TWO OLD SONGS",
    hook_card="TWO OLD SONGS",
    cover_lines=["TWO 80s SONGS", "EXPLODED ON SPOTIFY", "THANKS TO THE TRAILERS"],
    cover_frame={"shot": "trailer_1_00084", "f": 0.3, "x": 0.5},   # Lucia in prison (R3: face)
    beats=[
        ("GTA 6 didn't just break view records. It brought two old songs back from the dead.",
         "CLIP:trailer_2_00920", None, "excited"),
        ("The first trailer used Tom Petty's Love Is a Long Road, a song from 1989.", "CLIP:trailer_1_00300",
         "TOM PETTY, 1989", None),
        ("After that trailer dropped, Spotify streams of the song jumped by about thirty-seven thousand percent.",
         "CLIP:trailer_1_00325", "+37,000%", "surprised"),
        ("And here's a nice detail: Tom Petty was born in Gainesville, Florida.", "CLIP:trailer_1_00356",
         "BORN IN FLORIDA", None),
        ("That's the state GTA 6's Leonida is based on.", "CLIP:extended_look_11275", None, None),
        ("Then the second trailer did it again, only bigger.", "CLIP:trailer_2_00346", None, "short pause"),
        ("It used Hot Together by The Pointer Sisters, a song from 1986.", "CLIP:extended_look_10196",
         "POINTER SISTERS, 1986", None),
        ("In the two hours after that trailer came out, its Spotify streams surged by one hundred and eighty-two "
         "thousand percent.", "CLIP:trailer_1_00341", "+182,000%", "excited"),
        ("That's almost five times Tom Petty's jump.", "CLIP:extended_look_08740", None, None),
        ("Two songs from the eighties, suddenly everywhere again, because of one game.", "CLIP:trailer_2_00831",
         None, None),
        ("Which song would you put on GTA 6's radio?", "CLIP:launch_trailer_00026", None, None),
    ],
    facts=[
        {"claim": "GTA 6 trailer 1 (Dec 2023) used Tom Petty's 'Love Is A Long Road' (1989, Full Moon Fever); "
                  "Spotify streams rose by 36,979% compared with the week before (IGN citing Spotify, via GameSpot); "
                  "Tom Petty was born in Gainesville, Florida, in 1950; GTA 6's Leonida is based on Florida.",
         "sources": ["https://www.gamespot.com/articles/gta-6-trailer-helps-tom-petty-song-surge-37000-on-spotify/1100-6519729/",
                     "https://tompetty.com/blogs/news/tom-petty-s-love-is-a-long-road-from-full-moon-fever-featured-in-trailer-1-of-grand-theft-auto-vi"],
         "main": True},
        {"claim": "GTA 6 trailer 2 used the 1986 song 'Hot Together' by The Pointer Sisters; its Spotify streams "
                  "'surged by 182,000% in the two hours after the trailer's release'; the Tom Petty song saw 'a "
                  "similar (though somewhat more modest) 37,000% increase'. 182,000 / 37,000 = 4.9.",
         "sources": ["https://www.techradar.com/gaming/spotify-streams-of-the-latest-grand-theft-auto-6-trailer-song-increased-by-182-000-percent-just-two-hours-after-the-trailer-dropped"],
         "main": True},
    ],
    description="Tom Petty's 'Love Is a Long Road' (+37,000% on Spotify) and The Pointer Sisters' 'Hot Together' "
                "(+182,000% in two hours): how GTA 6's trailers revived two 80s songs.\n"
                "Sources: GameSpot/IGN, TechRadar, tompetty.com.",
    hashtags=["#GTA6", "#TomPetty", "#PointerSisters"],
)

S["gta6-vice-city-1986"] = dict(
    title="GTA 6 isn't our first trip to Vice City",
    thumb_text="BACK TO VICE CITY",
    hook_card="1986 VS NOW",
    cover_lines=["VICE CITY IN 1986", "VS GTA 6'S VICE CITY", "WHAT CHANGED?"],
    cover_frame={"shot": "trailer_1_00728", "f": 0.5, "x": 0.3},   # Lucia leaning over Jason (23 Nov: 07899 went to real-cheetah) (R3: face)
    beats=[
        ("GTA 6 isn't the first time Rockstar has taken us to Vice City.", "CLIP:extended_look_10132", None,
         "curious"),
        ("The first trip was GTA Vice City, which came out in October 2002 on the PlayStation 2.",
         "CLIP:trailer_1_00300", "OCT 2002, PS2", None),
        ("It was set in 1986, in a city based heavily on Miami.", "CLIP:trailer_1_00325", "SET IN 1986", None),
        ("You played as gangster Tommy Vercetti, voiced by the actor Ray Liotta.", "CLIP:extended_look_08740",
         "TOMMY VERCETTI", None),
        ("It was a huge hit, with over seventeen and a half million copies sold.", "CLIP:trailer_1_00341",
         "17.5M COPIES", "surprised"),
        ("It was one of the PlayStation 2's best-selling games.", "CLIP:trailer_2_00346", None, None),
        ("Now GTA 6 brings Vice City back, inside a state called Leonida, inspired by Florida.",
         "CLIP:extended_look_11275", "LEONIDA", None),
        ("And instead of one gangster, there are two leads: Jason Duval and Lucia Caminos.", "CLIP:trailer_2_00920",
         "JASON + LUCIA", "excited"),
        ("Same city name, more than twenty years later, and a whole new story.", "CLIP:trailer_2_00831", None, None),
        ("Did you ever play the original Vice City?", "CLIP:launch_trailer_00026", None, None),
    ],
    facts=[
        {"claim": "GTA Vice City 'was released in October 2002 for the PlayStation 2'; 'set in 1986 in fictional "
                  "Vice City, which is based heavily on the city of Miami, Florida'; protagonist 'gangster Tommy "
                  "Vercetti (voiced by Ray Liotta)'; 'has sold over 17.5 million copies overall'; 'one of the "
                  "PlayStation 2's best-selling games with 14.2 million copies sold'.",
         "sources": ["https://en.wikipedia.org/wiki/Grand_Theft_Auto:_Vice_City"], "main": True},
        {"claim": "'GTA 6 takes place in the state of Leonida, a fictional location inspired by Florida'; 'our two "
                  "protagonists, Jason Duval and Lucia Caminos'; Rockstar's site: 'Vice City, USA.' and 'Home to the "
                  "neon-soaked streets of Vice City and beyond'.",
         "sources": ["https://www.destructoid.com/?p=436313",
                     "https://www.rockstargames.com/VI/only-in-leonida/vice-city"], "main": True},
    ],
    description="GTA Vice City (PS2, October 2002) was set in 1986 with Tommy Vercetti, voiced by Ray Liotta, and "
                "sold over 17.5 million copies. GTA 6 brings Vice City back with Jason and Lucia.\n"
                "Sources: Wikipedia, Destructoid, Rockstar Games.",
    hashtags=["#GTA6", "#GTAViceCity", "#GrandTheftAuto"],
)


# ---- 3 Dec 2026 batch (written 2 Dec by the daily run; R10 bold formats, every beat checked against the footage) ----
S["gta6-lucia-first"] = dict(
    title="Is Lucia GTA's FIRST Woman Hero? GTA 6 Myth BUSTED",
    thumb_text="NOT THE FIRST",
    hook_card="MYTH: LUCIA WAS FIRST",
    cover_lines=["LUCIA ISN'T GTA'S", "FIRST WOMAN", "HERE'S WHO WAS"],
    cover_frame={"shot": "extended_look_10196", "f": 0.5, "x": 0.5},   # Lucia close-up, bright (faces list; last cover 25 Nov)
    open="motion",
    experiment="R10-myth-test",
    beats=[
        ("Lucia is GTA's first playable woman? That's a myth.", "CLIP:extended_look_10196", None, "curious"),
        ("The very first GTA, back in 1997, let you play as four women.", "FACT",
         "GTA 1 (1997)|DIVINE, MIKKI|KATIE, ULRIKA", None),
        ("Then GTA 2 on the Game Boy Color added two more: Candy and Gretchen.", "FACT",
         "GTA 2, GAME BOY|CANDY + GRETCHEN", "surprised"),
        ("But Kotaku says they had no voices, and picking them changed nothing.", "FACT", "NO VOICES|NO STORY", None),
        ("Lucia is different. She has a voice, a family and a past.", "OFFICIAL:vi_Lucia_Caminos_09", None, None),
        ("Rockstar says fighting for her family landed her in prison.", "OFFICIAL:vi_Lucia_Caminos_05",
         "LEONIDA PENITENTIARY", "serious"),
        ("PC Gamer calls her the series' first proper leading lady.", "OFFICIAL:vi_Lucia_Caminos_06", None, None),
        ("So, GTA's first woman? No. Its first real leading lady? Pick a side.", "OFFICIAL:vi_Lucia_Caminos_07",
         None, None),
    ],
    facts=[
        {"claim": "Kotaku (Zack Zwiezen, 27 Jul 2022, updated after the first trailer): the original GTA (1997) offered "
                  "'four different women: Divine, Mikki, Katie, and Ulrika'; they weren't voiced, picking them changed "
                  "nothing in the game; GTA 2's Game Boy Color port had 'two more women you could play as: Candy and "
                  "Gretchen'.",
         "sources": ["https://kotaku.com/gta-6-first-woman-female-playable-protagonists-gta2-1849338804"], "main": True},
        {"claim": "Rockstar's description of Lucia (quoted by GamesRadar, 6 May 2025): 'Fighting for her family landed "
                  "her in the Leonida Penitentiary.'",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-6s-lucia-and-jason-get-full-names-and-backstories-as-trailer-2-drops-and-rockstar-shares-loads-more-details-about-its-protagonists"],
         "main": True},
        {"claim": "PC Gamer headline: 'With Grand Theft Auto 6's Lucia being the series' first proper leading lady, I'm "
                  "hoping she doesn't become another caricature or stereotype'.",
         "sources": ["https://www.pcgamer.com/with-grand-theft-auto-6s-lucia-being-the-series-first-proper-leading-lady-im-hoping-she-doesnt-become-another-caricature-or-stereotype"],
         "main": False},
    ],
    description="Lucia isn't the first woman you can play in GTA. The original GTA (1997) let you pick Divine, Mikki, "
                "Katie or Ulrika, and GTA 2 on the Game Boy Color added Candy and Gretchen - but they had no voices and "
                "changed nothing (Kotaku). PC Gamer calls Lucia the series' first proper leading lady.\n"
                "Sources: Kotaku, GamesRadar (Rockstar's description), PC Gamer.",
    hashtags=["#GTA6", "#GTAVI", "#Lucia"],
)

S["gta6-lucia-maa"] = dict(
    # H1 Hinglish (2 Dec run): a family story for Indian viewers, from Rockstar's own description of Lucia and Jason.
    title="GTA 6 Ki Lucia Ka SAPNA Asal Mein Uski MAA Ka Hai (Hindi)",
    thumb_text="MAA KA SAPNA",
    hook_card="MAA KA SAPNA",
    cover_lines=["LUCIA KA SAPNA", "MAA KA SAPNA", "JAIL KE BAAD BHI?!"],
    cover_frame={"shot": "launch_trailer_00263", "f": 0.5, "x": 0.25},   # Lucia at a red convertible (faces list; last cover 26 Nov)
    open="motion",
    voice="raunak",
    lang="hinglish",
    experiment="H1-hinglish",
    beats=[
        ("Bhai, GTA 6 ki Lucia ka sabse bada sapna, uski maa ka hai.", "CLIP:extended_look_10132", None, "curious",
         "भाई, GTA 6 की Lucia का सबसे बड़ा सपना, उसकी माँ का है।"),
        ("Rockstar kehta hai, papa ne use chalna seekhte hi ladna sikha diya.", "OFFICIAL:vi_Lucia_Caminos_09",
         None, None,
         "Rockstar कहता है, पापा ने उसे चलना सीखते ही लड़ना सिखा दिया।"),
        ("Family ke liye ladi, aur seedha Leonida ki jail pahunch gayi.", "OFFICIAL:vi_Lucia_Caminos_05",
         "LEONIDA PENITENTIARY", "serious",
         "Family के लिए लड़ी, और सीधा Leonida की jail पहुँच गई।"),
        ("Bahar kaise aayi? Rockstar ke shabdon mein: sheer luck.", "FACT", "BAHAR KAISE?|SHEER LUCK", None,
         "बाहर कैसे आई? Rockstar के शब्दों में: sheer luck."),
        ("Ab sirf smart moves, kyunki maa ka sapna hai ek achhi zindagi.", "OFFICIAL:vi_Lucia_Caminos_02",
         None, None,
         "अब सिर्फ smart moves, क्योंकि माँ का सपना है एक अच्छी ज़िंदगी।"),
        ("Woh sapna jo maa Liberty City ke dino se dekh rahi hai.", "FACT", "MAA KA SAPNA|LIBERTY CITY SE", None,
         "वो सपना जो माँ Liberty City के दिनों से देख रही है।"),
        ("Aur Jason ke liye? Lucia sabse achhi ya sabse buri cheez ho sakti hai.", "OFFICIAL:vi_Jason_and_Lucia_03",
         None, "surprised",
         "और Jason के लिए? Lucia सबसे अच्छी या सबसे बुरी चीज़ हो सकती है।"),
        ("Lucia Jason ki lucky charm hai, ya uski barbaadi? Comment mein batao.", "OFFICIAL:vi_Jason_and_Lucia_01",
         None, None,
         "Lucia Jason की lucky charm है, या उसकी बर्बादी? Comment में बताओ।"),
    ],
    facts=[
        {"claim": "Rockstar's description of Lucia (quoted by GamesRadar, 6 May 2025): her 'father taught her to fight as "
                  "soon as she could walk'; 'Fighting for her family landed her in the Leonida Penitentiary. Sheer luck "
                  "got her out.'; 'Lucia's learned her lesson – only smart moves from here.'; 'More than anything, Lucia "
                  "wants the good life her mom has dreamed of since their days in Liberty City'. Jason: meeting her "
                  "'could be the best or worst thing to ever happen to him.'",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-6s-lucia-and-jason-get-full-names-and-backstories-as-trailer-2-drops-and-rockstar-shares-loads-more-details-about-its-protagonists"],
         "main": True},
    ],
    description="Lucia ka sabse bada sapna - uski maa ka sapna (Hindi). Rockstar's own description: Lucia's father taught "
                "her to fight as soon as she could walk; fighting for her family landed her in the Leonida Penitentiary; "
                "'sheer luck got her out'; she wants the good life her mom has dreamed of since their days in Liberty "
                "City. For Jason, meeting her 'could be the best or worst thing to ever happen to him'.\n"
                "Source: Rockstar Games (via GamesRadar).",
    hashtags=["#GTA6", "#GTA6Hindi", "#Lucia"],
)

S["gta6-bonnie-clyde"] = dict(
    title="The REAL Outlaw Couple Behind GTA 6's Jason and Lucia?",
    thumb_text="BONNIE & CLYDE?",
    hook_card="A REAL OUTLAW COUPLE",
    cover_lines=["THE REAL COUPLE", "BONNIE & CLYDE", "BEHIND JASON & LUCIA?"],
    cover_frame={"shot": "extended_look_06943", "f": 0.5, "x": 0.49},   # Lucia in a red bandana mask, eyes clear, robbery (faces list; last cover 24 Nov)
    open="motion",
    experiment="R10-real-crime",
    beats=[
        ("GTA 6's Jason and Lucia were reportedly based on a real outlaw couple.", "CLIP:extended_look_03021", None,
         "curious"),   # 2 Dec storyboard: 00728 (motel bed) swapped for a clean couple shot
        ("In 2022, a Bloomberg source said the leads were styled after Bonnie and Clyde.", "FACT",
         "BLOOMBERG, 2022|BONNIE & CLYDE?", None),
        ("In the 1930s, they travelled America robbing banks and small stores.", "FACT",
         "THE 1930s|BANKS + SMALL STORES", None),
        ("But History says they robbed far more gas stations and grocery stores than banks.",
         "CLIP:extended_look_07238", "MORE STORES THAN BANKS", "surprised"),
        ("Often, the loot was just five or ten dollars.", "CLIP:extended_look_07057", "$5 OR $10", None),
        ("Now remember how the first GTA 6 trailer ends.", "CLIP:extended_look_06860", None, None),
        ("Masks on, walking into a store.", "CLIP:trailer_1_00686", None, None),
        ("A couple on the run, robbing stores. Sound familiar?", "OFFICIAL:vi_Lucia_Caminos_07", None,
         "amused"),
        ("Modern Bonnie and Clyde, or something smarter? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_13", None, None),
    ],
    facts=[
        {"claim": "TechRadar (Callum Bains, 27 Jul 2022) on Bloomberg's report: GTA 6 will 'center around a pair of "
                  "characters styled after the American criminal duo Bonnie and Clyde', according to a source; one lead "
                  "a Latina woman.",
         "sources": ["https://techradar.com/news/gta-6-will-feature-a-female-protagonist-as-part-of-a-bonnie-and-clyde-pair"],
         "main": True},
        {"claim": "History.com (Christopher Klein): Bonnie and Clyde committed 'far more robberies of mom-and-pop gas "
                  "stations and grocery stores than bank heists'; 'Oftentimes, their loot amounted to only $5 or $10.'",
         "sources": ["https://www.history.com/articles/10-things-you-may-not-know-about-bonnie-and-clyde"], "main": True},
        {"claim": "LBC (Kieran Kelly): Bonnie and Clyde, 'a notorious criminal couple who travelled through the United "
                  "States in the 1930s robbing banks and small stores'; GTA 6's first trailer ends 'with Lucia and Jason "
                  "about to a rob a store'.",
         "sources": ["https://www.lbc.co.uk/article/bonnie-clyde-real-life-criminals-inspired-gta-6-vice-city-DWzkcP_2/"],
         "main": True},
    ],
    description="In 2022 Bloomberg's source said GTA 6's leads were styled after Bonnie and Clyde (TechRadar). The real "
                "couple robbed far more gas stations and grocery stores than banks, often for $5 or $10 (History.com) - "
                "and GTA 6's first trailer ends with Jason and Lucia about to rob a store (LBC).\n"
                "Sources: TechRadar (Bloomberg), History.com, LBC.",
    hashtags=["#GTA6", "#GTAVI", "#BonnieAndClyde"],
)

S["gta6-music-best"] = dict(
    title="GTA 6 Has the BEST Music in Gaming History? The Case",
    thumb_text="BEST MUSIC EVER?",
    hook_card="HOT TAKE",
    cover_lines=["THE BEST MUSIC", "IN GAMING HISTORY?", "HERE'S THE CASE"],
    cover_frame={"shot": "trailer_2_00795", "f": 0.5, "x": 0.31},   # Lucia + Jason with drinks at an outdoor bar (faces list; last cover 22 Nov)
    open="motion",
    experiment="R10-hot-take",
    beats=[
        ("Hot take: GTA 6 has the best music any game has ever had.", "CLIP:extended_look_07899", None, "excited"),
        ("Exhibit one: its album just went number one on the Billboard 200.", "OFFICIAL:vi_DreQuan_Priest_04",
         "BILLBOARD 200: NO. 1", None),
        ("No video game soundtrack had ever done that.", "CLIP:extended_look_12606", "A FIRST", None),
        ("Exhibit two: on December 11, Rockstar releases the game's original score.", "FACT",
         "DECEMBER 11|THE ORIGINAL SCORE", None),
        ("It's by Justice, the Grammy-winning French duo.", "FACT", "BY JUSTICE|GRAMMY WINNERS", "surprised"),
        ("Thirty tracks plus bonus tracks: about three hours of music.", "CLIP:extended_look_12735",
         "30 TRACKS, ~3 HOURS", None),
        ("And inside the game, there are 24 radio stations.", "OFFICIAL:vi_Jason_Duval_19", "24 RADIO STATIONS", None),
        ("Best music ever, or does Vice City's 2002 radio still win? Pick a side.", "OFFICIAL:vi_Vice_City_17",
         None, None),
    ],
    facts=[
        {"claim": "Complex (30 Nov 2026, Billboard/Luminate): Grand Theft Auto VI: The Album leads the Billboard 200 "
                  "dated 5 Dec, 'becoming the first video game soundtrack ever to claim the top spot'.",
         "sources": ["https://www.complex.com/music/a/markelibert/gta-6-album-billboard-200-number-one-debut",
                     "https://www.billboard.com/music/chart-beat/gta-6-album-first-game-soundtrack-number-one-billboard-200-1236390682/"],
         "main": True},
        {"claim": "GameRant (Daniel Morris, 26 Nov 2026): Rockstar releases Grand Theft Auto 6: Original Score on 11 Dec "
                  "2026, by 'Justice, a Grammy-winning French duo'; Rockstar: it 'features 30 tracks and a number of bonus "
                  "digital tracks comprising a 3 hour-long suite of material from the game'; the game 'features 24 radio "
                  "stations across Leonida'. Screen Rant (30 Oct 2026): composer Justice (Gaspard Augé and Xavier de "
                  "Rosnay), 30 tracks plus digital bonus tracks.",
         "sources": ["https://gamerant.com/gta-6-original-score-release-december-11-2026/",
                     "https://screenrant.com/gta-6-post-launch-release-plans-december-2026/"], "main": True},
        {"claim": "GTA Vice City 'was released in October 2002 for the PlayStation 2' (Wikipedia). 'Best' here is our "
                  "opinion, said as a hot take, not a sourced claim.",
         "sources": ["https://en.wikipedia.org/wiki/Grand_Theft_Auto:_Vice_City"], "main": False},
    ],
    description="The case for GTA 6's music: its album is the first video game soundtrack ever to top the Billboard 200 "
                "(Billboard/Luminate), Rockstar releases the original score by Grammy-winning duo Justice on 11 December "
                "(30 tracks plus bonus tracks, about 3 hours), and the game has 24 radio stations (GameRant).\n"
                "Sources: Complex, Billboard, GameRant, Screen Rant.",
    hashtags=["#GTA6", "#GTAVI", "#Justice"],
)

S["gta6-pov-jason"] = dict(
    title="POV: You're Jason in GTA 6. Then You Meet LUCIA",
    thumb_text="POV: JASON",
    hook_card="POV: YOU'RE JASON",
    cover_lines=["POV: YOU'RE JASON", "YOU MEET LUCIA", "BEST OR WORST?!"],
    cover_frame={"shot": "extended_look_03869", "f": 0.5, "x": 0.32},   # Jason in a tank top (faces list; not a recent cover)
    open="motion",
    experiment="R10-pov",
    beats=[
        ("POV: you're Jason Duval, and all you want is an easy life.", "CLIP:extended_look_10330", None, "curious"),
        ("But things just keep getting harder.", "OFFICIAL:vi_Jason_Duval_10", None, "serious"),
        ("You grew up around grifters and crooks.", "OFFICIAL:vi_Jason_Duval_14", None, None),
        ("You joined the Army to shake off your troubled teens.", "FACT", "THE ARMY|TO ESCAPE HIS TEENS", None),
        ("Now you're in the Keys, working for local drug runners.",
         "OFFICIAL:vi_ULTIMATE_EDITION_SAFEHOUSE_VEHICLES_01", "THE KEYS", None),
        ("Rockstar says it might be time to try something new.", "OFFICIAL:vi_Jason_Duval_08", None, None),
        ("Then you meet Lucia.", "OFFICIAL:vi_Lucia_Caminos_09", None, "amused"),
        ("Rockstar says she could be the best or worst thing to ever happen to you.",
         "OFFICIAL:vi_Jason_and_Lucia_14", "BEST OR WORST?", None),
        ("So, do you walk away, or ride with her? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_07", None, None),
    ],
    facts=[
        {"claim": "Rockstar's description of Jason (quoted by GamesRadar, 6 May 2025): he 'wants an easy life, but things "
                  "just keep getting harder'; he 'grew up around grifters and crooks'; 'after a stint in the Army trying to "
                  "shake off his troubled teens', 'he found himself in the Keys doing what he knows best, working for "
                  "local drug runners. It might be time to try something new.'; meeting Lucia 'could be the best or worst "
                  "thing to ever happen to him.'",
         "sources": ["https://www.gamesradar.com/games/grand-theft-auto/gta-6s-lucia-and-jason-get-full-names-and-backstories-as-trailer-2-drops-and-rockstar-shares-loads-more-details-about-its-protagonists"],
         "main": True},
    ],
    description="POV: you're Jason Duval. Rockstar's own description: he wants an easy life, but things keep getting "
                "harder; he grew up around grifters and crooks, did a stint in the Army to shake off his troubled teens, "
                "and works for drug runners in the Keys. Meeting Lucia 'could be the best or worst thing to ever happen "
                "to him'.\nSource: Rockstar Games (via GamesRadar).",
    hashtags=["#GTA6", "#GTAVI", "#JasonDuval"],
)


GR_CHARS = "https://www.gamesradar.com/games/grand-theft-auto/rockstar-gives-us-our-best-look-at-the-gta-6-characters-yet-from-a-beer-loving-conspiracy-believing-hermit-to-a-rap-duo-with-a-relentless-social-media-presence"

S["gta6-lucia-using"] = dict(
    # 3 Dec run: R10 couple drama / debate (first run of the format), from Rockstar's own Jason and Lucia pages.
    title="Lucia Might Be USING Jason in GTA 6. Rockstar's Own Words",
    thumb_text="USING JASON?",
    hook_card="IS LUCIA USING JASON?",
    cover_lines=["IS LUCIA JUST", "USING JASON?!", "ROCKSTAR'S WORDS"],
    cover_frame={"shot": "launch_trailer_00670", "f": 0.5, "x": 0.6},   # Jason and Lucia embracing at sunset (faces list; not a cover this week)
    open="motion",
    experiment="R10-couple-drama",
    beats=[
        ("Is Lucia just using Jason? Rockstar's own words make you wonder.", "CLIP:extended_look_07899", None, "curious"),
        ("Her own words: the only thing that matters is who you know and what you got.",
         "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("And Rockstar says a life with Jason could be her way out.", "OFFICIAL:vi_Jason_and_Lucia_03",
         "HER WAY OUT?", "serious"),
        ("She's fresh out of prison, and committed to her plan, no matter what it takes.",
         "OFFICIAL:vi_Lucia_Caminos_05", "NO MATTER WHAT IT TAKES", None),
        ("Now Jason's side. His words: if anything happens, I'm right behind you.", "CLIP:extended_look_10330",
         None, None),
        ("Rockstar says meeting her could be the best or worst thing to ever happen to him.",
         "OFFICIAL:vi_Jason_and_Lucia_13", "BEST OR WORST?", None),
        ("So, true love, or is Lucia using him? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_01", None, "amused"),
    ],
    facts=[
        {"claim": "Rockstar's Lucia page (rockstargames.com/VI/lucia, read 3 Dec 2026): quote 'The only thing that matters "
                  "is who you know and what you got.'; 'A life with Jason could be her way out.'; 'Fresh out of prison and "
                  "ready to change the odds in her favor, Lucia's committed to her plan — no matter what it takes.'",
         "sources": ["https://www.rockstargames.com/VI/lucia"], "main": True},
        {"claim": "Rockstar's Jason page (rockstargames.com/VI/jason, read 3 Dec 2026): quote 'If anything happens, I'm "
                  "right behind you.'; 'Meeting Lucia could be the best or worst thing to ever happen to him.'",
         "sources": ["https://www.rockstargames.com/VI/jason"], "main": True},
    ],
    description="Is Lucia using Jason? Rockstar's own pages: Lucia says 'The only thing that matters is who you know and "
                "what you got', 'a life with Jason could be her way out', and she's committed to her plan 'no matter what "
                "it takes'. Jason: 'If anything happens, I'm right behind you' - and meeting her 'could be the best or "
                "worst thing to ever happen to him'.\nSource: Rockstar Games (rockstargames.com/VI).",
    hashtags=["#GTA6", "#GTAVI", "#Lucia"],
)

S["gta6-cal-dost"] = dict(
    # H1 Hinglish (3 Dec run): 'every friend group has this guy' - Jason's conspiracy friend Cal, in Rockstar's words.
    title="Har Group Mein Ek Aisa DOST Hota Hai: GTA 6 Ka CAL (Hindi)",
    thumb_text="CAL HAMPTON",
    hook_card="JASON KA DOST",
    cover_lines=["JASON KA DOST CAL", "CONSPIRACY KING", "HAR GROUP MEIN EK?!"],
    cover_frame={"image": "img3", "zone": "lower"},   # Cal on a flamingo float (the video's subject; Jason would mislabel him)
    open="motion",
    voice="raunak",
    lang="hinglish",
    experiment="H1-hinglish",
    beats=[
        ("Bhai, Jason ka ek dost hai jo poochta hai: agar internet pe sab sach ho toh?",
         "CLIP:extended_look_07899", None, "curious",   # 3 Dec storyboard: 03021 went dark
         "भाई, Jason का एक दोस्त है जो पूछता है: अगर internet पे सब सच हो तो?"),
        ("Naam hai Cal Hampton, Jason ka dost aur Brian ka saathi.", "OFFICIAL:vi_Cal_Hampton_01", "CAL HAMPTON", None,
         "नाम है Cal Hampton, Jason का दोस्त और Brian का साथी।"),
        ("Rockstar kehta hai, Cal ko sabse safe lagta hai ghar pe.", "OFFICIAL:vi_Cal_Hampton_03", None, None,
         "Rockstar कहता है, Cal को सबसे safe लगता है घर पे।"),
        ("Kuch beers, private browser tabs, aur Coast Guard ki radio pe jaasoosi.", "FACT",
         "BEERS + PRIVATE TABS|COAST GUARD JASOOSI", None,
         "कुछ beers, private browser tabs, और Coast Guard की radio पे जासूसी।"),
        ("Uske hisaab se, aasmaan mein zaroorat se zyada birds perfect formation mein ud rahe hain.", "FACT",
         "BIRDS IN PERFECT|FORMATION?!", "amused",
         "उसके हिसाब से, आसमान में ज़रूरत से ज़्यादा birds perfect formation में उड़ रहे हैं।"),
        ("Aur uska gyaan: psychopaths hi charge mein hain, aadat daal lo.", "OFFICIAL:vi_Cal_Hampton_02", None, None,
         "और उसका ज्ञान: psychopaths ही charge में हैं, आदत डाल लो।"),
        ("Par Jason? Uske plans kaafi bade hain.", "OFFICIAL:vi_Jason_Duval_01", None, "serious",
         "पर Jason? उसके plans काफ़ी बड़े हैं।"),
        ("Cal paagal hai, ya sabse samajhdaar? Apne group ke Cal ko bhejo.", "OFFICIAL:vi_Cal_Hampton_03", None, None,
         "Cal पागल है, या सबसे समझदार? अपने group के Cal को भेजो।"),
    ],
    facts=[
        {"claim": "Rockstar's Cal Hampton page (rockstargames.com/VI/cal, read 3 Dec 2026): 'What if everything on the "
                  "internet was true?'; 'Jason's friend and a fellow associate of Brian's, Cal feels safest hanging at home, "
                  "snooping on Coast Guard comms with a few beers and some private browser tabs open.'; 'There are way too "
                  "many birds flying around in perfect formation.'; 'The psychopaths are in charge. Get used to it.'; "
                  "'Casual paranoia loves company, but his friend Jason has bigger plans.'",
         "sources": ["https://www.rockstargames.com/VI/cal", GR_CHARS], "main": True},
    ],
    description="Har group mein ek aisa dost hota hai - GTA 6 mein woh hai Cal (Hindi). Rockstar's own words: Cal Hampton, "
                "Jason's friend and an associate of Brian's, 'feels safest hanging at home, snooping on Coast Guard comms "
                "with a few beers and some private browser tabs open'. His lines: 'What if everything on the internet was "
                "true?', 'There are way too many birds flying around in perfect formation', 'The psychopaths are in "
                "charge. Get used to it.'\nSource: Rockstar Games (rockstargames.com/VI/cal), GamesRadar.",
    hashtags=["#GTA6", "#GTA6Hindi", "#CalHampton"],
)

S["gta6-jimmy-door"] = dict(
    # 3 Dec run: R10 jaw-drop secret, older GTA (the proven send winner, F41), told with the footage we have.
    title="Michael's SON Is in GTA 6. You Can Turn Him AWAY",
    thumb_text="JIMMY IS BACK",
    hook_card="MICHAEL'S SON IS BACK",
    cover_lines=["MICHAEL'S SON JIMMY", "TURN HIM AWAY?!", "AT YOUR CLUB DOOR"],
    cover_frame={"image": "img3", "zone": "lower"},   # Jason and Lucia in a neon club (the scene of the story)
    open="motion",
    experiment="R10-jaw-drop-older-gta",
    beats=[
        ("In GTA 6, you can turn Michael's son away at the door.", "CLIP:extended_look_10132", None, "excited"),
        ("Yes, Jimmy De Santa, Michael's son from GTA 5.", "FACT", "JIMMY DE SANTA|MICHAEL'S SON, GTA 5", "surprised"),
        ("Michael was one of GTA 5's three playable heroes.", "OFFICIAL:v_9ca23774eb", None, None),
        ("In chapter four, Jason and Lucia work security at a Vice City club.", "OFFICIAL:vi_Jason_and_Lucia_14",
         None, None),
        ("Then Jimmy walks up, hoping for a VIP spot.", "FACT", "JIMMY WANTS|A VIP SPOT", None),
        ("He's a rich-kid influencer now, with a crypto-bro look.", "FACT", "RICH-KID INFLUENCER|CRYPTO-BRO LOOK",
         "amused"),
        ("And you decide: let him in, or turn him away.", "OFFICIAL:vi_Lucia_Caminos_03", "LET HIM IN?", None),
        ("GameRant says either way, you won't see him again.", "OFFICIAL:vi_Jason_and_Lucia_07", None, None),
        # 3 Dec storyboard: a stranger at a club door (10510) and Boobie Ike (Ike_02) would read as Jimmy
        ("So, does Michael's son get in? Pick a side.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
    ],
    facts=[
        {"claim": "GTABase (Taimoor Zia, 25 Nov 2026): Jimmy De Santa, Michael's son from GTA 5, makes a small cameo in "
                  "the Chapter 4 mission 'Headliners'; Jason and Lucia are working as security for a club and the player "
                  "can choose to accept or reject Jimmy's entry; either choice has no effect; he has curly hair and a "
                  "light mustache, a 'crypto bro' look.",
         "sources": ["https://www.gtabase.com/gta-6/articles/all-returning-characters-from-past-games-in-gta-6"],
         "main": True},
        {"claim": "GameRant (Jake Fillery, 20 Nov 2026): Jimmy appears in the Chapter 4 main mission 'Headliners', where "
                  "Jason and Lucia guard a club; he can be admitted or turned away, and you won't see him again either "
                  "way.",
         "sources": ["https://gamerant.com/gta-6-all-returning-characters/"], "main": True},
        {"claim": "BoostBase (21 Nov 2026, updated 27 Nov): the club is the Jack of Hearts in Vice City; Jimmy plays a "
                  "rich kid influencer who shows up in the crowd hoping for a VIP spot; it is his only scene.",
         "sources": ["https://www.boostbasegg.com/gta-6/guides/jimmy-de-santa"], "main": False},
        {"claim": "GTA V (2013) has three playable protagonists: Michael De Santa, Franklin Clinton and Trevor Philips "
                  "(Wikipedia).",
         "sources": ["https://en.wikipedia.org/wiki/Grand_Theft_Auto_V"], "main": False},
    ],
    description="Michael's son Jimmy De Santa from GTA 5 is in GTA 6. In the Chapter 4 mission 'Headliners', Jason and "
                "Lucia work security at a Vice City club, Jimmy - now a rich-kid influencer - wants a VIP spot, and you "
                "choose to let him in or turn him away (GTABase, GameRant). Either way, you won't see him again.\n"
                "Sources: GTABase, GameRant, BoostBase.",
    hashtags=["#GTA6", "#GTAV", "#JimmyDeSanta"],
)

S["gta6-downgrade"] = dict(
    # 3 Dec run: R10 Rockstar vs fans, with a verdict (Kotaku on Digital Foundry, 2 Dec 2026).
    title="GTA 6's 'DOWNGRADE' Was Just the Weather. Digital Foundry Checked",
    thumb_text="DOWNGRADED?",
    hook_card="DOWNGRADE?",
    cover_lines=["FANS CRIED", "DOWNGRADE", "THE TRUTH IS WEIRDER"],
    cover_frame={"shot": "trailer_2_01418", "f": 0.5, "x": 0.42},   # Jason on a motorbike, plane beside him, sunny (faces list; not a cover this week)
    open="motion",
    experiment="R10-rockstar-vs-fans",
    beats=[
        ("Fans said a GTA 6 patch made the game look worse. It didn't.", "CLIP:extended_look_10387", None, "curious"),   # 3 Dec storyboard: 11609 opened on a stranger
        ("They posted before and after shots: worse shadows, textures, hair, even fewer people.",
         "CLIP:extended_look_07446", "FEWER PEOPLE?", None),
        ("So Digital Foundry tested launch footage against the patched game.", "FACT",
         "DIGITAL FOUNDRY|BEFORE VS AFTER", None),
        ("Their verdict: shadows are the same, image quality is the same. What changed? The weather.",
         "CLIP:extended_look_07501", "SAME SHADOWS", "serious"),   # 3 Dec storyboard: trailer_1_00499 shows a strip-club caption
        ("At launch, the weather got stuck. The patch fixed it.", "FACT", "WEATHER WAS STUCK|PATCH FIXED IT", None),
        ("Clouds changed the shadows, colours and light.", "FACT", "CLOUDS CHANGED|LIGHT + SHADOWS", None),
        ("When the sun came back, so did the launch look.", "CLIP:extended_look_10833", None, "surprised"),
        ("So, real downgrade, or did fans forget it rains in Vice City? Pick a side.",
         "OFFICIAL:vi_Jason_and_Lucia_09", None, "amused"),
    ],
    facts=[
        {"claim": "Kotaku (John Walker, 2 Dec 2026): social media users alleged patches reduced textures, pop-in, shadows, "
                  "hair, traffic and crowd density and image quality, comparing before/after screenshots and footage. "
                  "Digital Foundry compared launch footage on PS5 Pro, PS5 and Xbox Series X with patched versions: "
                  "'Shadows are the same, RTGI is the same, image quality is the same'; the one real difference was the "
                  "weather - the launch build wasn't changing weather properly and the patch fixed it; cloudier "
                  "conditions made shadows, colours and lighting look different, and the sun returning restored the "
                  "original look. Patch note: 'Fixed an issue that resulted in the weather not changing for extended "
                  "periods.'",
         "sources": ["https://kotaku.com/gta-6-downgrade-conspirators-digital-foundry-patch-notes-rockstar-2001002593"],
         "main": True},
        {"claim": "Vice City is GTA 6's Miami-inspired city in the state of Leonida, Rockstar's version of Florida "
                  "(rockstargames.com/VI). 'Did fans forget it rains' is a joke question, not a claim.",
         "sources": ["https://www.rockstargames.com/VI"], "main": False},
    ],
    description="Did a GTA 6 patch downgrade the graphics? Digital Foundry compared launch footage with the patched game "
                "on PS5, PS5 Pro and Xbox Series X: 'Shadows are the same, RTGI is the same, image quality is the same.' "
                "The real change was the weather: at launch it got stuck, the patch fixed it, and cloudy skies made the "
                "game look different (Kotaku, 2 Dec 2026).\nSource: Kotaku (Digital Foundry).",
    hashtags=["#GTA6", "#GTAVI", "#DigitalFoundry"],
)

S["gta6-settings-stop"] = dict(
    # 3 Dec run: R10 "you're playing GTA 6 wrong" (Kotaku's settings list, 2 Dec 2026); each setting over footage of it.
    title="STOP Playing GTA 6 Until You Change These SETTINGS",
    thumb_text="CHANGE THESE",
    hook_card="STOP PLAYING",
    cover_lines=["STOP PLAYING AND", "CHANGE THESE", "6 SETTINGS FIRST"],
    cover_frame={"shot": "trailer_2_00188", "f": 0.2, "x": 0.54},   # Jason shirtless at his stilt house (faces list; not a cover this week)
    open="motion",
    experiment="R10-playing-it-wrong",
    beats=[
        ("Stop. Change these GTA 6 settings before you play another minute.", "CLIP:extended_look_03869", None,
         "serious"),
        ("Kotaku says the aim settings are basically the game's difficulty slider.", "FACT",
         "AIM SETTINGS =|DIFFICULTY SLIDER", None),
        ("First, turn on auto equip helmet. Kotaku's reason: safety first.", "CLIP:launch_trailer_00469",
         "AUTO HELMET: ON", None),
        ("Then switch on the compass. Kotaku says it helps without babying you.", "CLIP:extended_look_07501",
         "COMPASS: ON", None),
        ("Make the minimap icons bigger, so you're not squinting all day.", "CLIP:extended_look_11192",
         "BIGGER MAP ICONS", None),
        ("Fishing hurting your thumb? Swap the stick spin for button taps.", "OFFICIAL:vi_Jason_Duval_03",
         "FISHING: TAP, NOT SPIN", "amused"),
        ("And fix the safe zone, so your TV doesn't cut off the edges.", "FACT", "SAFE ZONE|FIT YOUR TV", None),
        ("Settings first, or straight into the chaos? Pick a side.", "OFFICIAL:vi_Jason_Duval_02", None, None),
    ],
    facts=[
        {"claim": "Kotaku (2 Dec 2026), 'Stop Playing Now And Change These GTA 6 Settings Before You Do Anything Else': "
                  "targeting and aim assist are 'essentially GTA VI's equivalent of a difficulty slider'; turn on auto "
                  "equip helmet ('Safety first'); turn on the compass, ideally Dynamic ('super helpful in navigation "
                  "without making it feel like the game's babying you'); make minimap icons bigger (no squinting); "
                  "accessibility button presses can switch fishing from rotating the R stick to rapidly pressing a button "
                  "(the default 'hurt my thumb'); adjust the safe zone so the edges aren't hidden beyond the TV's edges.",
         "sources": ["https://kotaku.com/stop-playing-now-and-change-these-gta-6-settings-before-you-do-anything-else-2001002685"],
         "main": True},
    ],
    description="Kotaku's GTA 6 settings to change first: aim assist (basically the difficulty slider), auto equip helmet, "
                "the compass, bigger minimap icons, button taps instead of stick spins for fishing, and the safe zone so "
                "your TV doesn't cut off the edges.\nSource: Kotaku (2 Dec 2026).",
    hashtags=["#GTA6", "#GTAVI", "#GTA6Tips"],
)


# ---- 5 Dec 2026 batch (written in the 4 Dec run; R11: 4 of 5 about the real people behind Jason and Lucia or the
# couple itself; R10: 5 different formats; E9 part 1 starts; 120-150 words for English, F41) ----
VICE_MANNI = "https://www.vice.com/en/article/gta-6s-lucia-actress-breaks-her-silence-following-the-games-record-breaking-launch/"
TGA26 = "https://www.dexerto.com/gaming/the-game-awards-2026-3428374"
LAD_CAST = "https://www.ladbible.com/entertainment/gaming/gta-6-370491-20261119"
SCMP_CAST = ("https://www.scmp.com/magazines/style/people/icons-influencers/article/3375613/meet-voice-actors-behind-"
             "jason-and-lucia-grand-theft-auto-vi-dylan-rourke-and-manni-l-perez")
GI_ROMANCE = "https://gameinformer.com/exclusive-interview/2026/11/18/behind-the-romance-rockstar-talks-gtavis-jason-and-lucia"
GR_ARTHUR = ("https://www.gamesradar.com/games/grand-theft-auto/rockstar-wants-gta-6s-jason-and-lucia-to-inspire-the-same-"
             "sort-of-emotional-connection-that-red-dead-redemption-2-fans-had-with-arthur/")

S["gta6-manni-decade"] = dict(
    # 4 Dec run: R10 hot take on the real person behind Lucia (F42: the actress videos are our best on YouTube).
    title="Lucia's Actress Gave GTA 6 Nearly a DECADE. Now She May WIN",
    thumb_text="NEARLY A DECADE",
    hook_card="LUCIA'S ACTRESS",
    cover_lines=["LUCIA'S ACTRESS GAVE", "NEARLY A DECADE", "NOW VS JAMES BOND?!"],
    cover_frame={"image": "img2", "zone": "lower"},   # vi_Lucia_Caminos_02: Lucia at a rooftop pool, face big and lit (shotframes 4 Dec)
    headline="Lucia's actress spent almost a decade on this role",
    open="motion",
    experiment="R10-hot-take",
    beats=[
        ("Lucia's actress, Manni Perez, says she spent almost a decade bringing Lucia to life.",
         "CLIP:extended_look_10387", None, "surprised"),
        ("She said it on Instagram on Thanksgiving, a week after GTA 6 came out.", "OFFICIAL:vi_Lucia_Caminos_02",
         None, None),
        ("She also said she's beyond grateful that Lucia is now part of fans' lives.", "OFFICIAL:vi_Lucia_Caminos_09",
         "BEYOND GRATEFUL", "warm"),
        ("That means she started years before the first trailer came out.", "OFFICIAL:vi_Lucia_Caminos_05",
         "FIRST TRAILER: 2023", None),
        ("And her very first credit? A tiny GTA 5 part called Clubber 2.", "OFFICIAL:v_c670974867",
         "GTA 5: 'CLUBBER 2'", "amused"),
        ("Now she's nominated for Best Performance at The Game Awards.", "OFFICIAL:vi_ULTIMATE_EDITION_GOODTIME_GEAR_01",
         "BEST PERFORMANCE", "excited"),   # 4 Dec storyboard: 09026 dark at b4; party shot (Caminos_06) swapped out
        ("The show is on December 10, and one of her rivals is James Bond himself, from 007 First Light.", "FACT",
         "VS JAMES BOND|007 FIRST LIGHT", None),
        ("She's also up against the stars of Marvel's Wolverine, Resident Evil Requiem and Saros.", "FACT",
         "VS WOLVERINE|RESIDENT EVIL|SAROS", None),
        ("My hot take: she deserves it. Nearly ten years for one role is real dedication.",
         "OFFICIAL:vi_Lucia_Caminos_07", "MY HOT TAKE", "serious"),
        ("So, does Lucia beat James Bond on December 10? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_03", None, None),
    ],
    facts=[
        {"claim": "Vice (Brianne Garbutt, 30 Nov 2026): Manni L. Perez, who plays Lucia Caminos, posted an Instagram Story "
                  "on Thanksgiving Day, a week after GTA 6 launched on November 19: 'I've dedicated almost a decade to "
                  "bringing Lucia to life'; she said she was 'beyond grateful' that Lucia could now be part of GTA fans' "
                  "lives. Her performance earned a Best Performance nomination at the 2026 Game Awards.",
         "sources": [VICE_MANNI], "main": True},
        {"claim": "Dexerto (17 Nov 2026): The Game Awards 2026 take place on December 10. Best Performance nominees: "
                  "Angela Sant'Albano (Resident Evil Requiem), Liam McIntyre (Marvel's Wolverine), Manni L. Perez "
                  "(Grand Theft Auto 6), Patrick Gibson (007 First Light), Rahul Kohli (Saros). Vice: Patrick Gibson "
                  "plays James Bond in 007 First Light.",
         "sources": [TGA26, VICE_MANNI], "main": True},
        {"claim": "LADbible (19 Nov 2026): Manni L. Perez's first official credit on IMDb was 'Clubber 2' in GTA V.",
         "sources": [LAD_CAST], "main": True},
        {"claim": "GTA 6's first trailer was released in December 2023 (almost a decade before Nov 2026 = about 2017).",
         "sources": ["https://www.videogameschronicle.com/news/the-gta-6-trailer-has-allegedly-leaked-online/"],
         "main": False},
        {"claim": "'She deserves it' and 'real dedication' are our opinion (hot take), said as opinion.",
         "sources": [VICE_MANNI], "main": False},
    ],
    description="Lucia's actress Manni L. Perez says she dedicated almost a decade to bringing Lucia to life (Instagram, "
                "Thanksgiving 2026, via Vice). Her first credit was 'Clubber 2' in GTA 5. Now she's nominated for Best "
                "Performance at The Game Awards on December 10, against 007 First Light's James Bond (Patrick Gibson), "
                "Marvel's Wolverine, Resident Evil Requiem and Saros.\nSources: Vice, Dexerto, LADbible.",
    hashtags=["#GTA6", "#LuciaCaminos", "#TheGameAwards"],
)

S["gta6-arthur-dil"] = dict(
    # H1 Hinglish (4 Dec run): Rockstar wants Jason and Lucia to feel like Red Dead 2's Arthur (RDR2 is huge in India).
    title="GTA 6 Ke Jason-Lucia Mein ARTHUR Wala DIL (Hindi)",
    thumb_text="AGLA ARTHUR",
    hook_card="ROCKSTAR KA PLAN",
    cover_lines=["ROCKSTAR KA PLAN", "AGLA ARTHUR?!", "JASON-LUCIA MEIN"],
    cover_frame={"shot": "trailer_1_00084", "f": 0.6, "x": 0.5},   # Lucia in prison orange, face clear at f 0.5-0.8 (shotframes 4 Dec)
    open="motion",
    voice="raunak",
    lang="hinglish",
    experiment="H1-hinglish",
    beats=[
        ("Rockstar chahta hai tum Jason-Lucia se Arthur Morgan jaisa connection feel karo.",
         "CLIP:extended_look_10132", None, "excited",
         "Rockstar चाहता है तुम Jason-Lucia से Arthur Morgan जैसा connection feel करो।"),
        ("Haan, Red Dead Redemption 2 ka Arthur, jisse log dil se jud gaye the.", "FACT",
         "ARTHUR MORGAN|RED DEAD 2", None,
         "हाँ, Red Dead Redemption 2 का Arthur, जिससे लोग दिल से जुड़ गए थे।"),
        ("Yeh kaha Rob Nelson ne, jo Rockstar North ke co-studio head hain.", "OFFICIAL:vi_Vice_City_10",
         "ROB NELSON, ROCKSTAR", None,
         "यह कहा Rob Nelson ने, जो Rockstar North के co-studio head हैं।"),
        ("Woh Red Dead 2 wali depth GTA 6 mein laana chahte the.", "OFFICIAL:vi_Jason_and_Lucia_01", None, None,
         "वो Red Dead 2 वाली depth GTA 6 में लाना चाहते थे।"),
        ("Aur GTA 5 ki tarah, multiple heroes wala idea bhi wapas aaya.", "OFFICIAL:v_9ca23774eb",
         "GTA 5: 3 HEROES", None,
         "और GTA 5 की तरह, multiple heroes वाला idea भी वापस आया।"),
        ("Unka example suno: ek hero mushkil mein hai, aur tum switch karke doosre ko khelte ho.",
         "OFFICIAL:vi_Jason_and_Lucia_07", None, "serious",
         "उनका example सुनो: एक hero मुश्किल में है, और तुम switch करके दूसरे को खेलते हो।"),
        ("Ab tumhe uski awaaz bhi sunai nahi deti.", "OFFICIAL:vi_Jason_Duval_10", None, None,
         "अब तुम्हें उसकी आवाज़ भी सुनाई नहीं देती।"),
        ("Nelson ke words mein: it's the feeling of concern. Yaani, fikar.", "OFFICIAL:vi_Lucia_Caminos_10",
         "THE FEELING OF CONCERN", None,
         "Nelson के words में: it's the feeling of concern. यानी, फ़िक्र।"),
        ("Yahi feeling Arthur ke saath thi, aur ab Rockstar ise Jason-Lucia mein chahta hai.",
         "OFFICIAL:vi_Jason_and_Lucia_13", None, None,
         "यही feeling Arthur के साथ थी, और अब Rockstar इसे Jason-Lucia में चाहता है।"),
        ("Toh bolo: Jason-Lucia Arthur ko beat karenge, ya Arthur hi king rahega? Comment karo.",
         "OFFICIAL:vi_Jason_and_Lucia_09", None, "amused",
         "तो बोलो: Jason-Lucia Arthur को beat करेंगे, या Arthur ही king रहेगा? Comment करो।"),
    ],
    facts=[
        {"claim": "GamesRadar (Scott McCrae, 13 Sep 2026) on Rob Nelson, co-studio head of Rockstar North, interviewed by "
                  "TroisCouleurs: 'We wanted to take the depth that we were able to add into the world of Red Dead "
                  "Redemption 2'; 'this sort of emotional connection that people end up having with Arthur.'; 'We knew we "
                  "wanted to come back and continue playing with the idea of multiple protagonists'; 'when you see her get "
                  "thrown down the stairs and then you switch to him, and you can't hear her,' 'it's the feeling of "
                  "concern.' (The article does not name who is thrown; the script says 'one hero'.)",
         "sources": [GR_ARTHUR], "main": True},
        {"claim": "GTA V (2013) has three playable protagonists: Michael, Franklin and Trevor (Wikipedia).",
         "sources": ["https://en.wikipedia.org/wiki/Grand_Theft_Auto_V"], "main": False},
    ],
    description="Rockstar ka plan: Jason aur Lucia se Arthur Morgan jaisa connection. Rob Nelson (co-studio head, Rockstar "
                "North, to TroisCouleurs via GamesRadar): 'We wanted to take the depth that we were able to add into the "
                "world of Red Dead Redemption 2' and 'this sort of emotional connection that people end up having with "
                "Arthur.' On switching between the two heroes: 'it's the feeling of concern.'\nSource: GamesRadar.",
    hashtags=["#GTA6", "#GTA6Hindi", "#ArthurMorgan"],
)

S["gta6-just-friends"] = dict(
    # 4 Dec run: E9 "Part 2 tomorrow" PART 1 (series cliffhanger, R10). Part 2 (6 Dec, 17:00 UTC) opens on what this
    # showed and pays it off with Rupert Humphries' answer (Game Informer): "people we could like, care about, and root
    # for", the actors' "natural chemistry", "human connection is better than division".
    title="Jason and Lucia Can Stay JUST FRIENDS in GTA 6",
    thumb_text="JUST FRIENDS?",
    hook_card="JUST FRIENDS?",
    cover_lines=["JASON AND LUCIA", "JUST FRIENDS?!", "ROCKSTAR EXPLAINS"],
    cover_frame={"shot": "extended_look_10081", "f": 0.2, "x": 0.55},   # Jason's face by the van, Lucia beside (shotframes 4 Dec)
    headline='Jason and Lucia can stay just friends',
    open="motion",
    experiment="E9-part1",
    beats=[
        ("Jason and Lucia can stay just friends, Rockstar says.", "CLIP:extended_look_03869", None, "curious"),
        ("Game Informer asked four Rockstar leads about the couple.", "OFFICIAL:vi_Vice_City_11", None, None),
        ("Senior design director Luke Howard said their baseline is amicable, if just platonic.",
         "OFFICIAL:vi_Vice_City_10", "LUKE HOWARD, ROCKSTAR", None),
        ("Narrative boss Rupert Humphries said the relationship side is there if a player wants to engage in it.",
         "OFFICIAL:vi_Vice_City_15", "R. HUMPHRIES, ROCKSTAR", None),
        ("So the love story is yours to build, or to skip.", "OFFICIAL:vi_Jason_and_Lucia_13", "BUILD IT OR SKIP IT",
         "amused"),
        ("But here's the strange part.", "CLIP:trailer_2_00795", None, "curious"),
        ("Stephen Donkin, Rockstar's VP of design, said their relationship was there from very early in development.",
         "OFFICIAL:vi_Jason_and_Lucia_01", "FROM VERY EARLY", None),
        ("So if the romance is optional, why build the whole game around a couple?", "OFFICIAL:vi_Jason_and_Lucia_09",
         "WHY A COUPLE?", "serious"),
        ("Rockstar's narrative boss answered that in one line, and it's not what you'd guess.",
         "OFFICIAL:vi_Vice_City_08", None, None),
        ("Lovers or just partners, how will you play them? Part 2 tomorrow, same time.",
         "OFFICIAL:vi_ULTIMATE_EDITION_02", None, None),
    ],
    facts=[
        {"claim": "Game Informer (Matt Miller, 18-19 Nov 2026, 'Behind The Romance: Rockstar Talks GTA VI's Jason And "
                  "Lucia') interviewed Stephen Donkin (VP of Design), Katie Pica (Design Director), Luke Howard (Senior "
                  "Design Director: Missions & Visualization) and Rupert Humphries (SVP of Narrative). Howard: 'to tell "
                  "the story of Jason and Lucia with a base line relationship where they are amicable, if just "
                  "platonic'. Humphries: 'the relationship aspect of this story is there if a player wants to engage in "
                  "it'. Donkin: 'The dual protagonists and the relationship between the two of them was there from very "
                  "early in development'. Humphries (for part 2): 'We wanted them to be people we could like, care about, "
                  "and root for.'; 'the message that human connection is better than division.'",
         "sources": [GI_ROMANCE], "main": True},
    ],
    description="Can Jason and Lucia stay just friends in GTA 6? Rockstar told Game Informer their baseline relationship is "
                "'amicable, if just platonic' (Luke Howard) and the relationship side 'is there if a player wants to "
                "engage in it' (Rupert Humphries) - yet the pair was there 'from very early in development' (Stephen "
                "Donkin). So why a couple at all? Part 2 tomorrow.\nSource: Game Informer.",
    hashtags=["#GTA6", "#GTAVI", "#JasonAndLucia"],
)

S["gta6-dylan-bro"] = dict(
    # 4 Dec run: R10 jaw-drop secret about the real person behind Jason (R11: the real people behind the characters).
    title="GTA 6's JASON Started as a Nameless BRO on TV",
    thumb_text="BRO 1",
    hook_card="JASON'S ACTOR",
    cover_lines=["JASON'S ACTOR", "STARTED AS BRO 1", "NOW HE'S JASON?!"],
    cover_frame={"image": "img2", "zone": "lower"},   # vi_Jason_Duval_02: Jason leaning out of a car window, sunny (F31 preview)
    headline='Jason\'s actor started out as "Bro 1"',
    open="motion",
    experiment="R10-jaw-drop-secret",
    beats=[
        ("Jason's actor started out as Bro 1.", "CLIP:trailer_2_01418", None, "excited"),
        ("His name is Dylan Rourke, and Bro 1 was his first screen role, on the TV show Shooter.",
         "OFFICIAL:vi_Jason_Duval_02", "DYLAN ROURKE", "amused"),
        ("Then came one-episode parts on Modern Family and Grey's Anatomy.", "FACT", "MODERN FAMILY|GREY'S ANATOMY",
         None),
        ("He also trained in comedy, at The Groundlings, Second City and the Upright Citizens Brigade.", "FACT",
         "TRAINED IN COMEDY|GROUNDLINGS + UCB", None),
        ("His main TV role: three episodes as an EMT on Station 19.", "CLIP:extended_look_10330",
         "STATION 19: AN EMT", None),
        ("Then he became Jason Duval, one of GTA 6's two leads, in his first ever video game.",
         "OFFICIAL:vi_Jason_and_Lucia_01", "FIRST VIDEO GAME", "surprised"),
        ("When he revealed the role on Instagram, his followers reportedly jumped from about 10,000 to over 52,000 "
         "in a day.", "FACT", "10K TO 52K|IN ONE DAY", None),
        ("His message to fans: keep fighting for what you love, stay humble.", "OFFICIAL:vi_Jason_Duval_15", None,
         "serious"),
        ("From Bro 1 to Jason Duval. Did he nail it? Pick a side.", "OFFICIAL:vi_Jason_Duval_02", None, None),   # 4 Dec storyboard: Duval_01 shows a pistol
    ],
    facts=[
        {"claim": "LADbible (Michael Slavin, 19 Nov 2026): Dylan Rourke plays Jason Duval; his first on-screen appearance "
                  "was in the 2018 TV show Shooter as 'Bro 1'; his most significant previous role was a three-episode arc "
                  "as an EMT on ABC's Station 19; one-episode appearances on Modern Family and Grey's Anatomy; his "
                  "Instagram following reportedly rose from about 10,000 to over 52,000 in 24 hours; his statement: "
                  "'So much learned and so much to learn, keep fighting for what you love, stay humble.'",
         "sources": [LAD_CAST], "main": True},
        {"claim": "SCMP (Nov 2026): Dylan Rourke trained in improvisational and sketch comedy with The Groundlings, Second "
                  "City and Upright Citizens Brigade.",
         "sources": [SCMP_CAST], "main": True},
        {"claim": "ScreenRant (19 Nov 2026): GTA 6 is Dylan Rourke's video game debut. GTA 6 has two leads, Jason and Lucia.",
         "sources": ["https://screenrant.com/gta-6-cast-voice-actors/"], "main": True},
    ],
    description="Jason's actor Dylan Rourke started on TV as 'Bro 1' in Shooter (2018), then had one-episode parts on "
                "Modern Family and Grey's Anatomy and a three-episode arc as an EMT on Station 19. He trained in comedy "
                "(The Groundlings, Second City, UCB). GTA 6 is his first video game; his Instagram reportedly went from "
                "about 10,000 to over 52,000 followers in a day.\nSources: LADbible, SCMP, ScreenRant.",
    hashtags=["#GTA6", "#JasonDuval", "#DylanRourke"],
)

S["gta6-wrong-actress"] = dict(
    # 4 Dec run: R10 myth test with a verdict, about the real people behind Lucia (R11).
    title="Fans Named the WRONG Actress as GTA 6's Lucia",
    thumb_text="WRONG ACTRESS",
    hook_card="FANS WERE SURE",
    cover_lines=["FANS WERE SURE", "WRONG ACTRESS", "BUT THE CLUES FIT?!"],
    cover_frame={"shot": "extended_look_09026", "f": 0.5, "x": 0.58},   # Lucia driving, face clear (shotframes 4 Dec)
    headline='Fans named the wrong actress as Lucia',
    open="motion",
    experiment="R10-myth-test",
    beats=[
        ("Fans were sure they'd found Lucia's real actress. They were wrong.", "CLIP:extended_look_10196", None,
         "curious"),
        ("Back in 2023, the name going around on X was Ana Esposito.", "FACT", "THE FAN PICK|ANA ESPOSITO", None),
        ("Their clues: she looked like Lucia, she's based in New York, and she'd been on Law and Order.",
         "OFFICIAL:vi_Lucia_Caminos_10", "THE CLUES", None),
        ("Fans said she had no social media, maybe because of a strict NDA.", "FACT",
         "NO SOCIAL MEDIA|A STRICT NDA?", None),   # 4 Dec storyboard: a line about Ana must not sit on Lucia alone
        ("Some even compared her voice to Lucia's in the trailer.", "CLIP:extended_look_07899", None, None),
        ("Then, in November 2026, The Game Awards named the real Lucia: Manni L. Perez.",
         "OFFICIAL:vi_Lucia_Caminos_09", "LUCIA: MANNI L. PEREZ", "surprised"),
        ("Verdict: myth busted. Ana Esposito was not Lucia.", "FACT", "VERDICT:|MYTH BUSTED", "serious"),
        ("But here's the wild part: the fans' clues fit Manni too.", "OFFICIAL:vi_Lucia_Caminos_08", None, "amused"),
        ("She's from New York, and she was on Law and Order: SVU.", "OFFICIAL:vi_Lucia_Caminos_05",
         "NEW YORK + SVU", None),
        ("Right clues, wrong actress. Were the fans close, or way off? Pick a side.",
         "OFFICIAL:vi_ULTIMATE_EDITION_01", None, None),
    ],
    facts=[
        {"claim": "Sportskeeda: from December 24, 2023, fans on X speculated that actress Ana Esposito plays Lucia, citing "
                  "her resemblance to the trailer character, her New York base, having no social media (possibly due to "
                  "a strict NDA), her Law & Order credits, and a voice comparison. Unconfirmed: she 'has not been "
                  "confirmed to be involved in Grand Theft Auto 6.'",
         "sources": ["https://www.sportskeeda.com/gta/news-gta-6-fans-believe-actress-ana-esposito-lucia-make-side-by-side-comparisons-1"],
         "main": True},
        {"claim": "Dexerto (17 Nov 2026): The Game Awards 2026 Best Performance nominees include Manni L. Perez for Grand "
                  "Theft Auto 6 (Lucia). LADbible (19 Nov 2026): Perez was revealed as Lucia that week through the "
                  "nomination; she is from New York City and played a young survivor and boxer on Law & Order: SVU.",
         "sources": [TGA26, LAD_CAST], "main": True},
        {"claim": "Verdict: Lucia is played by Manni L. Perez, so the Ana Esposito theory was wrong (Vice, 30 Nov 2026).",
         "sources": [VICE_MANNI], "main": False},
    ],
    description="In December 2023, fans were sure GTA 6's Lucia was played by Ana Esposito: the look, New York, Law & "
                "Order, no social media (Sportskeeda). Myth busted: The Game Awards nomination named the real Lucia, "
                "Manni L. Perez - who is also from New York and was on Law & Order: SVU.\nSources: Sportskeeda, Dexerto, "
                "LADbible, Vice.",
    hashtags=["#GTA6", "#LuciaCaminos", "#MannILPerez"],
)

# ---- M1 memes (4 Dec 2026, owner: "pathetic ... be ruthless, aggressive"). Benchmark: launch week's second most-viewed
# GTA 6 TikTok (15.9M views, 204k shares) was a 5 s clip with one relatable line on top; our 83 narrated explainers all
# stopped at ~1,100 with 0.16 % shares. A meme is a joke, not a fact claim: the clip must show what the line says, no
# claim about the game we cannot back, no sexual angle. Beat words are only for timing (equal word counts = equal time).
S["gta6-meme-you-pick"] = dict(
    title="Jason and Lucia Picking a Place to Eat in GTA 6",
    thumb_text="YOU PICK",
    hook_card="YOU PICK",
    cover_lines=["\"I DON'T CARE,", "YOU PICK\"", "EVERY COUPLE EVER"],
    cover_frame={"shot": "extended_look_07899", "f": 0.3, "x": 0.5},   # Lucia and Jason side by side in the parked car
    open="motion",
    experiment="M1-meme",
    format="meme",
    seconds=8,
    text_y=1020,   # 4 Dec real render: at the top the box hid both faces (they sit high in this clip)
    meme_text="us after 45 minutes of \"i don't care, you pick\"",
    beats=[("waiting in the car", "CLIP:extended_look_07899", None, None)],
    facts=[],
    description="Jason and Lucia after 45 minutes of \"I don't care, you pick.\" Send this to the one who never picks.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GTA6Memes"],
)

S["gta6-meme-date-lucia"] = dict(
    title="Your Man Is Just Playing GTA 6. Meanwhile, Lucia",
    thumb_text="JUST PLAYING",
    hook_card="JUST PLAYING",
    cover_lines=["HE'S \"JUST PLAYING\"", "BUT IT'S ANOTHER", "DATE WITH LUCIA"],
    cover_frame={"shot": "extended_look_10196", "f": 0.5, "x": 0.5},   # Lucia close-up, face clear (R3 faces list)
    open="motion",
    experiment="M1-meme",
    format="meme",
    seconds=8,
    text_y=1150,   # 5 Dec dry render: at the top the box hid Lucia's face at the bar
    meme_text="your man says he's \"just playing GTA 6\" but this is his 4th date with Lucia this week",
    beats=[("drinks at the bar", "CLIP:trailer_2_00795", None, None),
           ("jet ski on waves", "CLIP:trailer_2_01400", None, None),
           ("close up of Lucia", "CLIP:free_95zY2c2IKxg_04469", None, None)],   # 5 Dec: gameplay (unimpressed look); 10196 opens wrong-actress the same day
    facts=[],
    description="He's \"just playing GTA 6.\" Send this to him.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTA6Memes"],
)

S["gta6-meme-five-minutes"] = dict(
    # 4 Dec 2026: the first Short on REAL GAMEPLAY (owner: "use their videos for real clips"): Ftug's free-to-use
    # footage of Lucia trying on sunglasses in a Vice City clothing store (assets/free/sources.json; credited).
    title="Lucia Picking Sunglasses in GTA 6 Is Literally Me",
    thumb_text="5 MINUTES",
    hook_card="5 MINUTES",
    cover_lines=["\"JUST 5 MINUTES\"", "SUNGLASSES", "SHOPPING WITH LUCIA"],
    cover_frame={"shot": "free_95zY2c2IKxg_04687", "f": 0.5, "x": 0.35},   # Lucia posing in shades (4 Dec render: the close-up put the logo over her face)
    open="motion",
    experiment="M1-meme-gameplay",
    format="meme",
    seconds=9,
    text_y=250,
    meme_text="me: \"i'll be 5 minutes\"\nalso me, trying on every pair of sunglasses in GTA 6:",
    beats=[("white pair here", "CLIP:free_95zY2c2IKxg_04169", None, None),
           ("pink pair here", "CLIP:free_95zY2c2IKxg_04229", None, None),
           ("tiger pair here", "CLIP:free_95zY2c2IKxg_04289", None, None)],
    facts=[],
    description="\"I'll be 5 minutes.\" Lucia, in the sunglasses aisle in GTA 6. Send this to the friend who shops like this.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTA6Memes"],
)


# ---- 6 Dec 2026 batch (written in the 5 Dec run). Mix until M1 is judged: 2 memes (14:00, 02:00) + 3 narrated
# (12:00 wrong-actress from RESERVE, 17:00 E9 part 2, 20:00 the movies behind Jason and Lucia). ----
GR_AHA = ("https://www.gamesradar.com/games/grand-theft-auto/gta-6-almost-had-three-protagonists-says-rockstars-rob-"
          "nelson-but-jason-and-lucia-was-the-a-ha-moment/")
WJLA_VC = ("https://wjla.com/news/offbeat/rockstar-games-grand-theft-auto-vi-brings-series-back-florida-inspired-vice-"
           "city-leonida-everglades-miami-florida-keys-wetland-video-game-xbox-playstation-jason-duval-lucia-caminos")
RT_BADBOYS = "https://www.rottentomatoes.com/m/1062483_bad_boys"

S["gta6-why-couple"] = dict(
    # 5 Dec run: E9 "Part 2 tomorrow" PART 2 (same slot as part 1, 17:00 UTC). Opens on what part 1 showed, then pays
    # off its promise ("Rockstar's narrative boss answered that in one line") with Humphries' line (Game Informer).
    title="The REAL Reason GTA 6 Is Built Around Jason and Lucia",
    thumb_text="THE REAL REASON",
    hook_card="WHY A COUPLE?",
    cover_lines=["JASON AND LUCIA", "THE REAL REASON", "ROCKSTAR SAID IT?!"],
    cover_frame={"shot": "trailer_2_00882", "f": 0.5, "x": 0.39},   # Lucia's face in the kitchen, Jason beside (checked 23 Nov)
    headline="Why GTA 6 is built around a couple",
    open="motion",
    experiment="E9-part2",
    beats=[
        ("Yesterday: Jason and Lucia can stay just friends.", "CLIP:extended_look_10132", None, "curious"),
        ("So why is GTA 6 built around a couple?", "OFFICIAL:vi_Jason_and_Lucia_07", None, None),   # 5 Dec storyboard: 07899 was dark here
        ("Rockstar North's Rob Nelson told Slate they first thought about three heroes again, like GTA 5.",
         "OFFICIAL:v_c670974867", "THREE HEROES AGAIN?", None),
        ("Then maybe just one. Then, in his words: what if we had a couple? And that was the a-ha moment.",
         "OFFICIAL:vi_Jason_and_Lucia_01", "THE A-HA MOMENT", "excited"),
        ("But why? Narrative boss Rupert Humphries gave Game Informer the answer.", "OFFICIAL:vi_Vice_City_17",
         "R. HUMPHRIES, ROCKSTAR", None),
        ("The crime around them is wild, so their relationship needed to feel real.", "OFFICIAL:vi_Lucia_Caminos_07",
         None, None),
        ("We wanted them to be people we could like, care about, and root for.", "OFFICIAL:vi_Vice_City_08",
         "QUOTE: R. HUMPHRIES", "warm"),
        ("And they needed to like each other.", "CLIP:launch_trailer_00670", None, None),
        ("He said the actors who play them were so good, they had a natural chemistry.",
         "OFFICIAL:vi_Jason_and_Lucia_03", "NATURAL CHEMISTRY", None),
        ("And the one line? They wanted something positive at its core: human connection is better than division.",
         "OFFICIAL:vi_Jason_and_Lucia_14", "HUMAN CONNECTION", "serious"),
        ("Ride or die, or just friends? How are you playing them?", "OFFICIAL:vi_Jason_and_Lucia_13", None, None),   # 06 rendered dark
    ],
    facts=[
        {"claim": "GamesRadar (Jordan Gerblick, 3 Dec 2026) on Rob Nelson, Rockstar North co-studio head, to Slate: 'We "
                  "started thinking of doing three protagonists again, who lived connected but separate lives.' / "
                  "'Okay, but what if we went back to only one protagonist?' / 'What if we had a couple? And that was "
                  "the a-ha moment.' GTA 5 had three protagonists (Michael, Franklin, Trevor).",
         "sources": [GR_AHA], "main": True},
        {"claim": "Game Informer (18-19 Nov 2026), Rupert Humphries, SVP of Narrative: the relationship 'needed to feel "
                  "real to sit alongside all of that' (the crime); 'We wanted them to be people we could like, care "
                  "about, and root for.'; 'they needed to like each other'; 'The actors who play Jason and Lucia were "
                  "so good' ... 'they had a natural chemistry'; 'we wanted the story we were going to tell to have "
                  "something positive at its core and the message that human connection is better than division.'",
         "sources": [GI_ROMANCE], "main": True},
    ],
    description="Part 2: if Jason and Lucia can stay just friends, why is GTA 6 built around a couple? Rob Nelson "
                "(Rockstar North) told Slate they first thought about three protagonists again, then one, then 'What if "
                "we had a couple? And that was the a-ha moment.' Rupert Humphries told Game Informer they wanted "
                "'people we could like, care about, and root for' and 'the message that human connection is better than "
                "division.'\nSources: GamesRadar (Slate interview), Game Informer.",
    hashtags=["#GTA6", "#GTAVI", "#JasonAndLucia"],
)

S["gta6-movie-couples"] = dict(
    # 5 Dec run: R10 real crime / real people behind Jason and Lucia (bonnie-clyde, 3 Dec, was the best bold-mode reach).
    # Each movie line shows the GTA 6 moment it matches (robbery, a couple on the run, Vice City police); names go in
    # FACT cards only where no shot shows them.
    title="Rockstar Named the MOVIES Behind GTA 6's Jason and Lucia",
    thumb_text="THE MOVIES",
    hook_card="THE MOVIES",
    cover_lines=["JASON AND LUCIA", "CAME FROM MOVIES", "AND ONE IS MIAMI?!"],
    cover_frame={"shot": "trailer_2_00976", "f": 0.2, "x": 0.46},   # Jason close-up in a car, Lucia beside (checked 24 Nov)
    headline="The movies behind Jason and Lucia",
    open="motion",
    experiment="R10-real-crime",
    beats=[
        ("Rockstar just named the movies behind Jason and Lucia.", "CLIP:extended_look_10196", None, "excited"),   # 5 Dec: 03021 was dim; gameplay 00951 put her face under the headline
        ("And one of them is set in Miami.", "OFFICIAL:vi_Vice_City_03", None, None),
        ("Narrative boss Rupert Humphries told Game Informer they started with all the couple on the run movies.",
         "OFFICIAL:vi_Vice_City_10", "R. HUMPHRIES, ROCKSTAR", None),
        ("First, Bonnie and Clyde, the outlaw couple.", "FACT", "BONNIE AND CLYDE|OUTLAW COUPLE", "amused"),
        ("Like Jason and Lucia's store robbery.", "CLIP:trailer_1_00686", None, None),
        ("Then The Getaway and True Romance, more lovers on the run.", "OFFICIAL:vi_Jason_and_Lucia_09",
         "GETAWAY + TRUE ROMANCE", None),
        ("Then he added buddy movies: Riggs and Murtaugh, and Butch and Sundance.", "FACT",
         "RIGGS + MURTAUGH|BUTCH + SUNDANCE", None),
        ("And Mike Lowrey and Marcus Burnett. That's Bad Boys: two Miami detectives.", "CLIP:extended_look_09432",
         "BAD BOYS: MIAMI", "surprised"),   # vi_Vice_City_06 = club + bikinis (F59)
        ("And GTA 6 is set in Vice City, Rockstar's Miami-inspired city.", "OFFICIAL:vi_Vice_City_01", None, None),
        ("So Jason and Lucia are part lovers on the run, and part buddy movie.", "OFFICIAL:vi_Jason_and_Lucia_07", None,
         None),
        ("Which are they closer to: Bonnie and Clyde, or Bad Boys? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_01",
         None, None),
    ],
    facts=[
        {"claim": "Game Informer (18-19 Nov 2026), Rupert Humphries, SVP of Narrative: 'We definitely started by looking "
                  "at all the \"couple on the run\" movies' - Bonnie and Clyde, The Getaway, True Romance, Thelma and "
                  "Louise, Out of Sight; and 'a lot of buddy movies actually - Riggs and Murtaugh, Butch and Sundance, "
                  "Mike Lowry and Marcus Burnett.'",
         "sources": [GI_ROMANCE], "main": True},
        {"claim": "Rotten Tomatoes, Bad Boys (1995): 'Miami-Dade detectives Mike Lowrey (Will Smith) and Marcus Burnett "
                  "(Martin Lawrence)'.",
         "sources": [RT_BADBOYS], "main": True},
        {"claim": "WJLA (19 Jun 2026): GTA 6 returns players to Vice City, 'the neon-soaked, Miami-inspired metropolis'.",
         "sources": [WJLA_VC], "main": True},
    ],
    description="Rockstar's Rupert Humphries told Game Informer that Jason and Lucia started with 'couple on the run' "
                "movies - Bonnie and Clyde, The Getaway, True Romance, Thelma and Louise, Out of Sight - and buddy movies: "
                "Riggs and Murtaugh, Butch and Sundance, and Bad Boys' Mike Lowrey and Marcus Burnett, two Miami "
                "detectives. GTA 6's Vice City is Miami-inspired.\nSources: Game Informer, Rotten Tomatoes, WJLA.",
    hashtags=["#GTA6", "#JasonAndLucia", "#BonnieAndClyde"],
)

S["gta6-meme-shark"] = dict(
    # 5 Dec run: M1 meme #4, "me vs" two-part joke (money), on REAL GAMEPLAY (Fox #20, credited): a diver relaxing
    # underwater with a shark right beside him. The shark is the hook in the first second.
    title="Vacation Mode in GTA 6 Until Your Bank Account Shows Up",
    thumb_text="MY BANK ACCOUNT",
    hook_card="MY BANK ACCOUNT",
    cover_lines=["ME ON VACATION", "MY BANK ACCOUNT:", "RIGHT BEHIND ME"],
    cover_frame={"shot": "free_Ri94O2FlMGw_00180", "f": 0.5, "x": 0.42},   # 6 Dec set_cover: x 0.6 put the shark under the logo; 0.42 shows diver + shark
    open="motion",
    experiment="M1-meme-gameplay",
    format="meme",
    seconds=8,
    text_y=250,
    meme_text="me relaxing on vacation\nmy bank account:",
    beats=[("shark beside the diver", "CLIP:free_Ri94O2FlMGw_00180", None, None),
           ("shark passing behind him", "CLIP:free_Ri94O2FlMGw_00240", None, None)],
    facts=[],
    description="Me on vacation. My bank account: right behind me. Send this to the friend who just booked a trip.",
    hashtags=["#GTA6", "#GTAVI", "#GTA6Memes"],
)

S["gta6-meme-one-more"] = dict(
    # 5 Dec run: M1 meme #4, gamer-life joke (different from couples / shopping) on REAL GAMEPLAY (Ftug, credited):
    # a night ride on an empty highway, then a gas station at night = "3 am, one more mission".
    title="Nobody Stops at Just One More Mission in GTA 6",
    thumb_text="ONE MORE MISSION",
    hook_card="ONE MORE MISSION",
    cover_lines=["\"JUST ONE MORE", "MISSION\"", "IT'S 3 AM AGAIN"],
    cover_frame={"shot": "free_95zY2c2IKxg_02831", "f": 0.5, "x": 0.63},   # Lucia close-up (5 Dec: the bike shot had no face)
    open="motion",
    experiment="M1-meme-gameplay",
    format="meme",
    seconds=8,
    text_y=250,
    meme_text="me at 3am after saying\n\"ok just one more mission\"",
    beats=[("riding the highway", "CLIP:free_95zY2c2IKxg_00060", None, None),
           ("pulling into gas", "CLIP:free_95zY2c2IKxg_00120", None, None),
           ("parking the bike", "CLIP:free_95zY2c2IKxg_00180", None, None)],
    facts=[],
    description="\"Ok, just one more mission.\" It's 3 AM. Send this to the friend who's still online.",
    hashtags=["#GTA6", "#GTAVI", "#GTA6Memes"],
)



# ---- 7 Dec 2026 batch (written in the 6 Dec run). M1 not judged yet (2 of the first 4 memes have numbers, both
# young): 2 memes (14:00, 02:00) + 3 narrated (12:00 the real person behind Lucia's stunts, 17:00 E9 part 1, 20:00 a
# cut of the long video "Rockstar HID 20 Old GTA Secrets" that went public 6 Dec 15:30 UTC). ----
CX_STUNT = "https://www.complex.com/pop-culture/a/tracewilliamcowen/grand-theft-auto-vi-lucia-stunt-double"
HB_H2L = "https://hypebeast.com/2025/8/spike-lee-a24-highest-2-lowest-official-trailer-stream"
PL_DRAMA = "https://theplaylist.net/?p=480651"
TR_TENNANT = ("https://www.techradar.com/gaming/gta-6-dev-says-rockstar-needed-players-to-believe-in-jason-and-lucias-"
              "physical-relationship-which-required-us-to-create-animation-performances-that-found-a-realistic-balance-"
              "between-player-agency-and-partner-response")
GB_REL = "https://www.gtabase.com/articles/gta-6/gta-6-jason-and-lucia-s-relationship-system-explained"
GF_TREE = "https://www.gfinityesports.com/article/gta-6-how-to-find-the-giant-tree-and-carve-jason-and-lucias-initials"
KG_EGGS = ("https://www.keengamer.com/articles/guides/11-biggest-gta-series-easter-eggs-in-gta-6-from-michaels-boat-to-"
           "vice-city/")
RB_EGGS = "https://www.redbull.com/ca-en/gta-6-easter-eggs"
LONG_SECRETS = "https://youtu.be/VcBEC-8DgnM"

S["gta6-stunt-double"] = dict(
    # 6 Dec run: R11 real person behind Lucia (the actress videos are our best: YouTube median 2,367). Victoria Lee
    # revealed on Instagram (19 Nov) that she was Lucia's main stunt double. Lines that name her sit on places or FACT
    # cards, never on an in-game face (F46); lines about Lucia's action show Lucia.
    title="Lucia's SECRET Stunt Double in GTA 6 Finally Spoke Out",
    thumb_text="LUCIA'S STUNTS",
    hook_card="LUCIA'S STUNTS",
    cover_lines=["LUCIA'S STUNTS", "A SECRET WOMAN", "KEPT QUIET FOR YEARS"],
    cover_frame={"shot": "trailer_1_00084", "f": 0.6, "x": 0.5},   # Lucia's face, prison jumpsuit (faces list; f 0.5-0.8)
    headline="The real woman behind Lucia's stunts",
    open="motion",
    experiment="R11-real-person",
    beats=[
        ("Lucia's toughest moments came from a woman you've never seen.", "CLIP:trailer_1_00084", None, "intrigued"),
        ("On launch day, a stuntwoman posted on Instagram: the secret's finally out.", "OFFICIAL:vi_Vice_City_03",
         "QUOTE: VICTORIA LEE", None),
        ("Her name is Victoria Lee, and she was Lucia's main stunt double.", "FACT",
         "VICTORIA LEE|LUCIA'S STUNT DOUBLE", None),
        ("After keeping my mouth shut for years, she wrote, I can finally share it.", "OFFICIAL:vi_Vice_City_27",
         "SILENT FOR YEARS", None),
        ("So when Lucia races away from the cops, a real stuntwoman helped bring her to life.",
         "OFFICIAL:vi_Lucia_Caminos_07", None, "excited"),
        ("And not just Lucia. She did stunts for a whole bunch of other characters too.",
         "OFFICIAL:vi_Jason_Duval_13", "OTHER CHARACTERS TOO", None),
        ("She talks about thousands of hours and countless memories.", "OFFICIAL:vi_Vice_City_08",
         "THOUSANDS OF HOURS", None),
        ("The amount of blood, sweat, tears, and impact that went into bringing this world to life is unreal.",
         "CLIP:launch_trailer_00685", "BLOOD, SWEAT, TEARS", "serious"),
        ("She joked the impact was very real.", "OFFICIAL:vi_Jason_Duval_11", None, "amused"),   # 6 Dec storyboard: a Lucia still read as if Lucia were "she"; a police chase on a bike (impact), no Lucia
        ("Her movie credits include Spike Lee's Highest 2 Lowest, and The Drama with Zendaya.", "FACT",
         "HIGHEST 2 LOWEST|THE DRAMA", None),
        ("So who deserves more credit for Lucia: the actress, or the stuntwoman? Pick one.",
         "OFFICIAL:vi_Lucia_Caminos_09", None, None),
    ],
    facts=[
        {"claim": "Complex (Trace William Cowen, 19 Nov 2026): Victoria Lee revealed on Instagram on 19 Nov that she was "
                  "Lucia's main stunt double in GTA VI: 'the secret's finally out'; 'After keeping my mouth shut for "
                  "years (and what feels like forever), I can finally share that I've been lucky enough to help bring "
                  "Lucia to life as her main stunt double in Grand Theft Auto VI, along with a whole bunch of other "
                  "characters' stunts along the way!'; 'thousands of hours' and 'countless memories'; 'The amount of "
                  "blood, sweat, tears, and impact that went into bringing this world to life is unreal!'; 'Oh, and did "
                  "I mention the impact? Yeah, that [...]'s real!'. Her past credits include The Drama and Highest 2 "
                  "Lowest.",
         "sources": [CX_STUNT], "main": True},
        {"claim": "Hypebeast (Aug 2025): Spike Lee's Highest 2 Lowest (A24) starring Denzel Washington.",
         "sources": [HB_H2L], "main": True},
        {"claim": "The Playlist: A24 dated Kristoffer Borgli's The Drama, with Zendaya and Robert Pattinson, for 3 Apr 2026.",
         "sources": [PL_DRAMA], "main": True},
    ],
    description="Lucia's main stunt double in GTA 6 is Victoria Lee. On launch day she posted: 'the secret's finally "
                "out ... After keeping my mouth shut for years ... I can finally share that I've been lucky enough to "
                "help bring Lucia to life as her main stunt double in Grand Theft Auto VI, along with a whole bunch of "
                "other characters' stunts.' Her film credits include Highest 2 Lowest and The Drama.\n"
                "Sources: Complex, Hypebeast, The Playlist.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTAVI"],
)

S["gta6-love-score"] = dict(
    # 6 Dec run: E9 PART 1 (17:00 UTC; part 2 = 8 Dec 17:00, pays off the tree: Gfinity 3 Dec - carve J+L into the
    # Old Goliath tree in Ambrosia with a knife, "heavily increase your relationship status", a cutscene).
    # No 'physical'/'passionate' words (F37: Instagram does not recommend suggestive Reels).
    title="GTA 6 Keeps SCORE of Jason and Lucia's Love",
    thumb_text="LOVE SCORE",
    hook_card="LOVE SCORE",
    cover_lines=["JASON AND LUCIA", "LOVE HAS A SCORE", "IS YOURS DROPPING?!"],
    cover_frame={"shot": "trailer_1_00728", "f": 0.5, "x": 0.3},   # Lucia leaning over Jason (faces list; last 30 Nov)
    headline="GTA 6 keeps score of their love",
    open="motion",
    experiment="E9-part1",
    beats=[
        ("Jason and Lucia start GTA 6 as a couple. Keeping them that way is on you.",
         "CLIP:extended_look_07899", None, "curious"),
        ("Rockstar's animation boss, Mark Tennant, told TechRadar what they were going for.",
         "OFFICIAL:vi_Vice_City_11", "M. TENNANT, ROCKSTAR", None),
        ("We needed to allow players to interact with the partner in a natural, loving way.",
         "OFFICIAL:vi_Vice_City_02", "QUOTE: M. TENNANT", None),
        ("With a believable progression based on their overall investment in the relationship.",
         "OFFICIAL:vi_Vice_City_15", "QUOTE: M. TENNANT", None),
        ("In plain words: the game keeps score.", "OFFICIAL:vi_Jason_and_Lucia_03", None, "amused"),
        ("GTABase lists four levels, from Running on Empty up to Hot Together.", "FACT",
         "RUNNING ON EMPTY|UP TO HOT TOGETHER", None),
        ("Spend time together, pay attention, and show affection, and it climbs.", "OFFICIAL:vi_Jason_and_Lucia_09",
         None, None),
        ("Buy your partner a drink.", "CLIP:trailer_2_00795", None, None),
        ("Hold hands.", "CLIP:trailer_2_00976", None, None),
        ("Ignore their calls, or leave them behind, and it drops.", "CLIP:trailer_1_00604", None, "warning"),
        ("The top level gets the best ending.", "CLIP:launch_trailer_00670",
         "TOP LEVEL = BEST ENDING", None),   # 6 Dec storyboard: vi_Jason_and_Lucia_01 shows Jason's pistol
        ("But players found one strange move that, Gfinity says, heavily boosts it. It starts at a giant old tree.",
         "OFFICIAL:vi_Jason_and_Lucia_16", "A GIANT OLD TREE?", None),
        ("Would you put in the work, or let it drop? Part 2 tomorrow, same time.", "OFFICIAL:vi_Jason_and_Lucia_06",
         None, None),
    ],
    facts=[
        {"claim": "TechRadar (Rob Dwiar, 1 Dec 2026), Mark Tennant, VP of Animation at Rockstar Games: 'We needed to "
                  "allow players to interact with the partner in a natural, loving way' 'with a believable progression "
                  "based on their overall investment in the relationship'.",
         "sources": [TR_TENNANT], "main": True},
        {"claim": "GTABase (Obaid ur Rehman, updated 24 Nov 2026): 'Jason and Lucia are a couple from the very start of "
                  "GTA 6, and the game tracks their relationship as you play.' Levels: Hot Together (4/4), Crazy in Love "
                  "(3/4), Not So Hot (2/4), Running on Empty (1/4). Raised by spending time together, paying attention "
                  "and showing affection (greeting, buying a drink, holding hands, answering calls and messages); lowered "
                  "by ignoring calls and messages, time apart, abandoning your partner while travelling. 'you need the "
                  "top level, Hot Together, for the best ending.'",
         "sources": [GB_REL], "main": True},
        {"claim": "Gfinity Esports (Andres Aquino, 3 Dec 2026): carving the initials into the Old Goliath tree in "
                  "Ambrosia 'will heavily increase your relationship status'.",
         "sources": [GF_TREE], "main": True},
    ],
    description="Part 1: GTA 6 keeps score of Jason and Lucia's relationship. Rockstar's VP of Animation Mark Tennant "
                "told TechRadar they wanted players to interact with the partner 'in a natural, loving way' with 'a "
                "believable progression based on their overall investment in the relationship.' GTABase lists four "
                "levels, from Running on Empty to Hot Together. Part 2 tomorrow: the giant tree.\n"
                "Sources: TechRadar, GTABase, Gfinity Esports.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GTAVI"],
)

S["gta6-jason-house-michael"] = dict(
    # 6 Dec run: CUT of the long video "Rockstar HID 20 Old GTA Secrets Inside GTA 6" (public 6 Dec 15:30 UTC), its
    # most share-worthy chapter (Michael's boat got 13.3 sends per 1,000 on 30 Nov, our best). Ends on the long video.
    title="Jason's House in GTA 6 Is Full of MICHAEL's Secrets",
    thumb_text="MICHAEL'S STUFF",
    hook_card="MICHAEL'S STUFF",
    cover_lines=["JASON'S HOUSE", "MICHAEL'S STUFF", "FROM GTA 5?!"],
    cover_frame={"shot": "trailer_2_00232", "f": 0.5, "x": 0.6},   # Jason (faces list); not a cover since 21-23 Nov
    headline="Michael's GTA 5 life is in Jason's house",
    open="motion",
    experiment="cut-long",
    beats=[
        ("Jason's house hides Michael's stuff from GTA 5.", "CLIP:trailer_2_00114", None, "intrigued"),
        ("Look beside his stilt house in GTA 6.", "CLIP:trailer_2_00081", None, None),   # 6 Dec storyboard: 00188 showed a street, not the boat
        ("KeenGamer says the white sailboat parked there is a Marquis, the model Michael De Santa owned in GTA 5.",
         "OFFICIAL:v_c670974867", "SAME BOAT AS MICHAEL?", None),
        ("In GTA 5, his son Jimmy tried to sell it behind his back, and it got stolen.", "FACT",
         "JIMMY SOLD IT|THEN IT WAS STOLEN", "amused"),
        ("Now climb aboard in GTA 6. Its GPS shows the map of Los Santos, not Leonida.", "OFFICIAL:v_3360902d78",
         "GPS: LOS SANTOS", "surprised"),
        ("Next, open your phone settings.", "CLIP:extended_look_02226", None, None),
        ("One ringtone is Wind Chimes, the same one Michael used in GTA 5.", "FACT",
         "WIND CHIMES|MICHAEL'S RINGTONE", None),
        ("An issue of Body Copy magazine shows Fabien LaRouche, Michael's annoying yoga teacher.", "FACT",
         "BODY COPY|MICHAEL'S YOGA GURU", None),
        ("And by Jason's back door sits a Liberty City Mafioso's memoir.", "CLIP:extended_look_10330",
         "LIBERTY CITY = GTA 4", None),
        ("We found twenty old GTA secrets like these.", "OFFICIAL:v_9ca23774eb", None, None),
        ("Boat, ringtone, or magazine: which callback is the best? The full story is on our channel.",
         "OFFICIAL:vi_Jason_Duval_03", None, None),
    ],
    facts=[
        {"claim": "KeenGamer (21 Nov 2026): 'The white sailboat with blue stripes beside his stilt house is a Marquis', "
                  "the model Michael owned; parked outside Jason's house in Key Lento; 'the GPS screen on its dashboard "
                  "shows the map of Los Santos instead of Leonida'; in the GTA 5 mission Father/Son, Jimmy secretly tries "
                  "to sell Michael's Marquis (and it is stolen).",
         "sources": [KG_EGGS], "main": True},
        {"claim": "Red Bull (23 Nov 2026): 'You'll also find the \"Wind Chimes\" ringtone in your phone settings - the "
                  "same ringtone Michael used in GTA 5.' 'An issue of Body Copy magazine provides another familiar face: "
                  "Fabien LaRouche, Michael's irritating yoga instructor.' 'you'll find an autobiography on a side table "
                  "by the back door of Jason's house' - 'the memoir of a former Mafioso from Liberty City'.",
         "sources": [RB_EGGS], "main": True},
    ],
    description="Jason's house in GTA 6 is full of Michael's GTA 5 life: a Marquis sailboat like Michael's with a GPS "
                "that shows Los Santos (KeenGamer), Michael's Wind Chimes ringtone, Fabien LaRouche in Body Copy "
                "magazine and a Liberty City Mafioso's memoir by the back door (Red Bull). All 20 old GTA secrets: "
                + LONG_SECRETS + "\nSources: KeenGamer, Red Bull.",
    hashtags=["#GTA6", "#GTA5", "#GTAVI"],
)

S["gta6-meme-cop"] = dict(
    # 6 Dec run: M1 meme, "me vs" two-clip joke (police; a new joke type after couples, shopping, money, gamer life).
    title="Me Passing a Cop in Real Life vs Me in GTA 6",
    thumb_text="ME VS ME",
    hook_card="ME VS ME",
    cover_lines=["ME NEAR A COP", "IN REAL LIFE VS", "ME IN GTA 6"],
    cover_frame={"shot": "extended_look_09432", "f": 0.3, "x": 0.5},   # the chase itself (6 Dec render: trailer_1_00065 put Lucia's dark profile under the logo)
    open="motion",
    experiment="M1-meme",
    format="meme",
    seconds=8,
    text_y=250,
    meme_text="me driving past a cop in real life:\nvs me in GTA 6:",
    beats=[("driving past police", "CLIP:trailer_2_00452", None, None),
           ("police chopper chase", "CLIP:extended_look_09432", None, None)],   # 6 Dec dry render: 09166 = masked men aiming guns out of the car
    facts=[],
    description="Me driving past a cop in real life vs me in GTA 6. Send this to the friend who drives like this.",
    hashtags=["#GTA6", "#GTAVI", "#GTA6Memes"],
)

S["gta6-meme-dads-boat"] = dict(
    # 6 Dec run: RESERVE meme on REAL GAMEPLAY (Fox #20, credited): a diver swims past a boat on fire, then surfaces
    # among the wreck. Family joke (borrowing a parent's boat).
    title="Borrowing My Dad's Boat for One Hour in GTA 6",
    thumb_text="DAD'S BOAT",
    hook_card="DAD'S BOAT",
    cover_lines=["\"JUST FOR AN HOUR\"", "MY DAD'S BOAT", "AFTER THAT HOUR"],
    cover_frame={"shot": "free_Ri94O2FlMGw_00660", "f": 0.5, "x": 0.5},
    open="motion",
    experiment="M1-meme-gameplay",
    format="meme",
    seconds=8,
    text_y=250,
    meme_text="me: \"i'll bring your boat back in an hour, dad\"\nthe boat, one hour later:",
    beats=[("boat on fire", "CLIP:free_Ri94O2FlMGw_00660", None, None),
           ("wreck in the water", "CLIP:free_Ri94O2FlMGw_00337", None, None)],
    facts=[],
    description="\"I'll bring your boat back in an hour, Dad.\" Send this to the friend who borrows everything.",
    hashtags=["#GTA6", "#GTAVI", "#GTA6Memes"],
)
# ---- GAMEPLAY STORIES (6 Dec 2026, owner: memes "clearly not working"; "why are videos like these [Kuza's Moves:
# 'GTA 6 Gym Bro Is NOT Giving Up', 4.5M views] gaining so much"). The breakout GTA 6 Shorts are tiny stories told on
# REAL GAMEPLAY: Jason or Lucia does something, it escalates, it ends badly or absurdly. Footage: creators' free-to-use
# gameplay (assets/free/sources.json; credited automatically). Every line says only what the clip shows.
RG = "https://www.youtube.com/watch?v=Rg-AzVZzfOs"
FX = "https://www.youtube.com/watch?v=9FL_IE9FJnM"
S["gta6-tank-army"] = dict(
    title="Jason Stole a TANK From the Army in GTA 6 💀",
    thumb_text="ARMY TANK",
    hook_card="JASON STOLE A TANK",
    cover_lines=["JASON STOLE", "AN ARMY TANK", "IT WENT WRONG"],
    cover_frame={"shot": "free_Rg-AzVZzfOs_r0125_00840", "f": 0.3, "x": 0.5},   # tanks + explosions (6 Dec render: the store frame cut Jason off)
    headline="Jason stole a tank from the army",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Jason was just standing outside a store, scrolling his phone.", "CLIP:free_Rg-AzVZzfOs_r0000_00000", None, "amused"),
        ("Then he jumped in his truck and started doing donuts in the middle of the road.",
         "CLIP:free_Rg-AzVZzfOs_r0028_00155", None, None),
        ("And then he drove straight into a military base.", "CLIP:free_Rg-AzVZzfOs_r0125_00000", None, None),
        ("A base full of army tanks.", "CLIP:free_Rg-AzVZzfOs_r0125_00060", None, None),
        ("So he did the only reasonable thing. He took one.", "CLIP:free_Rg-AzVZzfOs_r0125_00120", None, "excited"),
        ("Minutes later, the whole base was on fire.", "CLIP:free_Rg-AzVZzfOs_r0125_00240", None, None),
        ("Tanks were exploding everywhere, and his wanted level was maxed out.", "CLIP:free_Rg-AzVZzfOs_r0125_00840",
         None, None),
        ("Then the army sent a helicopter.", "CLIP:free_Rg-AzVZzfOs_r0125_00750", None, None),
        ("Jason jumped out and ran for his life.", "CLIP:free_Rg-AzVZzfOs_r0125_01290", None, None),
        ("He did not make it.", "CLIP:free_Rg-AzVZzfOs_r0125_01375", None, "serious"),
        ("How long would you last with a tank in GTA 6? Be honest.", "CLIP:free_Rg-AzVZzfOs_r0125_00990", None, None),
    ],
    facts=[
        {"claim": "Gameplay video 'GTA 6 No Copyright Gameplay - GTA 6 Max Wanted Level 6 Star Police Chase' (channel GTA 6 "
                  "No Copyright Gameplay) shows Jason at a store, doing donuts in a pickup, driving into a military base, "
                  "taking a tank, explosions, a helicopter, Jason running and the 'Wasted' screen. Title: max wanted level.",
         "sources": [RG], "main": True},
    ],
    description="Jason is outside a store on his phone. Then he does donuts, drives into a military base and takes a tank. "
                "It does not end well. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

S["gta6-lucia-robbery"] = dict(
    title="Lucia's Robbery in GTA 6 Went HORRIBLY Wrong 💀",
    thumb_text="ROBBERY",
    hook_card="LUCIA'S ROBBERY",
    cover_lines=["LUCIA'S ROBBERY", "WENT WRONG", "WATCH HOW FAST"],
    cover_frame={"shot": "free_9FL_IE9FJnM_r0000_00540", "f": 0.5, "x": 0.55},   # Lucia close-up, orange jumpsuit
    headline="Lucia's robbery went horribly wrong",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("In GTA 6, you meet Lucia in an orange prison jumpsuit.", "CLIP:free_9FL_IE9FJnM_r0000_00540", None, "serious"),
        ("Across the desk, a counselor reads her file.", "CLIP:free_9FL_IE9FJnM_r0000_00200", None, None),
        ("Then you play a robbery. Lucia, in a grey hoodie, walks into a check-cashing store.",
         "CLIP:free_9FL_IE9FJnM_r0115_00000", None, None),
        ("Straight to the cashier window.", "CLIP:free_9FL_IE9FJnM_r0115_00160", None, None),
        ("Then a man grabs her, and it turns into a fight.", "CLIP:free_9FL_IE9FJnM_r0115_00240", None, "excited"),
        ("She gets out, sunglasses on, like nothing happened.", "CLIP:free_9FL_IE9FJnM_r0115_00400", None, "amused"),
        ("But the police are already coming.", "CLIP:free_9FL_IE9FJnM_r0210_00000", None, None),
        ("An officer tackles her to the ground.", "CLIP:free_9FL_IE9FJnM_r0210_00140", None, None),
        ("Cuffed.", "CLIP:free_9FL_IE9FJnM_r0210_00220", None, None),
        ("And into the back of a Vice-Dale police car.", "CLIP:free_9FL_IE9FJnM_r0210_00280", None, None),
        ("Was that robbery worth it for Lucia? Pick a side.", "CLIP:free_9FL_IE9FJnM_r0278_00400", None, None),
    ],
    facts=[
        {"claim": "Gameplay video 'GTA 6 Free to use gameplay' (channel FusionRix) shows Lucia in an orange prison jumpsuit "
                  "with a counselor reading a file, Lucia in a grey hoodie in a check-cashing store (cashier window "
                  "'CAJERO'), a fight with a man, Lucia outside in sunglasses, a police chase, an officer tackling her, "
                  "her arrest and a Vice-Dale Police car.",
         "sources": [FX], "main": True},
    ],
    description="GTA 6 introduces Lucia in a prison jumpsuit. Then you play the robbery, and it goes wrong fast. "
                "Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTA6Gameplay"],
)


OE = "https://www.youtube.com/watch?v=OeD5o14j6sw"
S["gta6-jason-beach-trip"] = dict(
    title="Jason's Beach Trip in GTA 6 Was a Total DISASTER 💀",
    thumb_text="BEACH TRIP",
    hook_card="JASON'S BEACH TRIP",
    cover_lines=["JASON'S BEACH TRIP", "TWO STOLEN CARS", "THEN HE GOT WASTED"],
    cover_frame={"shot": "free_OeD5o14j6sw_r0335_00060", "f": 0.4, "x": 0.5},   # sports car spraying sand on the beach (6 Dec dry render: the Jason-at-beach frame was a blurred half face; steal frames carry the game's swearing subtitles)
    headline="Jason's beach trip was a disaster",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("This is Jason's beach trip in GTA 6. Getting here took two stolen cars.",
         "CLIP:free_OeD5o14j6sw_r0335_00350", None, "amused"),
        ("It started with Jason running down the road.", "CLIP:free_OeD5o14j6sw_r0190_00000", None, None),
        ("Right into traffic. A car flattened him.", "CLIP:free_OeD5o14j6sw_r0190_00110", None, "excited"),
        ("He got straight back up.", "CLIP:free_OeD5o14j6sw_r0190_00185", None, None),
        ("Then he dragged a driver out of a blue car and took it.", "CLIP:free_OeD5o14j6sw_r0190_00240", None, None),
        ("He squeezed it between a truck and a camper.", "CLIP:free_OeD5o14j6sw_r0190_00510", None, None),
        ("Then smashed it into another car.", "CLIP:free_OeD5o14j6sw_r0190_00740", None, None),
        ("A man in orange came over. Jason punched him.", "CLIP:free_OeD5o14j6sw_r0190_00845", None, None),
        ("Then he pulled another driver out of a sports car.", "CLIP:free_OeD5o14j6sw_r0190_00990", None, None),
        ("And finally, the beach. Donuts in the sand.", "CLIP:free_OeD5o14j6sw_r0335_00060", None, "excited"),
        ("Then he left the car for a dirt bike.", "CLIP:free_OeD5o14j6sw_r0335_00880", None, None),
        ("His screen was turning red. Bad sign.", "CLIP:free_OeD5o14j6sw_r0335_01000", None, None),
        ("Then he hit a car.", "CLIP:free_OeD5o14j6sw_r0335_01170", None, None),
        ("Wasted. Of course.", "CLIP:free_OeD5o14j6sw_r0335_01230", None, "amused"),
        ("Would you have made it to the beach? Be honest.", "CLIP:free_OeD5o14j6sw_r0335_00480", None, None),
    ],
    facts=[
        {"claim": "Gameplay video 'GTA 6 Beach Free Roam Is Absolutely Beautiful!' (channel GTA 6 No Copyright Gameplay) "
                  "shows Jason running into traffic and being knocked down by a car, pulling a driver out of a blue sedan, "
                  "the sedan squeezing between a truck and a camper and crashing into a car, Jason punching a man in an "
                  "orange shirt, pulling a driver out of a silver sports car, donuts on a beach, Jason on the beach, "
                  "a dirt bike ride with a red-edged screen, a crash into a black car and the 'Wasted' screen.",
         "sources": [OE], "main": True},
    ],
    description="Jason runs into traffic, steals two cars, crashes, makes it to the beach and leaves on a dirt bike. "
                "Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)


FY = "https://www.youtube.com/watch?v=fIyXySnqDi8"
S["gta6-jason-prison-run"] = dict(
    title="Jason Ran Straight at a PRISON in GTA 6 💀",
    thumb_text="PRISON RUN",
    hook_card="JASON VS THE PRISON",
    cover_lines=["JASON RAN STRAIGHT", "AT A PRISON", "THEN POLICE SHOWED UP"],
    cover_frame={"shot": "free_fIyXySnqDi8_r0196_00360", "f": 0.5, "x": 0.38},   # Jason running at the prison buildings (dry render: 00440 showed a pole)
    headline="Jason ran straight at a prison",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Jason ran straight at a prison in GTA 6. It went exactly how you'd think.",
         "CLIP:free_fIyXySnqDi8_r0196_00360", None, "amused"),
        ("It started on a bridge, in a red car.", "CLIP:free_fIyXySnqDi8_r0088_00000", None, None),
        ("Then Jason bailed out of it.", "CLIP:free_fIyXySnqDi8_r0088_00085", None, None),
        ("He pulled a driver out of a black sports car", "CLIP:free_fIyXySnqDi8_r0088_00190", None, "excited"),
        ("and drove off in it.", "CLIP:free_fIyXySnqDi8_r0088_00270", None, None),
        ("Straight towards the prison.", "CLIP:free_fIyXySnqDi8_r0196_00000", None, None),
        ("He crashed it off the road.", "CLIP:free_fIyXySnqDi8_r0196_00120", None, None),
        ("So he got out and ran.", "CLIP:free_fIyXySnqDi8_r0196_00170", None, None),
        ("Then the police showed up.", "CLIP:free_fIyXySnqDi8_r0196_00580", None, None),
        ("And Jason decided to fight them.", "CLIP:free_fIyXySnqDi8_r0196_00640", None, "excited"),
        ("His screen went red.", "CLIP:free_fIyXySnqDi8_r0336_00000", None, None),
        ("Then the helicopter came.", "CLIP:free_fIyXySnqDi8_r0388_00120", None, None),
        ("Wasted. Obviously.", "CLIP:free_fIyXySnqDi8_r0412_00025", None, "amused"),
        ("And then he's back, hands on his hips, like nothing happened.", "CLIP:free_fIyXySnqDi8_r0412_00220", None, None),
        ("Would you have tried that? Be honest.", "CLIP:free_fIyXySnqDi8_r0088_00140", None, None),
    ],
    facts=[
        {"claim": "Gameplay video 'GTA 6 No Copyright Gameplay - GTA 6 Police Chase Gone Wild' (channel GTA 6 No Copyright "
                  "Gameplay) shows Jason driving a red sedan on a bridge, getting out, pulling a driver out of a black sports "
                  "car, driving towards a prison, crashing off the road, running at the prison, a Department of Corrections police "
                  "car, Jason fighting the police with a gun, a red-edged screen, a helicopter, the 'Wasted' screen and Jason "
                  "standing with his hands on his hips afterwards.",
         "sources": [FY], "main": True},
    ],
    description="Jason takes a sports car, drives it at a prison and takes on the police. Then he is back like nothing "
                "happened. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)


FT = "https://www.youtube.com/watch?v=95zY2c2IKxg"
S["gta6-lucia-one-jacket"] = dict(
    # 7 Dec run: G1 gameplay story #5 (the 8 Dec 14:00 slot). Ftug's free-to-use shopping trip (credited). Escalation
    # = outfit after outfit; absurd turn = the hockey mask; ending makes viewers pick. Every line = what its clip shows.
    title="Lucia Went Shopping for ONE Jacket in GTA 6 💀",
    thumb_text="ONE JACKET",
    hook_card="ONE JACKET",
    cover_lines=["LUCIA'S ONE JACKET", "THEN A HOCKEY MASK", "IT GOT OUT OF HAND"],
    cover_frame={"shot": "free_95zY2c2IKxg_02960", "f": 0.5, "x": 0.68},   # the hockey mask (dry render: x 0.55 cut it off at the right)
    headline="Lucia went shopping for one jacket",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Lucia went into a store in GTA 6 for one jacket. It got out of hand.",
         "CLIP:free_95zY2c2IKxg_04229", None, "amused"),   # dry render: 00951 put the headline over her face
        ("She pulled up on a dirt bike at night.", "CLIP:free_95zY2c2IKxg_00180", None, None),
        ("Played the arcade machine outside first.", "CLIP:free_95zY2c2IKxg_00300", None, None),
        ("Then walked into Bargain World.", "CLIP:free_95zY2c2IKxg_00392", None, None),
        ("Jacket one: light denim.", "CLIP:free_95zY2c2IKxg_01611", None, None),   # 2nd dry render: 00576 showed only an arm
        ("Jacket two: black leather. Honestly, that was the one.", "CLIP:free_95zY2c2IKxg_00891", None, None),
        ("But she kept going. A black crop top.", "CLIP:free_95zY2c2IKxg_01956", None, "excited"),   # dry render: 01041 showed a shelf, not Lucia
        ("A camo army cap.", "CLIP:free_95zY2c2IKxg_02831", None, None),
        ("And then, a creepy hockey mask.", "CLIP:free_95zY2c2IKxg_02960", None, "serious"),
        ("Then sunglasses. So many sunglasses.", "CLIP:free_95zY2c2IKxg_04349", None, "amused"),
        ("One jacket, remember? Which look should Lucia walk out in? Pick one.",
         "CLIP:free_95zY2c2IKxg_04469", None, None),   # dry render: 04687 showed her back
    ],
    facts=[
        {"claim": "Gameplay video 'Gta 6 Free To Use Gameplay No Copyright FOR TIKTOK & YOUTUBE No Commentary #2' (channel "
                  "Ftug - No Copyright Gameplay) shows Lucia arriving at a shop at night on a dirt bike, playing an arcade "
                  "machine outside, walking into a Bargain World clothing store, trying on a light denim jacket, "
                  "a black leather biker jacket, a pink knotted t-shirt, a black crop top, a camo army cap, a "
                  "hockey mask and several pairs of sunglasses, and posing in sunglasses by the eyewear stand.",
         "sources": [FT], "main": True},
    ],
    description="Lucia goes into a GTA 6 store for one jacket. Denim, leather, a crop top, an army cap, a "
                "hockey mask, a wall of sunglasses. Which look wins? Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTA6Gameplay"],
)


# ---- 8 Dec 2026 batch (written in the 7 Dec run): 2 G1 gameplay stories (12:00 prison-run, 14:00 one-jacket),
# E9 part 2 (17:00 the tree), 2 real-people stories around Jason (20:00 Stephen Root, 02:00 Bobby Moynihan). ----
LC_TREE = "https://libertycity.net/map/gta6/5083-old-goliath-tree-carving.html"
GOSU_CAST = ("https://www.gosugamers.net/entertainment/news/79512-gta-vi-s-full-cast-list-revealed-starring-stephen-"
             "root-bobby-moynihan-and-more")
GR_ROOT = ("https://www.gamesradar.com/games/grand-theft-auto/one-of-gta-6s-actors-has-finally-been-confirmed-because-it-"
           "was-already-obvious-there-are-too-many-people-who-knew-me-from-king-of-the-hill/")
GB_NDA = "https://www.gtabase.com/articles/gta-6/rockstar-reminds-gta-6-cast-about-ndas-after-stephen-root-reveal"
SVG_CAL = "https://www.svg.com/2323628/cal-hampton-gta-6-actor-bobby-moynihan/"

S["gta6-love-tree"] = dict(
    # E9 PART 2 (8 Dec 17:00 UTC, same slot as part 1 love-score). Opens by naming part 1. NOT used: "they can never
    # break up" (GamesRadar/IGN, Aug) vs "they can break up" (Notebookcheck, Sep) - the sources disagree.
    title="One Tree in GTA 6 Boosts Jason and Lucia's LOVE",
    thumb_text="LOVE TREE",
    hook_card="THE LOVE TREE",
    cover_lines=["JASON + LUCIA", "CARVED IN A TREE", "HUGE LOVE BOOST"],
    cover_frame={"shot": "launch_trailer_00670", "f": 0.5, "x": 0.5},   # embracing at sunset (faces list)
    headline="One tree boosts their love score",
    open="motion",
    experiment="E9-part2",
    beats=[
        ("Yesterday we showed that GTA 6 keeps score of Jason and Lucia's love. Here's the move that sends it up.",
         "CLIP:extended_look_10196", None, "curious"),
        ("It's a giant old tree north of Vice City, in a place called Ambrosia.", "OFFICIAL:vi_Jason_and_Lucia_16",
         "AMBROSIA", None),
        ("Scan it in the game, and its real name comes up: the Old Goliath.", "FACT", "THE OLD GOLIATH", None),
        ("Walk up to it with a knife equipped, and you get the option to carve their initials.", "FACT",
         "KNIFE EQUIPPED|CARVE THEIR INITIALS", None),
        ("J plus L, inside a heart.", "CLIP:launch_trailer_00670", "J+L IN A HEART", "amused"),
        ("Gfinity calls what comes next a very heartwarming cutscene.", "OFFICIAL:vi_Jason_and_Lucia_14", None, None),
        ("And it will, quote, heavily increase your relationship status.", "OFFICIAL:vi_Vice_City_02",
         "HEAVY BOOST", "excited"),
        ("Keep your partner close while you do it, or it may not count the same.", "CLIP:extended_look_07899",
         None, None),
        ("Remember the score from yesterday? The top level, Hot Together, gets the best ending.",
         "OFFICIAL:vi_Jason_and_Lucia_03", "HOT TOGETHER", None),
        ("So this tree is a shortcut toward it.", "OFFICIAL:vi_Jason_and_Lucia_16", None, None),   # dry render: the motorbike still did not show a tree
        ("Would you carve it, or skip the tree? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_13", None, None),
    ],
    facts=[
        {"claim": "Gfinity Esports (Andres Aquino, 3 Dec 2026): 'The tree in question, which you can WAiNK scan to reveal "
                  "its actual name, the Old Goliath, can be found in Ambrosia, north of Vice City.' 'get close to the tree, "
                  "and you'll have the option to carve Jason and Lucia's initials into it. Do note you need to have a "
                  "knife equipped' 'I highly recommend you have your partner close by when doing it, as it might not have "
                  "the same effect if they are split up during the event.' 'a very heartwarming cutscene' 'Doing this "
                  "will heavily increase your relationship status.'",
         "sources": [GF_TREE], "main": True},
        {"claim": "LibertyCity.net map (Old Goliath tree carving): with a knife 'there will be an interaction' 'where you "
                  "will carve the initials \"J+L\" in a heart'; it 'gives a big boost to the relationship stat'.",
         "sources": [LC_TREE], "main": True},
        {"claim": "GTABase (updated 24 Nov 2026): levels from Running on Empty (1/4) to Hot Together (4/4); 'you need the "
                  "top level, Hot Together, for the best ending.'",
         "sources": [GB_REL], "main": True},
    ],
    description="Part 2: carve J+L into the Old Goliath, a giant tree in Ambrosia north of Vice City (knife equipped, "
                "partner close by). Gfinity: it 'will heavily increase your relationship status.' Part 1 was yesterday: "
                "GTA 6 keeps score of Jason and Lucia's love.\nSources: Gfinity Esports, LibertyCity.net, GTABase.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GTAVI"],
)

S["gta6-boss-root"] = dict(
    # R11 real person behind a character next to Jason (real-people videos: YouTube median 2,367, the best topic).
    title="Jason's Boss in GTA 6 Is BILL From King of the Hill",
    thumb_text="JASON'S BOSS",
    hook_card="JASON'S BOSS",
    cover_lines=["JASON'S BOSS BRIAN", "IS BILL FROM", "KING OF THE HILL"],   # dry render: "JASON'S BOSS" over Jason read as Jason = Bill
    cover_frame={"shot": "launch_trailer_00026", "f": 0.5, "x": 0.5},   # Brian's Marina sign (2nd render: Jason's face under "BOSS BRIAN" read as Jason = Brian)
    headline="Jason's boss is a voice you know",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason's boss in GTA 6 has a voice you already know.", "CLIP:launch_trailer_00119", None, "curious"),
        ("That's his name on this marina: Brian's.", "CLIP:launch_trailer_00026", "BRIAN'S MARINA", None),
        ("Brian Heder gives Jason work on the side, and not the legal kind.", "OFFICIAL:vi_Brian_Heder_01",
         "BRIAN HEDER", None),
        ("He's played by Stephen Root.", "FACT", "STEPHEN ROOT|PLAYS BRIAN", None),
        ("If that name rings a bell, you know his voice from King of the Hill, as Bill.", "FACT",
         "KING OF THE HILL|BILL DAUTERIVE", "amused"),
        ("He's also in Office Space and Barry.", "FACT", "OFFICE SPACE|BARRY", None),   # dry render: Brian_Heder_02 too dark
        ("Rockstar keeps its actors quiet. But Root said it himself.", "OFFICIAL:vi_Leonida_Keys_01", None, None),
        ("He told the Associated Press: Yeah, you're gonna see me in there.", "OFFICIAL:vi_Vice_City_03",
         "QUOTE: STEPHEN ROOT", None),
        ("His reason? Too many people who knew me from King of the Hill and my voice.", "OFFICIAL:vi_Brian_Heder_03",
         None, "amused"),
        ("And his verdict on GTA 6: It's an amazing thing to look at.", "OFFICIAL:vi_Vice_City_02", None, None),
        ("So, did you hear Bill from King of the Hill in Jason's boss right away? Tell me.",
         "OFFICIAL:vi_Brian_Heder_03", None, None),   # dry render: Brian_Heder_01 at the end showed only an arm
    ],
    facts=[
        {"claim": "GosuGamers (Timothy Augustin): Rockstar's in-game credits list Stephen Root as Brian Heder; Root is "
                  "known for Barry and Office Space; Brian Heder 'employs Jason in illicit side hustles'.",
         "sources": [GOSU_CAST], "main": True},
        {"claim": "GamesRadar+ (Scott McCrae, 14 Sep 2026): Stephen Root confirmed to the Associated Press that he voices "
                  "Brian Heder: 'Yeah, you're gonna see me in there.' 'there are too many people who knew me from King of "
                  "the Hill and my voice' 'I'm so happy to be involved with it. It's an amazing thing to look at.' His "
                  "starring King of the Hill role was Bill Dauterive.",
         "sources": [GR_ROOT], "main": True},
        {"claim": "GTABase: Rockstar reminded the GTA 6 cast about NDAs after Stephen Root's reveal.",
         "sources": [GB_NDA], "main": False},
        {"claim": "Brian's Marina is shown in the GTA 6 launch trailer (aerial shot, sign 'Brian's').",
         "sources": ["https://www.rockstargames.com/VI"], "main": False},
    ],
    description="Brian Heder, the boss who gives Jason illegal side work in GTA 6, is voiced by Stephen Root: Bill "
                "Dauterive in King of the Hill, also in Office Space and Barry. Root to the AP: 'Yeah, you're gonna see "
                "me in there.'\nSources: GosuGamers (game credits), GamesRadar+ (AP interview), GTABase.",
    hashtags=["#GTA6", "#JasonDuval", "#KingOfTheHill"],
)

S["gta6-cal-moynihan"] = dict(
    # R11 real person behind a character next to Jason. Cal's actor was NOT used on 6 Dec (a writer's guess); the 7 Dec
    # read found GosuGamers citing the game's credits, plus SVG's reviewer.
    title="Jason's Friend Cal in GTA 6 Is SNL's DRUNK UNCLE",
    thumb_text="DRUNK UNCLE",
    hook_card="JASON'S FRIEND CAL",
    cover_lines=["JASON'S FRIEND CAL", "IS SNL'S DRUNK UNCLE", "THE CREDITS SAY SO"],
    cover_frame={"shot": "trailer_2_01418", "f": 0.5, "x": 0.5},   # Jason on a motorbike (faces list)
    headline="Jason's friend Cal is a famous comedian",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason's close friend in GTA 6 is a famous comedian.", "CLIP:extended_look_03869", None, "curious"),   # 8 Dec: extended_look_03021 opened on a dark, empty frame
        ("Meet Cal: Jason's friend, and the team's goofball.", "OFFICIAL:vi_Cal_Hampton_01", "CAL HAMPTON", "amused"),
        ("He works for Brian, the boss Jason works for too.", "OFFICIAL:vi_Brian_Heder_01", "BOSS: BRIAN", None),
        ("GosuGamers says the game's credits name Cal's actor: Bobby Moynihan.", "FACT",
         "BOBBY MOYNIHAN|PLAYS CAL", None),
        ("He was on Saturday Night Live from 2008 to 2017.", "FACT", "SNL|2008 TO 2017", None),
        ("On Weekend Update, he played Drunk Uncle.", "OFFICIAL:vi_Cal_Hampton_02", "DRUNK UNCLE", "amused"),
        ("SVG's reviewer says he spotted it from Cal's moves in the cutscenes alone.", "OFFICIAL:vi_Cal_Hampton_04",
         None, None),
        ("Their verdict on Cal: But he's our goofball, and that makes him invaluable to the team.",
         "OFFICIAL:vi_Cal_Hampton_03", None, None),
        ("While Lucia is in prison, Cal is Jason's main ally.", "CLIP:trailer_1_00084", None, "serious"),
        ("Would you trust Cal with a job, or is he too much of a goofball? Tell me.", "OFFICIAL:vi_Cal_Hampton_01",
         None, None),
    ],
    facts=[
        {"claim": "GosuGamers (Timothy Augustin): Rockstar's in-game credits list Bobby Moynihan as Cal; Moynihan is "
                  "known for Saturday Night Live; Cal Hompton is 'a close friend of Jason Duval'.",
         "sources": [GOSU_CAST], "main": True},
        {"claim": "SVG (Zak Wojnar, 20 Nov 2026): after noting Cal's physicality in the performance-capture cutscenes, "
                  "'that's Bobby Moynihan!'; Moynihan was on Saturday Night Live from 2008 to 2017, known for Weekend "
                  "Update's Drunk Uncle; Cal works for Brian Heder and is Jason's main ally while Lucia is in prison; "
                  "'But he's our goofball, and that makes him invaluable to the team.'",
         "sources": [SVG_CAL], "main": True},
        {"claim": "GosuGamers: Brian Heder 'employs Jason in illicit side hustles'.", "sources": [GOSU_CAST], "main": False},
    ],
    description="Cal, Jason's goofball friend in GTA 6, is played by Bobby Moynihan (Saturday Night Live 2008-2017, "
                "Weekend Update's Drunk Uncle), per the game's credits (GosuGamers) and SVG's reviewer.\n"
                "Sources: GosuGamers, SVG.",
    hashtags=["#GTA6", "#JasonDuval", "#SNL"],
)


# ---- 9 Dec 2026 (daily run 8 Dec): G1 dive story (E9 part 1), G1 "wasted" cut, R11 Lucia's mom, Kenton, Raul ----
FOX = "https://www.youtube.com/watch?v=Ri94O2FlMGw"
ALU_ISLAND = "https://www.alucare.fr/en/gta-6-soluce-mission-island-dreams/"
AYTHER_KENTON = "https://ayther.fr/gta-6-qui-est-kenton-rees-le-chasseur-de-tresors/"
SHACK_CAST = "https://www.shacknews.com/article/151450/gta6-voice-cast"
VGC_CAST = "https://www.videogameschronicle.com/guide/gta-6-full-cast-confirmed-every-actor-in-grand-theft-auto-6/"
PPX_MIA = "https://www.powerpyx.com/gta-6-mia-caminos-character/"
WIKI_MIA = "https://gta.wiki/w/Mia_Caminos"
IMDB_ROSELYN = "https://m.imdb.com/name/nm0761052"
GLP_PEREZ = "https://www.golocalprov.com/lifestyle/a-rhode-islander-has-a-starring-role-in-grand-theft-auto-6"
BOOM_CHARS = "https://www.gtaboom.com/every-gta-6-character-confirmed-so-far-156f"

S["gta6-jason-dive"] = dict(
    # G1 gameplay story + E9 part 1 (part 2 on 10 Dec 17:00: Sir Todd Bancroft, from the same Fox cutscene). F69: shorter
    # lines, the shark in the first 8 s, the story ends on a person walking in (open loop for part 2).
    title="Jason Went Treasure Diving in GTA 6 With a SHARK 💀",
    thumb_text="SHARK DIVE",
    hook_card="JASON WENT DIVING",
    cover_lines=["JASON WENT DIVING", "A SHARK SHOWED UP", "THEN A RIVAL WALKED IN"],
    cover_frame={"shot": "free_Ri94O2FlMGw_00240", "f": 0.05, "x": 0.4},   # dry render: shark above Jason (00180 put the shark under the logo)
    headline="Jason went treasure diving",
    open="motion",
    experiment="G1-E9-part1",
    beats=[
        ("Jason went treasure diving in GTA 6, right next to a boat on fire.", "CLIP:free_Ri94O2FlMGw_00000", None, "amused"),
        ("He jumped in anyway.", "CLIP:free_Ri94O2FlMGw_00120", None, None),
        ("Then a shark showed up. Right next to him.", "CLIP:free_Ri94O2FlMGw_00180", None, "excited"),
        ("He just kept swimming.", "CLIP:free_Ri94O2FlMGw_00240", None, None),
        ("He came up in the middle of the wreck,", "CLIP:free_Ri94O2FlMGw_00337", None, None),
        ("right next to the burning boat.", "CLIP:free_Ri94O2FlMGw_00660", None, None),
        ("Then he drove back to the islands like nothing happened.", "CLIP:free_Ri94O2FlMGw_02533", None, None),
        ("His boss Kenton: come here, look at this.", "CLIP:free_Ri94O2FlMGw_02778", None, None),
        ("Got to be over two hundred years old.", "CLIP:free_Ri94O2FlMGw_02807", None, "amused"),
        ("He just needs the right buyer. A couple thousand, at least.", "CLIP:free_Ri94O2FlMGw_02867", None, None),
        ("And then this guy walked in.", "CLIP:free_Ri94O2FlMGw_03098", None, "serious"),
        ("Friend or rival? Guess in the comments. Part 2 tomorrow, same time.", "CLIP:free_Ri94O2FlMGw_03338", None, None),
    ],
    facts=[
        {"claim": "Gameplay video 'Gta 6 Free To Use Gameplay No Copyright ... #20' (Fox - No Copyright Gameplay) shows the "
                  "player in scuba gear by a burning boat, a shark beside him underwater, surfacing among wreck debris, "
                  "driving a boat to an island village, walking into the Island Dreams dive shop, and a cutscene with "
                  "subtitles 'What up, man? Come here. Look at this', 'Got to be over two hundred years old', 'I have to "
                  "find the right buyer. A couple thousand at least, though', then a man arriving ('Kenton. Sir Todd').",
         "sources": [FOX], "main": True},
        {"claim": "Alucare walkthrough: the Island Dreams mission (Kenton Rees's dive business) is played as Jason; Kenton "
                  "is a friend of Brian's and mentions his rival, Sir Todd Bancroft.",
         "sources": [ALU_ISLAND], "main": True},
    ],
    description="Jason dives next to a burning boat, meets a shark, and brings his find to Kenton's dive shop. Then "
                "someone walks in. Part 2 tomorrow. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

S["gta6-jason-wasted"] = dict(
    # G1 test: a fail cut (one character trait, three escalating disasters, each ending on the Wasted screen).
    title="Jason Keeps Getting WASTED in GTA 6 💀",
    thumb_text="WASTED",
    hook_card="JASON KEEPS DYING",
    cover_lines=["JASON KEEPS DYING", "EVERY TIME HIS FAULT", "WHICH WAS DUMBEST"],
    cover_frame={"shot": "extended_look_03869", "f": 0.5, "x": 0.32},   # Jason face (faces list); dry render: the police shot showed his back
    headline="Jason keeps getting wasted",
    open="motion",
    experiment="G1-fail-cut",
    beats=[
        ("Jason keeps getting wasted in GTA 6, and every time, it's his own fault.",
         "CLIP:free_OeD5o14j6sw_r0335_00350", None, "amused"),
        ("Once, he ran into an army base", "CLIP:free_Rg-AzVZzfOs_r0125_00060", None, None),
        ("and took a tank.", "CLIP:free_Rg-AzVZzfOs_r0125_00120", None, "excited"),
        ("The whole base blew up.", "CLIP:free_Rg-AzVZzfOs_r0125_00840", None, None),
        ("Wasted.", "CLIP:free_Rg-AzVZzfOs_r0125_01375", None, "amused"),
        ("Another time, he did donuts on the beach in a stolen sports car.", "CLIP:free_OeD5o14j6sw_r0335_00060", None, None),
        ("Then he got on a dirt bike with almost no health", "CLIP:free_OeD5o14j6sw_r0335_01000", None, None),
        ("and hit a car.", "CLIP:free_OeD5o14j6sw_r0335_01170", None, None),
        ("Wasted again.", "CLIP:free_OeD5o14j6sw_r0335_01230", None, "amused"),
        ("And once, he ran straight at a prison", "CLIP:free_fIyXySnqDi8_r0196_00360", None, None),
        ("and picked a fight with the police.", "CLIP:free_fIyXySnqDi8_r0196_00640", None, "excited"),
        ("You know how that ended.", "CLIP:free_fIyXySnqDi8_r0412_00025", None, None),
        ("And he always comes back like nothing happened. Which one was the dumbest? Tell me.",
         "CLIP:free_fIyXySnqDi8_r0412_00220", None, None),
    ],
    facts=[
        {"claim": "Gameplay videos (channel GTA 6 No Copyright Gameplay): Rg-AzVZzfOs shows Jason running into a military "
                  "base, taking a tank, explosions and the Wasted screen; OeD5o14j6sw shows a stolen silver sports car doing "
                  "donuts on a beach, Jason on a dirt bike with a red-edged screen, crashing into a car and the Wasted "
                  "screen; fIyXySnqDi8 shows Jason running at a prison, fighting the police, the Wasted screen and Jason "
                  "standing with his hands on his hips.",
         "sources": [RG, OE, FY], "main": True},
    ],
    description="An army tank, a beach and a prison: three times Jason got wasted in GTA 6, and all three were his own "
                "fault. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

S["gta6-lucia-mom"] = dict(
    # R11 real person behind a character in Lucia's life (real-people videos: the best topic).
    title="Lucia's MOM in GTA 6 Is a Hollywood STAR",
    thumb_text="LUCIA'S MOM",
    hook_card="LUCIA'S MOM",
    cover_lines=["LUCIA'S MOM", "IS FROM RUSH HOUR 2", "SHE DOESN'T LIKE JASON"],
    cover_frame={"shot": "extended_look_10196", "f": 0.5, "x": 0.5},   # Lucia close-up, bright
    headline="Lucia's mom is a Hollywood star",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Lucia's mom in GTA 6 is played by a Hollywood star.", "CLIP:extended_look_10196", None, "curious"),
        ("Her name is Mia Caminos, and she calls her daughter Lucita.", "CLIP:extended_look_10132", "LUCIA", None),
        ("She's played by Roselyn Sanchez, voice and motion capture.", "FACT", "ROSELYN SANCHEZ|PLAYS MIA", None),
        ("Yes, the Roselyn Sanchez from Rush Hour 2 and Devious Maids.", "FACT", "RUSH HOUR 2|DEVIOUS MAIDS", "excited"),
        ("In the game, Mia is a real estate agent.", "FACT", "MIA CAMINOS|REAL ESTATE AGENT", None),
        ("Lucia steals her a red car.", "CLIP:launch_trailer_00263", None, "amused"),
        ("And Jason? Mia does not like him.", "CLIP:trailer_2_00795", None, None),
        ("Because Lucia told her a story: that Jason isn't into being a dad.", "CLIP:extended_look_07899", None, None),
        ("She even wants Lucia to come work with her in real estate.", "CLIP:extended_look_10196", None, None),
        ("Win over Lucia's mom, or stay away? Tell me.", "CLIP:trailer_1_00728", None, None),
    ],
    facts=[
        {"claim": "VGC full cast list: 'Mia Caminos — Roselyn Sanchez'. GTA Wiki: Mia Caminos is voiced and "
                  "motion-captured by Roselyn Sanchez; she is Lucia Caminos's mother and a real estate agent; Lucia "
                  "steals a red Greta for Mia so she can appear successful to clients.",
         "sources": [VGC_CAST, WIKI_MIA], "main": True},
        {"claim": "PowerPyx: 'Mia Caminos is Lucia's mother'; a real estate agent who offers Lucia to come work with her "
                  "in the real estate business; calls her daughter 'Lucita'; doesn't like Jason because Lucia invented a "
                  "story that Jason isn't 'into being a dad'.",
         "sources": [PPX_MIA], "main": True},
        {"claim": "IMDb: Roselyn Sanchez played Isabella Molina in Rush Hour 2 (2001) and Carmen Luna in Devious Maids.",
         "sources": [IMDB_ROSELYN], "main": True},
    ],
    description="Lucia's mother in GTA 6, Mia Caminos, is played by Roselyn Sanchez (Rush Hour 2, Devious Maids). Mia is "
                "a real estate agent, calls Lucia 'Lucita', and does not like Jason.\n"
                "Sources: VGC (cast list), GTA Wiki, PowerPyx, IMDb.",
    hashtags=["#GTA6", "#LuciaCaminos", "#RushHour2"],
)

S["gta6-kenton-montano"] = dict(
    # R11 real person behind Jason's dive boss; same day as the dive story (gameplay shots of Kenton).
    title="Jason's Dive Boss in GTA 6 Is a Real SOCA STAR",
    thumb_text="SOCA STAR",
    hook_card="JASON'S DIVE BOSS",
    cover_lines=["JASON'S DIVE BOSS", "IS A REAL SOCA STAR", "MACHEL MONTANO"],
    cover_frame={"shot": "free_Ri94O2FlMGw_04725", "f": 0.5, "x": 0.55},   # Kenton smiling at his counter (2nd dry render: 02867 at f 0.5 showed a window)
    headline="Jason's dive boss is a real star",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason's dive boss in GTA 6 is a superstar.", "CLIP:launch_trailer_00119", None, "curious"),
        ("Meet Kenton Rees. He runs Island Dreams, a dive shop in Key Lento,", "CLIP:free_Ri94O2FlMGw_04725",
         "KENTON REES", None),
        ("and he hunts treasure in the wrecks of the Keys.", "CLIP:free_Ri94O2FlMGw_02533", None, None),
        ("He's from Trinidad, and he's an old friend of Brian, Jason's boss.", "CLIP:free_Ri94O2FlMGw_02778", None, None),
        ("He's played by Machel Montano,", "FACT", "MACHEL MONTANO|PLAYS KENTON", "excited"),
        ("a soca star from Trinidad and Tobago, and one of the best-known soca artists in the world.",
         "CLIP:free_Ri94O2FlMGw_02867", None, None),
        ("Shacknews says he's worked with Pitbull, Boyz II Men and Ariana Grande.", "FACT",
         "PITBULL, BOYZ II MEN|ARIANA GRANDE", None),
        ("It's his first time in a GTA game.", "CLIP:free_Ri94O2FlMGw_04725", None, None),
        ("Did you know Jason's dive boss was a soca legend? Tell me.", "CLIP:free_Ri94O2FlMGw_02867", None, None),
    ],
    facts=[
        {"claim": "Ayther: Kenton Rees is a treasure hunter from Trinidad who runs Island Dreams, a dive shop and boat "
                  "rental in Key Lento, searches the wrecks of the Keys, is an old friend of Brian; played by Machel "
                  "Montano, 'star de la soca venue de Trinité-et-Tobago', 'l'un des artistes de soca les plus connus au "
                  "monde' (one of the best-known soca artists in the world); his first appearance in the series.",
         "sources": [AYTHER_KENTON], "main": True},
        {"claim": "Shacknews: 'Treasure hunter Kenton Rees is voiced by Machel Montano'; he has collaborated with Pitbull, "
                  "Boyz II Men, and Ariana Grande. VGC cast list: 'Kenton Rees — Machel Montano'.",
         "sources": [SHACK_CAST, VGC_CAST], "main": True},
        {"claim": "GosuGamers: Brian Heder employs Jason in illicit side hustles (Brian is Jason's boss).",
         "sources": [GOSU_CAST], "main": False},
        {"claim": "Fox's free-to-use gameplay #20 shows Kenton's Island Dreams shop with a Trinidad and Tobago flag on the wall.",
         "sources": [FOX], "main": False},
    ],
    description="Kenton Rees, the Key Lento treasure hunter who runs Island Dreams in GTA 6, is played by Machel Montano, "
                "the soca star from Trinidad and Tobago.\nSources: Ayther, Shacknews, VGC. Gameplay: Fox (free to use).",
    hashtags=["#GTA6", "#MachelMontano", "#Soca"],
)

S["gta6-raul-perez"] = dict(
    # R11 real person behind the bank robber in Jason and Lucia's world.
    title="GTA 6's Bank Robber Raul Is a BLUE BLOODS Actor",
    thumb_text="BLUE BLOODS",
    hook_card="THE BANK ROBBER",
    cover_lines=["GTA'S BANK ROBBER RAUL", "IS A BLUE BLOODS ACTOR", "MEET MANNY PEREZ"],
    cover_frame={"image": "img5"},   # Raul in a white suit (vi_Raul_Bautista_04), face clear (dry render: masked Lucia under "RAUL" read as Lucia = Raul)
    headline="The bank robber is a real actor",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason and Lucia rob stores.", "CLIP:trailer_1_00686", None, "curious"),
        ("But Raul Bautista robs banks, and he's always on the hunt for talent.", "OFFICIAL:vi_Raul_Bautista_01",
         "RAUL BAUTISTA", None),
        ("Rockstar sums him up: confidence, charm and cunning.", "OFFICIAL:vi_Raul_Bautista_02", "QUOTE: ROCKSTAR", None),
        ("He's played by Manny Perez.", "FACT", "MANNY PEREZ|PLAYS RAUL", "excited"),
        ("Born in the Dominican Republic, he moved to Rhode Island at eight and grew up in South Providence.",
         "OFFICIAL:vi_Raul_Bautista_03", None, None),
        ("You've seen him in Blue Bloods and Sound of Freedom.", "FACT", "BLUE BLOODS|SOUND OF FREEDOM", None),
        ("His words on GTA 6: This has been a fun journey, a long journey,", "OFFICIAL:vi_Raul_Bautista_01",
         "QUOTE: MANNY PEREZ", None),
        ("and I've met some amazing people, worked with some amazing cast and crew.", "OFFICIAL:vi_Raul_Bautista_04",
         None, None),
        ("Would you trust Raul with a heist, or keep it to Jason and Lucia? Tell me.", "OFFICIAL:vi_Raul_Bautista_02",
         None, None),
    ],
    facts=[
        {"claim": "GoLocalProv: Manny Perez, born in the Dominican Republic, moved to Rhode Island at eight and grew up in "
                  "South Providence; plays Raul Bautista, who has 'confidence, charm and cunning,' per Rockstar; known for "
                  "Blue Bloods, Sound of Freedom and Pride and Glory; quote: 'This has been a fun journey, a long journey, "
                  "and I've met some amazing people, worked with some amazing cast and crew'. VGC: 'Raul Bautista — Manny "
                  "Perez'.",
         "sources": [GLP_PEREZ, VGC_CAST], "main": True},
        {"claim": "Rockstar's description of Raul: 'a seasoned bank robber always on the hunt for talent'.",
         "sources": [BOOM_CHARS], "main": True},
    ],
    description="Raul Bautista, GTA 6's seasoned bank robber, is played by Manny Perez (Blue Bloods, Sound of Freedom), "
                "who grew up in South Providence, Rhode Island.\nSources: GoLocalProv, VGC (cast list), GTA BOOM "
                "(Rockstar's description).",
    hashtags=["#GTA6", "#GTAVI", "#BlueBloods"],
)


UPQ = "https://www.youtube.com/watch?v=UpQ-zMzDpCg"
HMN = "https://www.youtube.com/watch?v=8HmNyGA5noA"
S["gta6-lucia-drive-thru"] = dict(
    # G1 (8 Dec session, new Mac footage): one moment with the game's own words on screen (F69/F70): the drive-thru
    # refuses Lucia's dirt bike, then her first robbery. Ftug "My First Robbery".
    title="Lucia Tried a DRIVE-THRU on a Dirt Bike in GTA 6 💀",
    thumb_text="DRIVE-THRU",
    hook_card="LUCIA'S FIRST ROBBERY",
    cover_lines=["LUCIA'S FIRST ROBBERY", "STARTED AT THE", "TACO DRIVE-THRU"],
    cover_frame={"shot": "free_UpQ-zMzDpCg_r0000_00460", "f": 0.3, "x": 0.45},   # Lucia at the counter, the clerk above the logo (dry render: her bandana face sits under the logo and the minimap)
    headline="Lucia's first robbery",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Before her first robbery in GTA 6, Lucia rode her dirt bike up to a drive-thru.",
         "CLIP:free_UpQ-zMzDpCg_r0000_00050", None, "amused"),
        ("The game said: you can't use the drive-thru in this vehicle.", "FACT", "YOU CAN'T USE THE|DRIVE-THRU", None),
        ("So she went to the gas station instead.", "CLIP:free_UpQ-zMzDpCg_r0000_00115", None, None),
        ("She hid the bike in the trees,", "CLIP:free_UpQ-zMzDpCg_r0000_00170", None, None),
        ("pulled on a bandana,", "CLIP:free_UpQ-zMzDpCg_r0000_00720", None, None),
        ("and ran for the store.", "CLIP:free_UpQ-zMzDpCg_r0000_00280", None, None),
        ("She went straight for the clerk.", "CLIP:free_UpQ-zMzDpCg_r0000_00460", None, "excited"),
        ("Out the door, gun in hand.", "CLIP:free_UpQ-zMzDpCg_r0000_00596", None, None),
        ("Back to the bike,", "CLIP:free_UpQ-zMzDpCg_r0000_00750", None, None),
        ("and gone through the woods.", "CLIP:free_UpQ-zMzDpCg_r0000_00790", None, None),
        ("Would you have got the tacos first? Be honest.", "CLIP:free_UpQ-zMzDpCg_r0000_00000", None, "amused"),
    ],
    facts=[
        {"claim": "Gameplay video 'Gta 6 My First Robbery ... Free To Use Gameplay' (Ftug - No Copyright Gameplay) shows "
                  "Lucia on a dirt bike at the Taco Bomb drive-thru with the game message 'You can't use the drive-thru in "
                  "this vehicle.', riding to the Alpha gas station, leaving the bike in the trees, a red bandana over her "
                  "face, going into the store to the clerk, walking out with a pistol, and riding off through the woods.",
         "sources": [UPQ], "main": True},
    ],
    description="Lucia's first robbery in GTA 6 starts with a drive-thru that will not serve her dirt bike. Then the gas "
                "station. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#Lucia", "#GTA6Gameplay"],
)

S["gta6-jason-car-sea"] = dict(
    # G1 + E9 part 1 (part 2: gta6-jason-island-fight, next day same slot). The hook is the action itself (F66).
    title="Jason Drove His Car Straight Into the SEA in GTA 6 💀",
    thumb_text="INTO THE SEA",
    hook_card="JASON VS THE SEA",
    cover_lines=["JASON DROVE HIS CAR", "INTO THE SEA", "THEN TOOK A BOAT"],
    cover_frame={"shot": "free_8HmNyGA5noA_r0120_00240", "f": 0.2, "x": 0.5},   # SUV driving into the sea beside the boat (dry render: 00260 was a blurred roof close-up)
    headline="Jason drove into the sea",
    open="motion",
    experiment="G1-E9-part1",
    beats=[
        ("Jason drove his car straight into the sea in GTA 6.", "CLIP:free_8HmNyGA5noA_r0120_00260", None, "amused"),
        ("Here's how. He was flying down a sandy track,", "CLIP:free_8HmNyGA5noA_r0120_00060", None, None),
        ("then the road ran out,", "CLIP:free_8HmNyGA5noA_r0120_00210", None, None),
        ("and he just kept going.", "CLIP:free_8HmNyGA5noA_r0120_00240", None, "excited"),
        ("He swam to the boat right next to it,", "CLIP:free_8HmNyGA5noA_r0120_00280", None, None),
        ("climbed in,", "CLIP:free_8HmNyGA5noA_r0120_00310", None, None),
        ("and drove off like this was the plan all along.", "CLIP:free_8HmNyGA5noA_r0120_00370", None, "amused"),
        ("He was headed for an island.", "CLIP:free_8HmNyGA5noA_r0215_00030", None, None),
        ("And on that island, this guy walked straight up to him. Part 2 tomorrow, same time.",
         "CLIP:free_8HmNyGA5noA_r0215_00120", None, "serious"),
    ],
    facts=[
        {"claim": "Gameplay video 'GTA 6 No Copyright Gameplay 4K 60FPS | Kingfishers Robbery Operation Mission' (GTA 6 No "
                  "Copyright Gameplay) shows Jason's green SUV racing down a sandy track and driving into the sea beside a "
                  "small boat, Jason climbing out and swimming to the boat, driving the boat to an island beach camp, and a "
                  "man in a blue tank top walking up to him.",
         "sources": [HMN], "main": True},
    ],
    description="Jason drives his SUV straight into the sea, swims to a boat and heads for an island. Someone is waiting. "
                "Part 2 tomorrow. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

S["gta6-jason-island-fight"] = dict(
    # G1 + E9 part 2 of gta6-jason-car-sea (same slot, next day). Swearing subtitles are blurred in the media cut.
    title="Jason Picked the WRONG Beach in GTA 6 💀",
    thumb_text="WRONG BEACH",
    hook_card="JASON VS THE ISLAND",
    cover_lines=["JASON WALKED INTO", "THE WRONG BEACH CAMP", "ONE WAS LEFT STANDING"],
    cover_frame={"shot": "free_8HmNyGA5noA_r0215_00210", "f": 0.5, "x": 0.5},   # the beach fight
    headline="Jason picked the wrong beach",
    open="motion",
    experiment="G1-E9-part2",
    beats=[
        ("Jason ended up in a three-on-one fight on an island in GTA 6.", "CLIP:free_8HmNyGA5noA_r0215_00210", None, "excited"),
        ("Yesterday he sank his car to get here.", "CLIP:free_8HmNyGA5noA_r0120_00260", None, None),
        ("He took a boat across,", "CLIP:free_8HmNyGA5noA_r0120_00370", None, None),
        ("walked into a camp on the beach,", "CLIP:free_8HmNyGA5noA_r0215_00030", None, None),
        ("and this guy walked straight up to him.", "CLIP:free_8HmNyGA5noA_r0215_00120", None, None),
        ("Then two more joined in.", "CLIP:free_8HmNyGA5noA_r0215_00255", None, "excited"),
        ("Jason was the last one standing.", "CLIP:free_8HmNyGA5noA_r0215_00310", None, None),
        ("Then he went through their stuff like nothing happened.", "CLIP:free_8HmNyGA5noA_r0215_00340", None, "amused"),
        ("Would you have stayed on the boat? Be honest.", "CLIP:free_8HmNyGA5noA_r0120_00310", None, None),
    ],
    facts=[
        {"claim": "Gameplay video 'GTA 6 No Copyright Gameplay 4K 60FPS | Kingfishers Robbery Operation Mission' (GTA 6 No "
                  "Copyright Gameplay) shows Jason arriving by boat at a beach camp, a man in a blue tank top walking up to "
                  "him, a fist fight with three men, the men on the sand with Jason standing, and Jason searching the camp.",
         "sources": [HMN], "main": True},
    ],
    description="Part 2: Jason reaches the island and walks into the wrong beach camp. Three against one. Real GTA 6 "
                "gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)


S["gta6-sir-todd"] = dict(
    # G1 + E9 part 2 of gta6-jason-dive (same 17:00 slot, next day). 9 Dec: the shirtless man in a cap and sunglasses
    # in this cutscene is Jason (same look as the dive shop shots from behind); lines only from on-screen subtitles.
    title="Jason Met His Boss's RIVAL in GTA 6 💀",
    thumb_text="THE RIVAL",
    hook_card="SIR TODD WALKED IN",
    cover_lines=["SIR TODD WALKED IN", "HE HUNTS TREASURE TOO", "JASON DIDN'T BLINK"],
    cover_frame={"shot": "free_Ri94O2FlMGw_03932", "f": 0.5, "x": 0.22},   # Sir Todd looking up, face in the top third
    headline="The rival walked in",
    open="motion",
    experiment="G1-E9-part2",
    beats=[
        ("Jason's boss's rival just walked into the dive shop in GTA 6.",
         "CLIP:free_Ri94O2FlMGw_03450", None, "serious"),
        ("His name? Sir Todd Bancroft.", "CLIP:free_Ri94O2FlMGw_03098", "SIR TODD", None),
        ("He bragged he swam two wrecks this week, allegedly unexplored.", "CLIP:free_Ri94O2FlMGw_03992", None, "amused"),
        ("Then he went through the shelves. I always find something.", "CLIP:free_Ri94O2FlMGw_03386", None, None),
        ("His friend smirked: you guys are so screwed.", "CLIP:free_Ri94O2FlMGw_03848", None, None),
        ("Jason: I don't like threats, man.", "CLIP:free_Ri94O2FlMGw_03871", None, "serious"),
        ("Sir Todd looked around the whole shop,", "CLIP:free_Ri94O2FlMGw_03932", None, None),
        ("and promised: now, I will find proof.", "CLIP:free_Ri94O2FlMGw_04030", None, None),
        ("Who finds the next treasure first, Jason or Sir Todd? Tell me.", "CLIP:free_Ri94O2FlMGw_04725", None, None),
    ],
    facts=[
        {"claim": "Gameplay video 'Gta 6 Free To Use Gameplay No Copyright ... #20' (Fox - No Copyright Gameplay), Island "
                  "Dreams cutscene with subtitles: a man in a floral shirt walks in ('Kenton. Sir Todd'), 'I swam two "
                  "wrecks this week, that were allegedly unexplored', 'Not me. I am Sir Todd Bancroft', he searches a "
                  "shelf ('I always find something'), a man in a teal tank top: 'You guys are so screwed', the shirtless "
                  "man in a cap and sunglasses: 'I don't like threats, man', Sir Todd: 'no, no. Now, I will find proof.'",
         "sources": [FOX], "main": True},
        {"claim": "Alucare walkthrough: the Island Dreams mission is played as Jason; Kenton Rees runs the dive business "
                  "(Jason's boss there) and mentions his rival, Sir Todd Bancroft.",
         "sources": [ALU_ISLAND], "main": True},
    ],
    description="Part 2: after Jason's treasure dive, Kenton's rival Sir Todd Bancroft walks into the dive shop. Real "
                "GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

HNHH_DIMEZ = "https://www.hotnewhiphop.com/1017143-krissy-celess-hood-brat-real-dimez-gta-vi"
RB_CAST = "https://redbull.com/int-en/gta-6-characters-cast"
GI_CHARS = "https://www.gameinformer.com/2025/05/06/rockstar-details-9-of-grand-theft-auto-vi-presumably-many-many-characters"
S["gta6-real-dimez"] = dict(
    # R11 real people behind characters (9 Dec run). No name label on either woman: the stills do not say who is who.
    title="GTA 6's Real Dimez Are REAL Miami Rappers",
    thumb_text="REAL DIMEZ",
    hook_card="THE REAL DIMEZ",
    cover_lines=["THE REAL DIMEZ", "ARE REAL RAPPERS", "FROM MIAMI"],
    cover_frame={"image": "img2", "zone": "lower"},   # Roxy (ROXY on her jacket), official still; dry render: a "shot" key fell back to Lucia
    headline="The Real Dimez are real rappers",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Two real Miami rappers are hiding in GTA 6, right next to Jason and Lucia.", "CLIP:extended_look_07899", None,
         "curious"),
        ("They play the Real Dimez.", "OFFICIAL:vi_Real_Dimez_03", None, None),
        ("In the game, Bae-Luxe and Roxy have been friends since school, and they live on social media.",
         "OFFICIAL:vi_Real_Dimez_04", None, None),
        ("They made money shaking down local drug dealers, then turned it into rap.", "OFFICIAL:vi_Real_Dimez_01",
         None, None),
        ("Now they're signed to Only Raw Records, Dre'Quan Priest's label.", "OFFICIAL:vi_DreQuan_Priest_04", None, None),
        ("Roxy is Krissy Celess, a Miami rapper.", "FACT", "KRISSY CELESS|PLAYS ROXY", "excited"),
        ("Bae-Luxe is Hood Brat, from Love and Hip Hop Miami.", "FACT", "HOOD BRAT|PLAYS BAE-LUXE", None),
        ("Krissy announced it herself: I can finally announce that I play Roxy Rashad of The Real Dimez.",
         "OFFICIAL:vi_Real_Dimez_03", "QUOTE: KRISSY CELESS", None),
        ("And in real life, the two of them dropped a song together this year.", "OFFICIAL:vi_Real_Dimez_04", None,
         "amused"),
        ("Would you play the Real Dimez on the radio in GTA 6? Tell me.", "OFFICIAL:vi_Real_Dimez_01", None, None),
    ],
    facts=[
        {"claim": "VGC full cast list: 'Roxy Rashad — Krissy Celess', 'Bae-Luxe — Hood Brat'. HotNewHipHop (26 Nov 2026): "
                  "Hood Brat and Krissy Celess 'voice Bae-Luxe and Roxy Rashad, the fictional duo known as Real Dimez'; "
                  "both are Miami rappers; Hood Brat joined Love & Hip Hop: Miami as a main cast member in season three; "
                  "Celess on X: 'I can finally announce that I play Roxy Rashad of The Real Dimez.'; 'F.A.B.' with Hood "
                  "Brat (April 2026); the duo is signed to Only Raw Records, run by Dre'Quan Priest.",
         "sources": [VGC_CAST, HNHH_DIMEZ], "main": True},
        {"claim": "Red Bull (GTA 6 characters): 'Bae-Luxe and Roxy have been friends since secondary school'; before music "
                  "they made money extorting local drug dealers, then turned it into rap and social media content; they "
                  "signed with Only Raw Records, Dre'Quan Priest's label. Game Informer: they are high school friends and "
                  "'heavily invested in social media'.",
         "sources": [RB_CAST, GI_CHARS], "main": True},
    ],
    description="GTA 6's rap duo the Real Dimez, Bae-Luxe and Roxy, are played by real Miami rappers Hood Brat and Krissy "
                "Celess.\nSources: VGC (cast list), HotNewHipHop, Red Bull, Game Informer.",
    hashtags=["#GTA6", "#RealDimez", "#GTAVI"],
)


GR_JASON_QUIET = ("https://gamesradar.com/uk/games/grand-theft-auto/gta-6s-narrative-lead-says-jasons-reserved-demeanor-"
                  "was-inspired-by-a-1972-crime-movie-and-research-we-were-doing-around-veterans")
S["gta6-jason-quiet"] = dict(
    # R11 people story (9 Dec run): Rockstar's own words on why Jason barely talks (Rupert Humphries to Destructoid,
    # reported by GamesRadar 21 Nov 2026). The payoff is a real in-game line from Jason (Fox gameplay, subtitled).
    title="Jason Barely TALKS in GTA 6, and Rockstar Says Why",
    thumb_text="JASON'S SILENCE",
    hook_card="JASON BARELY TALKS",
    cover_lines=["JASON BARELY TALKS", "INSPIRED BY MCQUEEN", "AND ARMY RANGERS"],
    cover_frame={"shot": "trailer_2_00976", "f": 0.2, "x": 0.46},   # Jason close-up in a car (faces list)
    headline="Why Jason barely talks",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason barely talks in GTA 6. Rockstar did it on purpose.", "CLIP:free_Ri94O2FlMGw_03450", None, "curious"),
        ("Rupert Humphries, Rockstar's head of narrative, said where it came from.", "FACT",
         "RUPERT HUMPHRIES|ROCKSTAR NARRATIVE", None),
        ("A crime movie from 1972: Sam Peckinpah's The Getaway.", "FACT", "THE GETAWAY|1972", None),
        ("Its star, Steve McQueen, was famous for pulling lines out of scripts,", "OFFICIAL:vi_Jason_Duval_09",
         None, None),
        ("and saying things with his presence alone.", "OFFICIAL:vi_Jason_Duval_02", None, None),
        ("Rockstar wanted some of that in Jason.", "OFFICIAL:vi_Jason_Duval_01", None, "serious"),
        ("Jason did a stint in the Army, and it matched their research on veterans, especially former Army Rangers.",
         "CLIP:free_Rg-AzVZzfOs_r0125_00060",
         None, None),
        ("In the game, they're called Marauders.", "FACT", "IN THE GAME|MARAUDERS", None),
        ("Men who typically aren't running their mouths, unless it's strictly necessary.",
         "CLIP:free_Ri94O2FlMGw_03580", None, None),
        ("A rival's friend: you guys are so screwed.", "CLIP:free_Ri94O2FlMGw_03848", None, None),
        ("Jason: I don't like threats, man.", "CLIP:free_Ri94O2FlMGw_03871", None, "amused"),
        ("Quiet Jason, or should he talk more? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_03", None, None),
    ],
    facts=[
        {"claim": "GamesRadar (21 Nov 2026): Rupert Humphries, senior vice president of narrative at Rockstar Games, in a "
                  "statement to Destructoid, said of similar crime movies 'one of the ones that really stood out was [Sam] "
                  "Peckinpah's The Getaway' (1972); Steve McQueen 'was famous for pulling lines out of scripts and saying "
                  "things with his presence alone'; the team wanted Jason to have some of that; it 'resonated with the "
                  "research we were doing around veterans and particularly former Army Rangers', called 'Marauders' in "
                  "the game's world, men who 'typically aren't running their mouths or reacting to something unless it's "
                  "strictly necessary'.",
         "sources": [GR_JASON_QUIET], "main": True},
        {"claim": "Gameplay video 'Gta 6 Free To Use Gameplay No Copyright ... #20' (Fox - No Copyright Gameplay), Island "
                  "Dreams mission (played as Jason, per Alucare): after 'You guys are so screwed', the shirtless man in a "
                  "cap and sunglasses (Jason) says 'I don't like threats, man' (subtitle).",
         "sources": [FOX, ALU_ISLAND], "main": True},
        {"claim": "GamesRadar+ (5 Oct 2026): Rockstar introduced Jason as someone who spent 'a stint in the Army trying "
                  "to shake off his troubled teens'.",
         "sources": ["https://gamesradar.com/games/grand-theft-auto/gta-6-story-lead-insists-rockstar-didnt-want-to-make-"
                     "any-kind-of-statement-with-jasons-ex-military-background"], "main": True},
    ],
    description="Why does Jason barely talk in GTA 6? Rockstar's Rupert Humphries says Steve McQueen in The Getaway "
                "(1972) and research on former Army Rangers shaped him.\nSources: GamesRadar (Destructoid statement), "
                "Alucare; gameplay: Fox - No Copyright Gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTAVI"],
)


# ---- 11 Dec 2026 Shorts (written by the 10 Dec run): G1 stays at the 2-a-day minimum (wasted + dive also stayed in
# band, F77); the other three are people stories with famous names (mom 1,767 YouTube beat obscure names: Kenton 661).
PP_TOMAS = "https://www.powerpyx.com/?p=376152"
PP_LORENA = "https://www.powerpyx.com/?p=376259"
TW_TOMAS = "https://techwiser.com/gta-6-tomas-tommy/"
S["gta6-jason-secret-son"] = dict(
    # R11 people story about Jason + Lucia. Two guides agree (PowerPyx, TechWiser): Tomás is Jason and Lucia's son,
    # Lucia never told Jason, her aunt Lorena raises him while Lucia is in prison. The gold chain is TechWiser only.
    title="Jason Has a SECRET Son in GTA 6",
    thumb_text="SECRET SON",
    hook_card="JASON HAS A SON",
    cover_lines=["JASON HAS A SON", "LUCIA NEVER TOLD HIM", "HIS NAME IS TOMMY"],
    cover_frame={"shot": "extended_look_10132", "f": 0.5, "x": 0.4},   # Lucia face clear, Jason behind (dry renders: the Jason frame was blurred, the prison frame a silhouette)
    headline="Jason didn't know he had a son",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason has a son in GTA 6, and for a long time, he had no idea.", "CLIP:extended_look_10196", None, "curious"),
        ("His name is Tomás, Tommy for short, and his mom is Lucia.", "OFFICIAL:vi_Lucia_Caminos_10", "LUCIA", None),
        ("Lucia didn't tell Jason she was pregnant.", "CLIP:extended_look_10132", None, "serious"),
        ("Then she got locked up.", "CLIP:trailer_1_00065", None, None),
        ("While she's inside, her aunt Lorena raises Tommy.", "FACT", "AUNT LORENA|RAISES TOMMY", None),
        ("Jason finds out about Tommy while Lucia is in prison.", "CLIP:trailer_1_00084", None, None),
        ("And he's thrilled.", "OFFICIAL:vi_Jason_Duval_02", None, "warm"),
        ("Before she gets out, he buys a gold chain with Tomás's name on it.", "FACT", "A GOLD CHAIN|ENGRAVED: TOMAS",
         None),
        ("Later, Lucia can send her aunt five thousand dollars for him.", "OFFICIAL:vi_Lucia_Caminos_09", None, None),
        ("A few days later, Lorena sends Lucia photos of Tommy.", "CLIP:extended_look_09026", None, None),   # dry render: _08 showed only a backpack
        ("Send money twice, and the bank gets suspicious.", "FACT", "THE BANK|GETS SUSPICIOUS", None),
        ("So her aunt covers it with a story about winning the lottery.", "CLIP:extended_look_07899", None, "amused"),
        ("Would Jason make a good dad? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_13", None, None),
    ],
    facts=[
        {"claim": "PowerPyx (Tomás page): Jason Duval is the father; 'Lucia had his baby boy \"Tommy\" (Tomás) without "
                  "telling him she got pregnant from him'; 'Lorena Caminos (she takes care of Lucia's baby while Lucia is in "
                  "prison)'.",
         "sources": [PP_TOMAS], "main": True},
        {"claim": "TechWiser (20 Nov 2026): 'Tomás is the son of Lucia Caminos and Jason Duval'; during her time inside he "
                  "lives with Lucia's aunt Lorena; 'Jason didn't even know he had a son until Lucia was in prison'; Jason "
                  "is thrilled and 'even buys a custom gold chain engraved with Tomás's name before Lucia is released'.",
         "sources": [TW_TOMAS], "main": True},
        {"claim": "PowerPyx (Lorena page): 'Lorena is Lucia's aunt'; in Chapter 3 Lucia can send her $5,000 twice through "
                  "BuckMe; after the second, Lorena tells Lucia to stop because the bank has grown suspicious, and covers "
                  "the transfers with a made-up story about winning the lottery.",
         "sources": [PP_LORENA], "main": True},
    ],
    description="Jason and Lucia have a son in GTA 6: Tomás, Tommy for short. Lucia never told Jason; her aunt Lorena "
                "raises him while Lucia is in prison.\nSources: PowerPyx, TechWiser.",
    hashtags=["#GTA6", "#JasonDuval", "#LuciaCaminos"],
)

BEEBOM_KORDELL = "https://beebom.com/gta-6-kordell-grant-michael-jai-white/"
GG_KORDELL = "https://games.gg/grand-theft-auto-vi/guides/who-does-michael-jai-white-play-in-grand-theft-auto-6/"
S["gta6-kordell-tyson"] = dict(
    # R11 real person (famous name) behind a story character. No picture of Kordell exists in our footage, so his
    # facts go on FACT cards and the rest shows Raul, the prison, Lucia in a gym and Jason + Lucia. The ending
    # (what happens to Kordell) is left out: no spoilers.
    title="The Actor Who Played Mike TYSON Is in GTA 6",
    thumb_text="TYSON ACTOR",
    hook_card="THE TYSON ACTOR",
    cover_lines=["MIKE TYSON'S ACTOR", "IS JASON AND LUCIA'S", "NEXT TARGET"],
    cover_frame={"shot": "extended_look_10387", "f": 0.5, "x": 0.5},   # Lucia bench pressing, face up (faces list)
    headline="Mike Tyson's actor is in GTA 6",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason and Lucia's next job in GTA 6: rob a real movie tough guy.", "CLIP:extended_look_10132", None,
         "curious"),   # dry render: 03021 opened on a dark alley
        ("He's Kordell Grant, played by Michael Jai White.", "FACT", "MICHAEL JAI WHITE|PLAYS KORDELL GRANT", None),
        ("Yes, the actor who played Mike Tyson in the movie Tyson.", "FACT", "HE PLAYED|MIKE TYSON", "excited"),
        ("He was also Spawn, and Gambol in The Dark Knight.", "FACT", "SPAWN|THE DARK KNIGHT", None),
        ("In the game, Raul the bank robber sees Kordell as a rival.", "OFFICIAL:vi_Raul_Bautista_01", "RAUL", None),
        ("They once worked together, until Kordell left Raul behind on a heist.", "OFFICIAL:vi_Raul_Bautista_03", None,
         "serious"),
        ("Raul got arrested.", "CLIP:trailer_2_00498", None, None),
        ("Now Raul has a plan to rob Kordell's gang, and he brings in Jason and Lucia.", "OFFICIAL:vi_Jason_and_Lucia_07", None,
         None),
        ("His base is a gym. The mission where you meet him? Heavy Lifting.", "CLIP:extended_look_10387",
         None, "amused"),
        ("Would you rob the man who played Mike Tyson? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_03", None, None),
    ],
    facts=[
        {"claim": "VGC full cast list: 'Kordell Grant — Michael Jai White'.", "sources": [VGC_CAST], "main": True},
        {"claim": "Beebom (30 Nov 2026): 'Kordell Grant is a bodybuilder and leader of a heist crew in GTA 6'; he once "
                  "worked with Raul but abandoned him during a heist, which led to Raul's arrest; 'Raul considers Grant "
                  "one of his competitors and sets up a plan to steal from him with Jason and Lucia'; Michael Jai White "
                  "played Mike Tyson in Tyson.",
         "sources": [BEEBOM_KORDELL], "main": True},
        {"claim": "Games.gg (2 Dec 2026): Kordell's base is Ajax's Gym in Washington Beach; you meet him in the Chapter 4 "
                  "mission Heavy Lifting; Michael Jai White's roles include Mike Tyson in Tyson, Al Simmons in Spawn and "
                  "Gambol in The Dark Knight.",
         "sources": [GG_KORDELL], "main": True},
    ],
    description="Kordell Grant, the bodybuilder crew boss Jason and Lucia go after in GTA 6, is played by Michael Jai "
                "White: Mike Tyson in Tyson, Spawn, Gambol in The Dark Knight.\nSources: VGC, Beebom, Games.gg.",
    hashtags=["#GTA6", "#MichaelJaiWhite", "#GTAVI"],
)

VGC_RADIO = ("https://www.videogameschronicle.com/guide/gta-6-radio-djs-and-podcast-hosts-every-famous-voice-on-gta-6s-"
             "radio/")
BRO_CAMEOS = "https://brobible.com/culture/article/grand-theft-auto-6-celebrity-cameos-voice-roles/"
S["gta6-radio-stars"] = dict(
    # R11 famous names. Every line is about what plays in Jason and Lucia's car, so every picture is them in a car;
    # the names go on FACT cards (3).
    title="Jeremy Irons, the Voice of SCAR, Is a GTA 6 DJ",
    thumb_text="SCAR IS A DJ",
    hook_card="SCAR IS YOUR DJ",
    cover_lines=["SCAR FROM LION KING", "IS A RADIO DJ", "SO IS KEITH RICHARDS"],
    cover_frame={"image": "img8", "zone": "lower"},   # Lucia close-up in the car, neon (dry render: the driving frame put her face behind the logo)
    headline="Famous voices on Jason's car radio",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Scar from The Lion King is a radio DJ in Jason and Lucia's car in GTA 6.",
         "CLIP:extended_look_07899", None, "curious"),
        ("Jeremy Irons, the voice of Scar, hosts Kaleidoscope FM as DJ Dicky.", "FACT", "JEREMY IRONS|KALEIDOSCOPE FM",
         None),
        ("It plays international music and covers of pop songs.", "OFFICIAL:vi_Jason_and_Lucia_06", None, None),
        ("Switch to the blues station, and the DJ is Keith Richards of the Rolling Stones.", "FACT",
         "KEITH RICHARDS|BLUES RADIO", "excited"),
        ("He shares it with blues legend Buddy Guy, two guitar greats on one station.", "OFFICIAL:vi_Jason_Duval_19", None, None),
        ("The eighties station? Weird Al Yankovic.", "FACT", "WEIRD AL|VICE CITY FM", "amused"),
        ("He hosts it with Brigitte Nielsen, and he wrote some of the ads too.", "OFFICIAL:vi_Lucia_Caminos_07", None,
         None),
        ("Bad Bunny hosts the Latin station, Cocoteo FM.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("And Jason Sudeikis, Ted Lasso himself, plays a talk radio host.", "OFFICIAL:vi_Jason_Duval_02", None, None),
        ("Which station is on in your car? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_03", None, None),
    ],
    facts=[
        {"claim": "VGC (21 Nov 2026): Jeremy Irons hosts Kaleidoscope FM (DJ Dicky; 'International music and covers of pop "
                  "songs'); Keith Richards (DJ Keith) and Buddy Guy (DJ Buddy) host Gloriana Blues Radio; 'Weird Al' "
                  "Yankovic (DJ Al) and Brigitte Nielsen (Madame Brigitte) host Vice City FM ('80s'); Jason Sudeikis "
                  "plays Richard Bastion on WKTT Talk Radio; Bad Bunny hosts Cocoteo FM (El Martillo, 'Modern Latin').",
         "sources": [VGC_RADIO], "main": True},
        {"claim": "BroBible (23 Nov 2026): Jeremy Irons 'plays DJ Dicky, host of Kaleidoscope FM'; Keith Richards 'hosts "
                  "Gloriana Blues Radio as DJ Keith'; Weird Al 'plays DJ Al on Vice City FM' with Brigitte Nielsen and "
                  "contributes writing, original music and ads; Jason Sudeikis 'voices Richard Bastion'. Jeremy Irons "
                  "voiced Scar in The Lion King (1994); Jason Sudeikis plays Ted Lasso; Keith Richards is the Rolling "
                  "Stones' guitarist.",
         "sources": [BRO_CAMEOS], "main": True},
    ],
    description="GTA 6's radio DJs include Jeremy Irons (the voice of Scar), Keith Richards and Buddy Guy, Weird Al "
                "Yankovic with Brigitte Nielsen, Bad Bunny, and Jason Sudeikis.\nSources: VGC, BroBible.",
    hashtags=["#GTA6", "#GTAVI", "#GTA6Radio"],
)

KGP = "https://www.youtube.com/watch?v=KGPht-3mp9Y"
S["gta6-jason-gator"] = dict(
    # G1 single moment (F74): ~25 s, the game's own words are the payoff. The corner message is cropped out of 9:16,
    # so it is a FACT card with the game's exact words (F73).
    title="Jason Walked Right Up to an ALLIGATOR in GTA 6 💀",
    thumb_text="GATOR",
    hook_card="JASON VS THE GATOR",
    cover_lines=["AN ALLIGATOR", "GRABBED JASON", "THE GAME JUDGED HIM"],
    cover_frame={"shot": "free_KGPht-3mp9Y_r0300_00450", "f": 0.2, "x": 0.55},   # Jason and the alligator side by side (lunge frame blurred; shore frame hid the gator)
    headline="Jason vs the alligator",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("An alligator grabbed Jason in GTA 6.", "CLIP:free_KGPht-3mp9Y_r0300_00230", None, "excited"),
        ("He was walking down to the water,", "CLIP:free_KGPht-3mp9Y_r0300_00000", None, None),
        ("and it was lying right there on the sand.", "CLIP:free_KGPht-3mp9Y_r0300_00170", None, None),
        ("He ran for the rocks, screen glowing red.", "CLIP:free_KGPht-3mp9Y_r0300_00290", None, None),
        ("Then Jason turned around with his shotgun.", "CLIP:free_KGPht-3mp9Y_r0300_00450", None, "serious"),   # dry render: 00330 runs into the weapon wheel
        ("And the game judged him: extremely violent behavior will contribute toward a psycho criminal profile.",
         "FACT", "EXTREMELY VIOLENT|BEHAVIOR -> PSYCHO|CRIMINAL PROFILE", "amused"),
        ("Jason just walked off under the bridge.", "CLIP:free_KGPht-3mp9Y_r0300_00760", None, None),
        ("Self-defense, or psycho? Tell me.", "CLIP:free_KGPht-3mp9Y_r0300_00170", None, None),   # dry render: 00580 opens on the clothes menu
    ],
    facts=[
        {"claim": "Gameplay video (Playlon, free to use, " + KGP + "): Jason walks to the shore, an alligator on the sand "
                  "lunges and grabs him (red screen), he runs to the rocks under a bridge, aims his shotgun at it, the "
                  "game shows 'Extremely violent behavior will contribute toward a psycho criminal profile', he stands "
                  "beside the dead alligator and walks away under the bridge.",
         "sources": [KGP], "main": True},
    ],
    description="An alligator grabs Jason on a Leonida beach, and the game has an opinion about what he does next. Real "
                "GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)


# ---- 12 Dec 2026 Shorts (written by the 11 Dec run): G1 stays at 2 a day, single moments with the game's own words
# (F77, F80). P1 kept as a rule (R12). The narrated three: a Lucia mission with famous names (Denzel Curry, Tyreek
# Hill), a relatable players story the footage can show (F80: the 'not leaving the chapter' trend), and Little Sam.
D6K = "https://www.youtube.com/watch?v=D6KjrSVCb-E"
S["gta6-jason-bridge-jump"] = dict(
    # G1 single moment: the game's own words twice (complete, then failed) and its tow advice. The messages sit at
    # the frame edges and are cropped out of 9:16, so they are FACT cards with the exact words (F73).
    title="Jason Jumped a BROKEN Bridge in GTA 6 💀",
    thumb_text="BRIDGE JUMP",
    hook_card="JASON VS THE BRIDGE",
    cover_lines=["JASON JUMPED THE GAP", "THEN IT SAID FAILED", "STRAIGHT INTO THE SEA"],
    cover_frame={"shot": "free_D6KjrSVCb-E_r0212_00110", "f": 0.63, "x": 0.45, "zone": "upper"},   # the truck in the air, big, under the words (dry render: the tipping frame was dark HUD)
    headline="Jason vs the broken bridge",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Jason jumped his truck off a broken bridge in GTA 6.", "CLIP:free_D6KjrSVCb-E_r0212_00070", None, "excited"),
        ("He flew the gap and landed on the next piece.", "CLIP:free_D6KjrSVCb-E_r0212_00135", None, None),
        ("The game said: stunt jump complete.", "FACT", "STUNT JUMP|COMPLETE", None),
        ("Then the front wheels rolled over the edge.", "CLIP:free_D6KjrSVCb-E_r0212_00190", None, "serious"),
        ("Stunt jump failed.", "FACT", "STUNT JUMP|FAILED", "amused"),
        ("The truck went straight into the sea.", "CLIP:free_D6KjrSVCb-E_r0212_00214", None, None),
        ("And the game's advice: head to a nearby mod shop to request a tow.", "FACT",
         "HEAD TO A MOD SHOP|TO REQUEST A TOW", None),
        ("Jason swam out of the sunken truck,", "CLIP:free_D6KjrSVCb-E_r0212_00280", None, None),
        ("and just swam away under the bridge.", "CLIP:free_D6KjrSVCb-E_r0212_00360", None, None),
        ("Complete or failed? You decide. Tell me.", "CLIP:free_D6KjrSVCb-E_r0212_00070", None, None),
    ],
    facts=[
        {"claim": "Gameplay video (Gta6 Origins, free to use, " + D6K + "): Jason's pickup speeds along an old broken "
                  "bridge at sunset and flies off the end, lands on the next broken piece ('Stunt Jump complete'), tips "
                  "over the edge ('Stunt Jump failed'), sinks under the bridge ('Engine damaged'); Jason swims out and the "
                  "game says 'You'll need to head to a nearby mod shop to request a tow.'",
         "sources": [D6K], "main": True},
    ],
    description="Jason jumps his truck across a broken bridge in the Keys. The game says complete. Then it says "
                "failed. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

OD0N = "https://www.youtube.com/watch?v=2od0N-Lh4Yc"
S["gta6-jason-flying-tip"] = dict(
    # G1 single moment with the game's own words as the joke (Kuza's 'Jason Took the Invitation Too Seriously', 4M):
    # the game says flying lower avoids the police; Jason flies into the sea. Tip text sits at the left edge and is
    # cropped out of 9:16, so it is a FACT card (F73). Replaces the hangar-only plane story (no ending; F81).
    title="Jason Took the Game's Flying Tip Too SERIOUSLY in GTA 6 💀",
    thumb_text="FLY LOWER",
    hook_card="FLY LOWER, JASON",
    cover_lines=["THE GAME SAID", "FLY LOWER", "SO JASON DID"],
    cover_frame={"shot": "free_2od0N-Lh4Yc_r0255_00530", "f": 0.1, "x": 0.55, "zone": "upper"},   # the plane nose-diving at the sea, big (dry render: the low-flight frame hid it under the logo)
    headline="Jason's flying lesson",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Jason flew a plane into the sea in GTA 6, and woke up on a bench.", "CLIP:free_2od0N-Lh4Yc_r0255_00610",
         None, "amused"),
        ("It started in an old overgrown hangar.", "CLIP:free_2od0N-Lh4Yc_r0000_00000", None, None),
        ("He took off from a cracked airstrip,", "CLIP:free_2od0N-Lh4Yc_r0000_00150", None, None),
        ("and flew low over the islands.", "CLIP:free_2od0N-Lh4Yc_r0000_00550", None, None),
        ("Then he landed at a real airport.", "CLIP:free_2od0N-Lh4Yc_r0255_00000", None, "curious"),
        ("The police noticed, and the game gave him a tip: flying at a lower altitude can reduce your chance of being spotted by law "
         "enforcement.", "FACT", "FLYING LOWER CAN|REDUCE YOUR CHANCE|OF BEING SPOTTED", None),
        ("So he took off again,", "CLIP:free_2od0N-Lh4Yc_r0255_00300", None, None),
        ("and flew lower. Much lower.", "CLIP:free_2od0N-Lh4Yc_r0255_00380", None, "excited"),
        ("Straight into the sea.", "CLIP:free_2od0N-Lh4Yc_r0255_00530", None, None),
        ("Wasted.", "CLIP:free_2od0N-Lh4Yc_r0255_00560", None, None),
        ("Too low, or not low enough? Tell me.", "CLIP:free_2od0N-Lh4Yc_r0255_00610", None, None),
    ],
    facts=[
        {"claim": "Gameplay video (GTA6SHORTS, free to use, " + OD0N + "): a small red-and-white plane in an old "
                  "overgrown hangar taxis and takes off from a cracked airstrip, flies low over the islands, lands at a "
                  "big airport; wanted stars appear and the game shows 'Flying at a lower altitude can reduce your "
                  "chance of being spotted by law enforcement.'; the plane takes off again, flies low over the sea, "
                  "dives into it ('Wasted'); Jason then sits on a bench outside at night.",
         "sources": [OD0N], "main": True},
    ],
    description="The game told Jason that flying lower keeps the police off him. He listened. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

RT_HEAD = "https://rarethief.com/gta-vi-headliners-walkthrough/"
DROID_HEAD = "https://thedroidguy.com/gta-6-headliners-mission-1294236"
VGC_HEAD = "https://www.videogameschronicle.com/guide/gta-6-headliners-walkthrough-pick-the-best-vip-table-guests/"
HNHH_CURRY = "https://www.hotnewhiphop.com/1017011-denzel-curry-gta-vi-dwnply"
WIKI_CURRY = "https://gta.wiki/w/Denzel_Curry"
SD_CAMEOS = "https://www.sportsdunia.com/gaming/gta-6-celebrity-cameos-list"
S["gta6-lucia-denzel"] = dict(
    # R11 people story with famous names (F77: famous names win). Lucia's takedown of DWNPLY (Denzel Curry) in the
    # Headliners mission; Tyreek Hill's footballer wants new lights. No footage of DWNPLY or Maleek exists, so their
    # names are FACT cards (3); the rest shows Jason and Lucia at clubs and parties. No mission ending spoilers.
    title="Lucia Takes Down a Rapper Played by DENZEL CURRY in GTA 6",
    thumb_text="LUCIA VS DWNPLY",
    hook_card="LUCIA VS A RAPPER",
    cover_lines=["LUCIA VS A RAPPER", "PLAYED BY DENZEL CURRY", "HIS GUN JAMMED"],
    cover_frame={"image": "img2", "zone": "lower"},   # Jason and Lucia in a neon club (dry render: the shop close-up showed a strip-club cap logo, F37)
    headline="Lucia vs Denzel Curry's rapper",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Lucia pulls a rapper off his own stage in GTA 6.", "CLIP:extended_look_10132", None, "curious"),
        ("And he's voiced by Denzel Curry, the real rapper from Miami Gardens. His name: DWNPLY.", "FACT",
         "DENZEL CURRY|PLAYS DWNPLY", None),
        ("It happens in a mission called Headliners, at a club's launch party.", "OFFICIAL:vi_Jason_and_Lucia_14",
         None, None),
        ("Jason works the door and decides who gets the VIP tables.", "OFFICIAL:vi_Jason_and_Lucia_05", None, None),
        ("One booth belongs to a football star, played by NFL star Tyreek Hill.", "FACT",
         "TYREEK HILL|MALEEK RIVERS", "excited"),
        ("Lucia checks on him, and all he wants is different lights.", "OFFICIAL:vi_Lucia_Caminos_06", None,
         "amused"),
        ("Then DWNPLY and an armed crew crash the Real Dimez' show.", "OFFICIAL:vi_Boobie_Ike_02",
         None, "serious"),
        ("Lucia drops under the stage and pulls him down.", "FACT", "LUCIA PULLS HIM|OFF THE STAGE", None),
        ("His crew jumps in, and Jason fights one of them with brass knuckles.", "OFFICIAL:vi_Jason_Duval_10",
         None, None),
        ("Later, DWNPLY bursts into the green room with a gun.", "OFFICIAL:vi_Lucia_Caminos_04", None, None),
        ("It jams. Lucia knocks him out and takes it.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("Or you just wait, and he shoots himself in the foot.", "CLIP:extended_look_03869", None, "amused"),
        ("Knock him out, or let him shoot his own foot? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_14", None, None),
    ],
    facts=[
        {"claim": "VGC (7 Dec 2026): Headliners is the final mission in Dre'Quan's questline, at Club VYB during a launch "
                  "party; Jason and Lucia alternate; the player assigns VIP tables and deals with DWNPLY and his crew. "
                  "VGC cast list: 'DWNPLY: Denzel Curry', 'Maleek Rivers: Tyreek Hill'.",
         "sources": [VGC_HEAD, VGC_CAST], "main": True},
        {"claim": "RareThief (3 Dec 2026): Maleek Rivers is a football player at the fourth VIP booth (Change Lights "
                  "impresses him); DWNPLY takes over the Real Dimez' set at the Jack of Hearts with an armed crew; Jason "
                  "fights a crew member in a lounge with brass knuckles; DWNPLY bursts into the green room with a gun, "
                  "it jams and Lucia knocks him out; the other option is to wait, and he shoots himself in the foot. "
                  "Jason works the door and assigns VIP tables.",
         "sources": [RT_HEAD], "main": True},
        {"claim": "The Droid Guy (updated 2 Dec 2026): Lucia drops to the lower level, moves under DWNPLY on stage and "
                  "pulls him down; Lucia checks on Maleek Rivers and goes along with his request to change the lights; "
                  "in the green room Lucia hits DWNPLY to take his gun and knock him out.",
         "sources": [DROID_HEAD], "main": True},
        {"claim": "Denzel Curry voices DWNPLY, a rapper who is the antagonist toward Real Dimez (HotNewHipHop, 24 Nov "
                  "2026); 'an American rapper from Miami Gardens, Florida' (GTA Wiki). Tyreek Hill plays Maleek Rivers, "
                  "a wide receiver, voice and likeness (Sportsdunia, 26 Nov 2026).",
         "sources": [HNHH_CURRY, WIKI_CURRY, SD_CAMEOS], "main": True},
    ],
    description="In GTA 6's Headliners mission, Lucia takes down DWNPLY, a rival rapper voiced by Denzel Curry, and "
                "NFL star Tyreek Hill's footballer just wants new lights.\nSources: VGC, RareThief, The Droid Guy, "
                "HotNewHipHop, GTA Wiki, Sportsdunia.",
    hashtags=["#GTA6", "#DenzelCurry", "#LuciaCaminos"],
)

EE_CH1 = "https://everythingedinburgh.com/games/news/gta-6-chapter-1-fans-roleplay-slower-pace/"
IBT_CH4 = "https://www.ibtimes.co.uk/gta-6-chapter-4-completion-tracked-profiles-1837114"
CUT_CH3 = "https://cut.pro/en/blog/gta-6-nobody-leaving-chapter-3-trend-2026"
S["gta6-jason-fishing"] = dict(
    # R11 + F80 (11 Dec web): the 'not leaving the chapter' trend, a relatable real-life angle the footage can show
    # (Jason fishing, diving, lifting, basketball). No story spoilers.
    title="Players Keep Jason FISHING Instead of Finishing GTA 6",
    thumb_text="NOT LEAVING",
    hook_card="JASON GONE FISHING",
    cover_lines=["LUCIA LEFT IN PRISON", "FOR EIGHTEEN HOURS", "JASON WAS BUSY"],
    cover_frame={"shot": "free_9FL_IE9FJnM_r0278_00180", "f": 0.06, "x": 0.5, "zone": "lower"},   # Lucia in prison, eyes above the logo (dry render: the trailer frame hid her face)
    headline="Nobody wants to finish GTA 6",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("One player left Lucia in prison for up to eighteen hours in GTA 6, because Jason was busy.",
         "CLIP:free_9FL_IE9FJnM_r0278_00180", None, "curious"),
        ("Busy doing what? A juice bar every morning.", "OFFICIAL:vi_Jason_Duval_02", None, "amused"),
        ("Another player hit forty-one hours without a single heist.", "CLIP:extended_look_10330", None, None),
        ("Others spend whole days fishing,", "OFFICIAL:vi_Jason_Duval_03", None, None),
        ("scuba diving,", "CLIP:free_Ri94O2FlMGw_00337", None, None),
        ("fixing up the house, and working out.", "OFFICIAL:vi_Jason_Duval_15", None, None),
        ("And it shows. Trophy trackers checked over a hundred and seventy thousand players.", "FACT",
         "174,208 PLAYERS|TRACKED", "serious"),
        ("Only about one in ten had finished chapter four.", "FACT", "9 IN 10 HAVEN'T|FINISHED CHAPTER 4", None),
        ("A Forbes writer says random fights and people pull him off the missions for an hour or more.",
         "OFFICIAL:vi_Jason_Duval_14", None, None),
        ("On TikTok it's a whole trend: I'm not leaving chapter three.", "FACT", "I'M NOT LEAVING|CHAPTER 3",
         "excited"),
        ("Lucia's out by now. Probably.", "OFFICIAL:vi_Jason_and_Lucia_01", None, "amused"),
        ("Are you rushing the story, or living in Leonida? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_03", None, None),
    ],
    facts=[
        {"claim": "Everything Edinburgh (25 Nov 2026): Aaron Espionza spent 15 to 18 hours before collecting Lucia from "
                  "prison and visited a juice bar each morning; @CS11__ had 41 hours without doing a heist; fans spend "
                  "Chapter 1 fishing, scuba diving, fixing up their house, working out, playing basketball.",
         "sources": [EE_CH1], "main": True},
        {"claim": "IBTimes UK (7 Dec 2026): on 3 December about 9.6 % of 174,208 tracked profiles (PSNProfiles + "
                  "TrueAchievements) had completed Chapter 4; Forbes contributor Brian Mazique says random encounters, "
                  "fights and NPC interactions pull him away from missions, an hour or 90 minutes at a time. Tracker "
                  "figures, not Rockstar's.",
         "sources": [IBT_CH4], "main": True},
        {"claim": "Cut.pro (10 Dec 2026, citing Polygon): players stay in chapter 3; 'im not leaving chapter 3' has "
                  "become a TikTok trend.",
         "sources": [CUT_CH3], "main": True},
    ],
    description="GTA 6 players are fishing, diving and lifting as Jason instead of finishing the story: trackers say "
                "about 9 in 10 hadn't finished chapter 4 by 3 December.\nSources: Everything Edinburgh, IBTimes UK, "
                "Cut.pro.",
    hashtags=["#GTA6", "#JasonDuval", "#GTAVI"],
)

KOT_SAM = ("https://kotaku.com/rockstar-wouldnt-confirm-or-deny-if-thats-studio-president-sam-houser-in-gta-6-"
           "2000758489")
NBC_SAM = ("https://notebookcheck.net/GTA-6-s-Little-Sam-looks-a-lot-like-Sam-Houser-and-Rockstar-is-enjoying-the-"
           "mystery.1456044.0.html")
S["gta6-little-sam"] = dict(
    # R11-style mystery about a real person: a silent man in a Rockstar shirt, 'Little Sam', in a Jason mission. Fans
    # think he is Sam Houser; Rockstar won't say. Never stated as fact. Quote word for word over places (no faces).
    title="Rockstar Won't Say If SAM HOUSER Is in GTA 6",
    thumb_text="LITTLE SAM",
    hook_card="WHO IS LITTLE SAM",
    cover_lines=["A ROCKSTAR SHIRT", "IN JASON'S MISSION", "IS IT SAM HOUSER"],   # dry render: "old man" over Jason's face read as if Jason were him
    cover_frame={"shot": "extended_look_11609", "f": 0.5, "x": 0.8},
    headline="Who is Little Sam?",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Rockstar's own boss may be hiding in Jason's GTA 6 story.", "CLIP:extended_look_10330", None,
         "curious"),   # dry render: the Fox cutscene showed an unrelated subtitle
        ("A silent old man in a Rockstar shirt. The game calls him Little Sam.", "FACT", "THE GAME CALLS HIM|LITTLE SAM", None),
        ("It's a mission called Boobie Time.", "OFFICIAL:vi_Boobie_Ike_01", "BOOBIE IKE", None),
        ("Jason drives Boobie Ike around Vice City to collect payments.", "OFFICIAL:vi_Jason_Duval_19", None, None),
        ("Little Sam barely says a word.", "CLIP:extended_look_07446", None, None),
        ("Fans think he's Sam Houser, Rockstar's co-founder and president.", "FACT", "SAM HOUSER?|ROCKSTAR CO-FOUNDER",
         "excited"),
        ("So Kotaku asked Rob Nelson, co-head of Rockstar North.", "FACT", "ROB NELSON|ROCKSTAR NORTH", None),
        ("He smirked: that's little Sam; his name is little Sam.", "CLIP:launch_trailer_00026",
         "QUOTE: ROB NELSON", "amused"),
        ("He don't say much.", "CLIP:launch_trailer_00026", None, None),
        ("And in the credits, Little Sam is listed as himself.", "OFFICIAL:vi_Jason_and_Lucia_06", None, "serious"),
        ("The boss in his own game, or just a guy called Sam? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_03", None,
         None),
    ],
    facts=[
        {"claim": "Kotaku (19 Nov 2026): an older man who 'doesn't say anything' appears 'wearing a shirt featuring the "
                  "Rockstar Games logo'; 'All signs pointed to this being Sam Houser'; Rob Nelson: '\"Little Sam?\" "
                  "replied Nelson with a smirk' ... 'That's little Sam; his name is little Sam. He don't say much.' "
                  "Rockstar did not confirm it.",
         "sources": [KOT_SAM], "main": True},
        {"claim": "Notebookcheck (21 Nov 2026): the game labels him 'Little Sam'; he appears in Chapter 3's 'Boobie Time' "
                  "mission, in which Jason Duval drives Boobie Ike around Vice City to collect payments; fans believe he "
                  "is Rockstar co-founder Sam Houser; Rob Nelson is head of development and co-studio head at Rockstar "
                  "North; Rockstar's credits list Little Sam as 'Himself'.",
         "sources": [NBC_SAM], "main": True},
    ],
    description="A silent old man in a Rockstar Games T-shirt turns up in Jason's Boobie Time mission. The game calls "
                "him Little Sam. Fans think he's Sam Houser; Rockstar won't confirm or deny.\nSources: Kotaku, "
                "Notebookcheck.",
    hashtags=["#GTA6", "#SamHouser", "#GTAVI"],
)


# ---- 13 Dec 2026 Shorts (written by the 12 Dec run). The Game Awards (10 Dec): Lucia's actress won Best Performance
# and Jason's actor was never nominated -> two people stories with famous names (R11, F77). G1: part 2 of the bridge
# jump from the same free-to-use video (the footage has two parts). girls-gta: a relatable Lucia story (F78, F80).
VOH_PEREZ = "https://www.voiceoverherald.com/manni-l-perez-wins-best-performance-gta-vi-lucia-real-people-not-just-ai/"
BRO_PEREZ = "https://brobible.com/culture/article/manni-perez-the-game-awards-acceptance-speech-lucia-actress/"
GR_TGA = "https://gamerant.com/gta-6-game-awards-2026-goty-all-wins/"
GG_SNUB = "https://geeksandgamers.com/gta-6-fans-baffled-after-jasons-actor-is-left-out-of-the-game-awards-nominations/"
GGR_ROURKE = "https://www.ggrecon.com/articles/gta-6-jason-actor-dylan-rourke-confirmed/"
BOOM_GIRLS = "https://www.gtaboom.com/a-women-only-gta-subreddit-is-going-viral-thanks-to-gta-6-and-lucia-ddd6"
ALT_GIRLS = ("https://www.altchar.com/game-news/a-women-only-gta-subreddit-is-going-viral-thanks-to-gta-6s-lucia-"
             "aQwHG3E1v9iq")
KOT_GIRLS = "https://kotaku.com/gta-is-for-the-girls-now-and-better-for-it-2001002679"
S["gta6-perez-wins"] = dict(
    # R11 famous name, payoff of the 5 Dec 'vs James Bond' video: she won. Her speech quoted word for word.
    title="GTA 6's Lucia BEAT James Bond at the Game Awards",
    thumb_text="LUCIA WON",
    hook_card="LUCIA'S ACTRESS WON",
    cover_lines=["LUCIA'S ACTRESS", "BEAT JAMES BOND", "THEN SHE WINGED IT"],
    cover_frame={"shot": "trailer_1_00084", "f": 0.6, "x": 0.5},   # Lucia in prison orange, face clear (faces list; not used in 7 days)
    headline="Lucia's actress won",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("The woman who plays Lucia just beat James Bond.", "CLIP:trailer_1_00084", None, "excited"),
        ("Manni L. Perez won Best Performance at The Game Awards.", "FACT", "MANNI L. PEREZ|BEST PERFORMANCE", None),
        ("Up against her: 007 First Light's James Bond and Marvel's Wolverine.", "FACT", "VS JAMES BOND|VS WOLVERINE", None),
        ("It was her first time speaking in public since the game came out.", "OFFICIAL:vi_Lucia_Caminos_10", None,
         "curious"),
        ("Her first words: I had this whole speech planned and everything, but I'm gonna wing it.",
         "CLIP:extended_look_10196", None, None),
        ("Sorry, Rockstar.", "OFFICIAL:vi_Jason_and_Lucia_20", None, "amused"),
        ("She called GTA 6 a testament of what happens when actual artists, real people, real creatives come together.",
         "OFFICIAL:vi_Jason_and_Lucia_01", None, "serious"),
        ("Not just systems, not just AI, but people.", "FACT", "NOT JUST AI|BUT PEOPLE", None),
        ("She said Rockstar's five thousand plus employees worked day in and day out, for eight years.",
         "OFFICIAL:vi_Leonida_Keys_01", "5,000+ PEOPLE, 8 YEARS", None),
        ("So without them, I would not be up here.", "OFFICIAL:vi_Lucia_Caminos_02", None, "warm"),
        ("And GTA 6 took Game of the Year too.", "OFFICIAL:vi_Jason_and_Lucia_13", "GAME OF THE YEAR", "excited"),
        ("Lucia's actress or James Bond: who really deserved it? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_03", None,
         None),
    ],
    facts=[
        {"claim": "Voice Over Herald + BroBible (11 Dec 2026): Manni L. Perez won Best Performance at The Game Awards on "
                  "Thursday 10 December 2026 (Peacock Theater, Los Angeles) for Lucia in GTA VI, beating Angela "
                  "Sant'Albano (Resident Evil Requiem), Liam McIntyre (Marvel's Wolverine), Patrick Gibson (007 First "
                  "Light) and Rahul Kohli (Saros). BroBible: it was her first time speaking in a public forum since the "
                  "game's release. Speech, word for word: 'You know, I had this whole speech planned and everything, "
                  "but, you know, I feel like I'm gonna wing it,' 'Sorry, Rockstar.' 'a testament of what happens when "
                  "actual artists, real people, real creatives come together and collaborate on something.' 'Not just "
                  "systems, not just AI, but people.' 'Rockstar has 5,000-plus employees that I've got to work with' "
                  "'I've seen these people work tirelessly day in and day out to make sure that this game was done. "
                  "Eight years.' 'So without them, I would not be up here,'",
         "sources": [VOH_PEREZ, BRO_PEREZ], "main": True},
        {"claim": "Vice (30 Nov 2026): Patrick Gibson plays James Bond in 007 First Light.",
         "sources": [VICE_MANNI], "main": True},
        {"claim": "Game Rant (10 Dec 2026): GTA 6 won Game of the Year at The Game Awards 2026.",
         "sources": [GR_TGA], "main": True},
    ],
    description="Manni L. Perez, the actress behind Lucia, won Best Performance at The Game Awards 2026, beating 007 "
                "First Light's James Bond (Patrick Gibson), Marvel's Wolverine (Liam McIntyre), Resident Evil Requiem "
                "and Saros. Then she winged her speech: 'Not just systems, not just AI, but people.' GTA 6 also won "
                "Game of the Year.\nSources: Voice Over Herald, BroBible, Game Rant.",
    hashtags=["#GTA6", "#LuciaCaminos", "#TheGameAwards"],
)

S["gta6-girls-gta"] = dict(
    # Relatable Lucia story (F78/F80 pattern): a women-only subreddit grew past 450,000 after launch, mostly Lucia's
    # outfits. Shown with free-to-use Lucia shopping gameplay (Ftug). Nothing sexual.
    title="GTA 6's Lucia Made a Girls-Only Subreddit EXPLODE",
    thumb_text="GIRLS GTA",
    hook_card="LUCIA'S FASHION CLUB",
    cover_lines=["A GIRLS-ONLY GTA CLUB", "450,000 MEMBERS", "THANKS TO LUCIA"],
    cover_frame={"shot": "free_95zY2c2IKxg_03757", "f": 0.15, "x": 0.5},   # Lucia facing the camera in shades, no cap (00951: strip-club logo on the cap)
    headline="Lucia's fashion fans",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("A girls-only GTA subreddit just blew up, and it's mostly Lucia's outfits.", "CLIP:free_95zY2c2IKxg_03757",
         None, "excited"),   # dry render: 00951 showed a strip-club logo on Lucia's cap
        ("It's called r/GirlsGTA. It opened in April 2023 and sat mostly quiet.", "FACT", "R/GIRLSGTA|SINCE APRIL 2023",
         None),
        ("Then GTA 6 came out on November 19, and everything changed.", "OFFICIAL:vi_ULTIMATE_EDITION_01", None, None),
        ("In about three weeks, it passed four hundred and fifty thousand members.", "FACT", "450,000+|MEMBERS",
         "surprised"),
        ("What do they post? Lucia's outfits,", "OFFICIAL:vi_ULTIMATE_EDITION_02", None, "curious"),
        ("makeup looks,", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("and exactly where to buy each piece in the game, down to the sneakers.", "CLIP:free_95zY2c2IKxg_02336",
         None, None),   # dry render: 00576 (cap logo, Lucia out of the crop) and 01041 (shelves only) dropped
        ("Lucia is GTA's first female lead to share top billing.", "OFFICIAL:vi_Lucia_Caminos_09", None, "serious"),
        ("Members say it's a break from how Lucia gets talked about on the bigger GTA subreddits.",
         "OFFICIAL:vi_Lucia_Caminos_03", None, None),
        ("Even Kotaku put it in a headline: GTA is for the girls now.", "FACT", "GTA IS FOR|THE GIRLS NOW", "amused"),
        ("Dress Lucia for style, or dress her for the heist? Pick a side.", "CLIP:extended_look_10132", None, None),
    ],
    facts=[
        {"claim": "GTA BOOM (Ray Ampoloquio, 10 Dec 2026): r/GirlsGTA, a women-only GTA subreddit, opened in April 2023 and "
                  "'sat mostly quiet' until GTA 6 launched on November 19; it has passed 450,000 members, the jump "
                  "'almost entirely over the past three weeks'; it 'has filled up with Lucia Caminos outfits, hairstyles "
                  "and makeup since GTA 6 came out'; members trade outfit combinations and where to buy each piece; "
                  "'Lucia outfits and shopping tips dominate r/GirlsGTA'; Lucia is the game's first female lead to share "
                  "top billing; members describe the subreddit as a break from how Lucia is discussed on the larger "
                  "GTA VI subreddits.",
         "sources": [BOOM_GIRLS], "main": True},
        {"claim": "Altchar (9 Dec 2026): r/GirlsGTA has more than 453,000 members, a women-only GTA subreddit since April "
                  "2023, flooded with Lucia outfit combinations, makeup looks and fashion threads since GTA 6 launched.",
         "sources": [ALT_GIRLS], "main": True},
        {"claim": "Kotaku (Jess Joho, 2 Dec 2026), headline: 'GTA is for the girls now, and better for it'.",
         "sources": [KOT_GIRLS], "main": True},
        {"claim": "Gameplay (Ftug, free to use, " + FT + "): Lucia tries on jackets, a pink knotted t-shirt and sneakers "
                  "in a clothing store.", "sources": [FT], "main": False},
    ],
    description="r/GirlsGTA, a women-only GTA subreddit, sat quiet for years. Since GTA 6 came out it passed 450,000 "
                "members, mostly trading Lucia's outfits, makeup looks and where to buy each piece.\nSources: GTA BOOM, "
                "Altchar, Kotaku.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTAVI"],
)

D6K2 = "https://www.youtube.com/watch?v=D6KjrSVCb-E"
S["gta6-jason-quad"] = dict(
    # G1 part 2 of gta6-jason-bridge-jump (same free-to-use video, later minutes: the broken bridge is in frame at 0 s).
    # The game's own phone call is the joke ('What took you so long, man?'); every line is on screen or shown.
    title="Jason Sank His Truck, Then STOLE a Quad in GTA 6 💀",
    thumb_text="NO TRUCK",
    hook_card="JASON AFTER THE BRIDGE",
    cover_lines=["NO TRUCK, NO SHIRT", "JASON STOLE A QUAD", "THE GUY FELL OFF"],
    cover_frame={"shot": "free_D6KjrSVCb-E_r0318_00120", "f": 0.4, "x": 0.45, "zone": "lower"},   # shirtless Jason running into the sunset, head above the logo (frame checked); 00315/00335/00405 too dark at the cover crop.   # shirtless Jason at the red pickup and trailer, lit (dry renders: the quad frames were too dark, one showed a swear subtitle)
    headline="Jason after the bridge",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Jason just sank his truck. Now he's shirtless, barefoot, and late.", "CLIP:free_D6KjrSVCb-E_r0318_00090",
         None, "amused"),
        ("He swam out right under the broken bridge.", "CLIP:free_D6KjrSVCb-E_r0318_00000", None, None),
        ("Jason: Okay. Guess I'd better call this Joey guy.", "CLIP:free_D6KjrSVCb-E_r0318_00060", None, None),
        ("He calls while running down the road.", "CLIP:free_D6KjrSVCb-E_r0318_00120", None, None),
        ("Hey man, this is Jason. A friend of Cal's.", "CLIP:free_D6KjrSVCb-E_r0318_00165", None, None),
        ("Joey: With the Ganado? Jason: Uhh, yeah.", "CLIP:free_D6KjrSVCb-E_r0318_00205", None, "amused"),
        ("What took you so long, man? You gonna bring her in?", "CLIP:free_D6KjrSVCb-E_r0318_00255", None, None),
        ("Jason: Yeah. It's time.", "CLIP:free_D6KjrSVCb-E_r0318_00315", None, "serious"),
        ("Then he jumps on a stranger's quad bike. Oh, it's like that?", "CLIP:free_D6KjrSVCb-E_r0318_00335", None,
         "excited"),
        ("The guy runs after him and grabs on.", "CLIP:free_D6KjrSVCb-E_r0318_00365", None, None),
        ("Jason: Thanks. See ya. And the guy hits the road.", "CLIP:free_D6KjrSVCb-E_r0318_00405", None, "amused"),
        ("Smooth getaway, or total disaster? Tell me.", "CLIP:free_D6KjrSVCb-E_r0318_00440", None, None),
    ],
    facts=[
        {"claim": "Gameplay video (Gta6 Origins, free to use, " + D6K2 + "), from 5:18: shirtless Jason in red shorts "
                  "wades out of the water beside the broken bridge (in frame), subtitle 'Okay. Guess I'd better call this "
                  "Joey guy...'; he runs down the road calling Joey: 'Hey, man, this is Jason. A friend of Cal's. Uh, you "
                  "texted me.' 'Yeah. Jason. With the Ganado?' 'Uhh, yeah...' 'What took you so long, man?' 'You gonna "
                  "bring her in?' 'Yeah. It's time.'; he jumps on a quad bike on a trailer by two men ('Ohh shit, it's "
                  "like that?'), one man runs after him and grabs on, then falls onto the road as Jason rides off "
                  "('Thanks. See ya.'). Earlier in the same video (3:32) his pickup sank off the broken bridge.",
         "sources": [D6K2], "main": True},
    ],
    description="Part 2 of the broken-bridge jump. Jason swims out, shirtless and barefoot, calls Joey about the "
                "Ganado... and takes a stranger's quad bike. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

S["gta6-jason-snub"] = dict(
    # R11 real person behind Jason: Dylan Rourke was left out of Best Performance while Lucia's actress won. Fans'
    # explanations are attributed (Reddit via Geeks + Gamers); Rockstar's own words on Jason from jason-quiet (F80).
    title="GTA 6's Jason Actor Was LEFT OUT at the Game Awards",
    thumb_text="JASON LEFT OUT",
    hook_card="JASON GOT NOTHING",
    cover_lines=["LUCIA GOT NOMINATED", "JASON GOT NOTHING", "FANS ARE BAFFLED"],
    cover_frame={"shot": "launch_trailer_00119", "f": 0.5, "x": 0.67},   # Jason on the phone at the marina (faces list)
    headline="Jason's actor got left out",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Lucia's actress won Best Performance. Jason's actor wasn't even nominated.", "CLIP:launch_trailer_00119",
         None, "curious"),
        ("Jason is played by Dylan Rourke.", "OFFICIAL:vi_Jason_Duval_01", "DYLAN ROURKE", None),
        ("He confirmed it on launch day, in a joint Instagram post with Lucia's actress, Manni Perez.",
         "OFFICIAL:vi_Jason_and_Lucia_09", None, None),
        ("They signed off: see y'all in Leonida.", "OFFICIAL:vi_ULTIMATE_EDITION_02", None, "warm"),
        ("But when the nominees came out, Lucia's actress was on the Best Performance list. Jason's actor wasn't.",
         "OFFICIAL:vi_Lucia_Caminos_02", None, None),
        ("Fans were baffled. The whole game is sold as a story about the two of them.", "OFFICIAL:vi_Jason_and_Lucia_13",
         None, "surprised"),
        ("And there's no rule against two actors from one game being nominated.", "FACT", "NO RULE AGAINST|TWO FROM ONE GAME",
         None),
        ("So why? One Reddit user said Jason's voice lacks diction.", "FACT", "'LACKS DICTION'|A REDDIT USER", "amused"),
        ("Another said the flat delivery is on purpose: a man of few words.", "OFFICIAL:vi_Jason_Duval_02", None,
         None),   # dry render: trailer_2_00976 showed only hands at this point
        ("And Rockstar did build Jason on Steve McQueen, famous for saying things with his presence alone.",
         "OFFICIAL:vi_Jason_Duval_09", None, "serious"),
        ("Then on December 10, Lucia's actress won.", "OFFICIAL:vi_Lucia_Caminos_06", "BEST PERFORMANCE", None),
        ("Robbed, or is Jason meant to be quiet? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_06", None, None),
    ],
    facts=[
        {"claim": "Geeks + Gamers (Nov 2026): Jason's actor was not nominated for Best Performance at The Game Awards while "
                  "Lucia's actor, Manni L. Perez, was; many fans expected both co-leads because the game is sold as a "
                  "love story between the two; 'there is no rule against two actors from the same game being nominated' "
                  "(citing IGN); one Reddit user said Jason's voice 'lacks diction'; another suggested the bland delivery "
                  "is intentional, reflecting a man of few words.",
         "sources": [GG_SNUB], "main": True},
        {"claim": "GGRecon (20 Nov 2026): Dylan Rourke confirmed he plays Jason on 19 Nov 2026 (launch day) in a joint "
                  "Instagram post with Manni L. Perez, signed off 'See y'all in Leonida'.",
         "sources": [GGR_ROURKE], "main": True},
        {"claim": "GamesRadar (21 Nov 2026): Rockstar's Rupert Humphries said Steve McQueen in The Getaway 'was famous for "
                  "pulling lines out of scripts and saying things with his presence alone' and the team wanted Jason to "
                  "have some of that.",
         "sources": [GR_JASON_QUIET], "main": True},
        {"claim": "BroBible (11 Dec 2026): Manni L. Perez won Best Performance at The Game Awards on Thursday 10 December "
                  "2026; the nominees were Perez, Angela Sant'Albano, Liam McIntyre, Patrick Gibson and Rahul Kohli.",
         "sources": [BRO_PEREZ], "main": True},
    ],
    description="Lucia's actress Manni L. Perez won Best Performance at The Game Awards 2026. Jason's actor, Dylan "
                "Rourke, was never nominated, and fans were baffled. Was he robbed, or is quiet Jason the point?\n"
                "Sources: Geeks + Gamers, GGRecon, GamesRadar, BroBible.",
    hashtags=["#GTA6", "#JasonDuval", "#TheGameAwards"],
)


TMZ_TRAVIS = "https://www.tmz.com/2026/12/09/travis-scott-and-manni-l-perez-shoot-music-video/"
BEE_TRAVIS = "https://beebom.com/travis-scott-gta-6-song-music-video-rumor/"
PSLS_TRAVIS = "https://www.playstationlifestyle.net/2026/12/10/gta-6-lucia-new-partner-in-crime"
S["gta6-lucia-travis"] = dict(
    # R11 famous name tied to Lucia (13 Dec web): Lucia's actress reportedly filming a Travis Scott music video for his
    # song on GTA 6's album. Reported, not confirmed: said so on screen. The song's title has a swear: never said.
    title="GTA 6's Lucia Was Spotted Filming With TRAVIS SCOTT",
    thumb_text="LUCIA + TRAVIS",
    hook_card="LUCIA X TRAVIS SCOTT",
    cover_lines=["LUCIA'S ACTRESS", "FILMING WITH TRAVIS", "FOR HIS GTA 6 SONG"],
    cover_frame={"shot": "trailer_1_00625", "f": 0.5, "x": 0.44},   # Lucia, red bandana, cash in a car (faces list; not a cover in 7+ days)
    headline="Lucia's actress + Travis Scott",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Lucia's actress was just spotted filming with Travis Scott.", "CLIP:extended_look_10196", None, "excited"),
        ("Manni L. Perez was seen with his crew in Miami's Little Haiti on December 9.", "FACT",
         "MANNI L. PEREZ|+ TRAVIS SCOTT", None),
        ("TMZ says they were shooting a music video, and she was picked to be in it.", "OFFICIAL:vi_Lucia_Caminos_09",
         None, "curious"),
        ("And the song isn't random.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("It's Travis Scott's track from GTA 6's own album.", "FACT", "TRAVIS SCOTT|ON GTA 6'S ALBUM", "surprised"),
        ("In the game, it plays near the end of chapter one, while Lucia gets away from the police.",
         "OFFICIAL:vi_Lucia_Caminos_07", None, "serious"),
        ("It's not clear yet if she plays Lucia in the video, or just herself.", "OFFICIAL:vi_Lucia_Caminos_02", None, None),
        ("There's no release date, and no sign Rockstar is involved.", "FACT", "NO RELEASE DATE|NOT CONFIRMED", None),
        ("The very next day, she won Best Performance at The Game Awards.", "OFFICIAL:vi_Lucia_Caminos_06",
         "BEST PERFORMANCE", "excited"),
        ("A Travis Scott video starring Lucia's actress: yes or no? Tell me.", "OFFICIAL:vi_Lucia_Caminos_03", None,
         None),
    ],
    facts=[
        {"claim": "TMZ (9 Dec 2026): sources say Travis Scott's crew is shooting a music video for his song 'Burn This "
                  "S*** Down' in Miami's Little Haiti; Manni L. Perez, who voices Lucia Caminos in GTA VI, was "
                  "photographed with the crew and sources say she was picked to appear in the video; the song is "
                  "featured in GTA VI.",
         "sources": [TMZ_TRAVIS], "main": True},
        {"claim": "Beebom (10 Dec 2026): the Travis Scott track is on Grand Theft Auto VI: The Album (Deluxe Edition); in "
                  "the game it plays near the end of Chapter 1 as Lucia escapes the police while Jason Duval's house "
                  "burns down; behind-the-scenes photos surfaced on 9 Dec (cameras, equipment, a monitor); unclear "
                  "whether Perez reprises Lucia; no release date announced; no indication Rockstar is directly involved.",
         "sources": [BEE_TRAVIS], "main": True},
        {"claim": "PlayStation LifeStyle (10 Dec 2026): neither Scott nor Perez has commented; nothing official.",
         "sources": [PSLS_TRAVIS], "main": True},
        {"claim": "BroBible (11 Dec 2026): Manni L. Perez won Best Performance at The Game Awards on Thursday 10 December "
                  "2026.", "sources": [BRO_PEREZ], "main": True},
    ],
    description="Manni L. Perez, the actress behind GTA 6's Lucia, was reportedly spotted filming a Travis Scott music "
                "video in Miami's Little Haiti, for his song from GTA 6's own album. Not confirmed yet: no release date, "
                "and no sign Rockstar is involved. A day later she won Best Performance at The Game Awards.\n"
                "Sources: TMZ, Beebom, PlayStation LifeStyle, BroBible.",
    hashtags=["#GTA6", "#LuciaCaminos", "#TravisScott"],
)

BRK = "https://www.youtube.com/watch?v=BrUkfMb7pj4"
S["gta6-jason-cop-call"] = dict(
    # G1 single moment (13 Dec): the call's last words ('We gettin' to the riches, Jay') against what Jason does next.
    # Every line is a subtitle on screen or what the clip shows. Free-to-use gameplay (GTA 6 No Copyright Gameplay).
    title="Jason Took a Cop's Car MID-CALL in GTA 6 💀",
    thumb_text="RICHES, JAY",
    hook_card="JASON MEETS A COP",
    cover_lines=["JASON MET A COP", "SHE LOST HER CAR", "MID PHONE CALL"],
    cover_frame={"shot": "free_BrUkfMb7pj4_r0055_00255", "f": 0.125, "x": 0.42},   # Jason and the officer grappling, heads above the logo (dry render: the 00180 frame put Jason's face under the logo)
    headline="Jason meets a cop",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Kenton promised Jason riches. Seconds later, Jason was fighting a cop.",
         "CLIP:free_BrUkfMb7pj4_r0055_00215", None, "excited"),
        ("It started as a normal call. Kenton knows a couple more wrecks to check out.",
         "CLIP:free_BrUkfMb7pj4_r0055_00005", None, None),
        ("Somewhere nearby, a voice says: I'm gonna have to write you a ticket today.", "CLIP:free_BrUkfMb7pj4_r0055_00045",
         None, None),
        ("Jason, to Kenton: Yeah, sure. Sounds good.", "CLIP:free_BrUkfMb7pj4_r0055_00095", None, "amused"),
        ("Kenton: We gettin' to the riches, Jay.", "CLIP:free_BrUkfMb7pj4_r0055_00140", None, None),
        ("Then the cop turns to Jason: Is there a problem here?", "CLIP:free_BrUkfMb7pj4_r0055_00180", None, "serious"),
        ("Apparently, yes. Get on the ground! Just... stop!", "CLIP:free_BrUkfMb7pj4_r0055_00255", None, "excited"),
        ("Seconds later, the officer is down on the road.", "CLIP:free_BrUkfMb7pj4_r0055_00295", None, None),
        ("And Jason gets into her police car,", "CLIP:free_BrUkfMb7pj4_r0055_00340", None, None),
        ("and drives off like nothing happened.", "CLIP:free_BrUkfMb7pj4_r0055_00365", None, "amused"),
        ("Getting to the riches, or getting arrested? Tell me.", "CLIP:free_BrUkfMb7pj4_r0055_00405", None, None),
    ],
    facts=[
        {"claim": "Gameplay video (GTA 6 No Copyright Gameplay, free to use, " + BRK + "), from 0:55: Jason drives his red "
                  "pickup on a call with Kenton ('I know about a couple more wrecks just like that one if you down to "
                  "check 'em out...'); subtitle 'I'm gonna have to write you a ticket today, do you understand?'; Jason: "
                  "'Yeah, sure. Sounds good.'; Kenton: 'Nice, man. You got your own gear?' ... 'We gettin' to the riches, "
                  "Jay.'; Jason walks up to a female police officer by her car: 'Is there a problem here?'; they fight "
                  "('Get on the ground!' 'Just... stop!'); she lies on the road; Jason gets into her police car and "
                  "drives away.",
         "sources": [BRK], "main": True},
    ],
    description="Kenton tells Jason they're getting to the riches. Ten seconds later Jason is fighting a cop, and then "
                "drives off in her police car. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

BUZZ_THEORY = "https://www.buzzfeed.com/mariamsharia/grand-theft-auto-players-have-come-up-with-the-lucia-theory"
S["gta6-lucia-theory"] = dict(
    # Relatable side-taking Lucia story (13 Dec web, BuzzFeed 9 Dec): the 'Lucia theory' TikTok (1.8M views). Both
    # sides given; Rockstar has not confirmed. Claims we have no footage of are FACT cards (at most 3).
    title="Players Say GTA 6 Treats Lucia WORSE Than Jason",
    thumb_text="LUCIA THEORY",
    hook_card="THE LUCIA THEORY",
    cover_lines=["PLAY AS LUCIA", "STRANGERS GO AFTER HER", "JASON GETS TRASH TALK"],
    cover_frame={"image": "img4", "zone": "lower"},   # vi_Lucia_Caminos_09: Lucia on a staircase, face high above the logo (dry render: 09026 put her dark face under the logo)
    headline="The Lucia theory",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Players say the strangers in GTA 6 treat Lucia worse than Jason.", "CLIP:free_95zY2c2IKxg_03757", None,
         "curious"),
        ("They call it the Lucia theory.", "OFFICIAL:vi_Lucia_Caminos_03", None, None),
        ("One TikTok, captioned Lucia theory is real, passed one point eight million views.", "FACT",
         "LUCIA THEORY IS REAL|1.8M VIEWS", "surprised"),
        ("Players say people on the street follow her, harass her, or attack her for no reason.", "FACT",
         "FOLLOWED, HARASSED|ATTACKED", None),
        ("Jason, they say, mostly just gets trash talk.", "OFFICIAL:vi_Jason_Duval_04", None, "amused"),
        ("The top comment, with over eight thousand likes: Just so you remember, she's a woman.", "FACT",
         "JUST SO YOU REMEMBER|SHE'S A WOMAN", "serious"),
        ("Many women replied that this is exactly what real life feels like.", "OFFICIAL:vi_Lucia_Caminos_09", None,
         None),
        ("But other players say the same things happen to Jason, and have since GTA 4.", "OFFICIAL:vi_Jason_Duval_02",
         None, None),
        ("Rockstar hasn't confirmed any of it.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("But its design director, Dan Van Zant, did say this:", "OFFICIAL:vi_Lucia_Caminos_08", None, None),
        ("NPC interactions have had a lot of focus for GTA 6.", "CLIP:free_95zY2c2IKxg_00392",
         None, "serious"),
        ("Built on purpose, or just GTA being GTA? Pick a side.", "OFFICIAL:vi_Lucia_Caminos_05", None, None),
    ],
    facts=[
        {"claim": "BuzzFeed (Mariam Sharia, 9 Dec 2026): fans say NPCs treat Lucia differently from Jason, following, "
                  "harassing or attacking her more often, while Jason mostly gets trash talk; @swaysimsie's TikTok "
                  "captioned 'Lucia theory is real' has over 1.8 million views; a top comment, 'Just so you remember, "
                  "she's a woman,' has 8,604 likes; many women said it matches real life; other players say the same "
                  "things happen to Jason and aggressive NPCs have been in the series since GTA IV; Rockstar has not "
                  "confirmed it; Dan Van Zant, senior design director of world and population, told Destructoid in "
                  "November 'NPC interactions have had a lot of focus for GTA 6.'",
         "sources": [BUZZ_THEORY], "main": True},
        {"claim": "Gameplay (Ftug, free to use, " + FT + "): Lucia walks into a crowded clothing store.", "sources": [FT],
         "main": False},
    ],
    description="The 'Lucia theory': GTA 6 players say strangers follow, harass and attack Lucia far more than Jason. "
                "A TikTok about it passed 1.8 million views. Others say it happens to Jason too. Rockstar hasn't "
                "confirmed anything. Which side are you on?\nSources: BuzzFeed.",
    hashtags=["#GTA6", "#LuciaCaminos", "#GTAVI"],
)

YUU = "https://www.youtube.com/watch?v=YUUqKqzF1_8"
S["gta6-jason-ev"] = dict(
    # G1 single moment (13 Dec): the game's own options (DEFUSE / PROVOKE, cropped out of 9:16, so a FACT card with the
    # exact words); two fights for a car he then leaves. Only what the clip shows: no reason given for leaving.
    title="Jason Fought for This Car, Then Just LEFT in GTA 6 💀",
    thumb_text="TWO FIGHTS, NO CAR",
    hook_card="JASON WANTS AN EV",
    cover_lines=["TWO FIGHTS, ONE CAR", "THEN JASON LEFT IT", "AT THE CHARGER"],
    cover_frame={"shot": "free_YUUqKqzF1_8_r0120_00045", "f": 0.4, "x": 0.45},   # Jason and the worker by the black car
    headline="Jason wants this car",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Jason fought two workers for this car. Then he just left.",
         "CLIP:free_YUUqKqzF1_8_r0120_00280", None, "excited"),
        ("He walked up to a worker at a charging station,", "CLIP:free_YUUqKqzF1_8_r0120_00010", None, None),
        ("and the game gave him two options: defuse, or provoke.", "FACT", "DEFUSE|PROVOKE", "amused"),
        ("You can guess which one.", "CLIP:free_YUUqKqzF1_8_r0120_00120", None, None),
        ("Worker one, down.", "CLIP:free_YUUqKqzF1_8_r0120_00160", None, None),
        ("Then Jason walked all the way across the lot to find a second worker.", "CLIP:free_YUUqKqzF1_8_r0120_00200",
         None, None),
        ("Worker two, down.", "CLIP:free_YUUqKqzF1_8_r0120_00310", None, "amused"),
        ("He walked back to the car,", "CLIP:free_YUUqKqzF1_8_r0120_00340", None, None),
        ("broke in,", "CLIP:free_YUUqKqzF1_8_r0120_00500", None, None),
        ("and sat inside for about ten seconds.", "CLIP:free_YUUqKqzF1_8_r0120_00570", None, "serious"),
        ("Then he got out and walked away. The car stayed right there.", "CLIP:free_YUUqKqzF1_8_r0120_00680", None,
         "amused"),
        ("Two fights, zero cars. Genius or useless? Tell me.", "CLIP:free_YUUqKqzF1_8_r0120_00720", None, None),
    ],
    facts=[
        {"claim": "Gameplay video (GTA 6 No Copyright Gameplay, free to use, " + YUU + "), from 2:00: Jason walks up to a "
                  "worker in a hi-vis vest at an EV charging station at sunset; the game shows the options 'DEFUSE' and "
                  "'PROVOKE'; Jason fights him and he goes down by a black electric car; Jason walks across the lot to a "
                  "second worker by the substation and fights him to the ground; he walks back, breaks into the black "
                  "car (prompt 'BREAK IN'), sits inside for about ten seconds, gets out and runs off; the car stays at "
                  "the charger.",
         "sources": [YUU], "main": True},
    ],
    description="Jason picks a fight at an EV charging station, then another one, breaks into the car... and walks "
                "away. Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

TAB_DATING = "https://thetab.com/2026/12/11/game-awards-goss-as-people-spot-moment-jason-and-lucias-gta-6-actors-soft-launch-relationship"
DEX_DATING = "https://www.dexerto.com/gta/gta-6-players-convinced-jason-and-lucia-actors-are-dating-in-real-life-3433011/"
S["gta6-actors-dating"] = dict(
    # R11 real people behind Jason and Lucia (13 Dec web): fans' dating theory about the two actors. Told as a theory
    # only; neither actor has confirmed; the denial of the 'kiss' clip is included. Nothing sexual.
    title="Fans Think GTA 6's Jason and Lucia Are DATING for Real",
    thumb_text="DATING FOR REAL",
    hook_card="JASON + LUCIA FOR REAL",
    cover_lines=["FANS THINK JASON", "AND LUCIA ARE DATING", "THE ACTORS, FOR REAL"],
    cover_frame={"shot": "trailer_2_00795", "f": 0.5, "x": 0.31},   # Jason and Lucia with drinks at an outdoor bar (faces list)
    headline="Jason and Lucia's actors",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Fans think Jason and Lucia are dating for real.", "CLIP:extended_look_03869", None, "curious"),   # dry render: 07899 opened dark
        ("Not the characters. The actors.", "OFFICIAL:vi_Jason_and_Lucia_01", None, None),
        ("Dylan Rourke plays Jason.", "OFFICIAL:vi_Jason_Duval_01", "DYLAN ROURKE", None),
        ("Manni L. Perez plays Lucia.", "OFFICIAL:vi_Lucia_Caminos_02", "MANNI L. PEREZ", None),
        ("On Thanksgiving, both posted Instagram stories with the same two dogs.", "FACT", "SAME TWO DOGS|SAME DAY",
         "amused"),
        ("Then came The Game Awards, where they were seen close on the red carpet.", "OFFICIAL:vi_Jason_and_Lucia_09",
         None, None),
        ("When she won Best Performance, Rourke reportedly stood up and led the applause.", "OFFICIAL:vi_Jason_Duval_09", None,
         None),
        ("Fans say she mouthed I love you to him.", "OFFICIAL:vi_Lucia_Caminos_10", None, "warm"),
        ("One fan wrote: they are literally Jason and Lucia IRL.", "OFFICIAL:vi_Jason_and_Lucia_14", None, None),
        ("But neither of them has confirmed anything.", "FACT", "NOT CONFIRMED|BY EITHER ACTOR", "serious"),
        ("And that launch party kiss clip? A Perez fan account says he was just helping her stand up.",
         "OFFICIAL:vi_Jason_and_Lucia_03", None, None),
        ("Real couple, or just great co-stars? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_06", None, None),
    ],
    facts=[
        {"claim": "The Tab (11 Dec 2026): at The Game Awards 2026 Manni Perez (Lucia) and Dylan Rourke (Jason) were seen "
                  "very close on the red carpet; per a tweet from GTA 6 Info Brasil, Rourke stood up and led the "
                  "audience in applause for her Best Performance win; she is said to have mouthed 'I love you' to "
                  "Rourke in the audience; one fan: 'They are literally Jason and Lucia IRL.'; neither actor has "
                  "confirmed or denied the rumours.",
         "sources": [TAB_DATING], "main": True},
        {"claim": "Dexerto (1 Dec 2026): on 26 November (Thanksgiving) both actors posted Instagram Stories featuring the "
                  "same two dogs; some fans say they kissed at the launch party, while a Perez fan account posted on X "
                  "that 'In the full video, Dylan Rourke is simply helping Manni L. Perez stand up'; neither actor has "
                  "confirmed they are dating.",
         "sources": [DEX_DATING], "main": True},
        {"claim": "GGRecon (20 Nov 2026): Dylan Rourke plays Jason and Manni L. Perez plays Lucia.",
         "sources": [GGR_ROURKE], "main": True},
    ],
    description="GTA 6 fans think Dylan Rourke and Manni L. Perez, the actors behind Jason and Lucia, are a couple in "
                "real life: the same dogs on Thanksgiving, The Game Awards moments. Neither has confirmed anything, "
                "and a fan account says the 'kiss' clip was him helping her stand up.\nSources: The Tab, Dexerto, "
                "GGRecon.",
    hashtags=["#GTA6", "#JasonDuval", "#LuciaCaminos"],
)


# ---- 15 Dec 2026 (daily run 14 Dec): Lana Del Rey's husband (R11), Jason's hangar plane (G1, the last fresh cut),
# Jason and Lucia's actors sign with UTA (R11), the Jason and Lucia pigs (R11 + Miami), the Florida Joker (R11) ----
WAFB_LANA = "https://wafb.com/2026/11/24/lana-del-rey-louisiana-alligator-tour-guide-husband-featured-gta-vi"
WIKI_MUDDOG = "https://gta.wiki/w/Mud_Dog_Mike"
S["gta6-lana-husband"] = dict(
    # R11 famous name (14 Dec web): Lana Del Rey hosts Back Country Radio as Delta Dawne; her real husband Jeremy
    # Dufrene, a Louisiana airboat captain and alligator tour guide, plays the station's swamp weatherman Mud Dog Mike,
    # who reports from his airboat in Grassrivers. The airboat/swamp footage shows the words.
    title="Lana Del Rey's REAL Husband Is in GTA 6",
    thumb_text="LANA'S HUSBAND",
    hook_card="LANA DEL REY'S HUSBAND",
    cover_lines=["LANA DEL REY'S", "REAL HUSBAND IS IN IT", "AS A SWAMP WEATHERMAN"],
    cover_frame={"image": "img9", "zone": "lower"},   # vi_Jason_and_Lucia_03: both faces high (dry render: the 10196 frame put her mouth under the logo)
    headline="Lana Del Rey's husband is in GTA 6",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason and Lucia's car radio hides a real celebrity couple.", "CLIP:extended_look_10132", None, "curious"),
        ("First, Lana Del Rey. She plays Delta Dawne, a host on Back Country Radio.", "FACT",
         "DELTA DAWNE|BACK COUNTRY RADIO", None),
        ("But that station also has a swamp weatherman.", "OFFICIAL:vi_Grassrivers_05", None, None),
        ("Mud Dog Mike, who reports live from his airboat in Grassrivers.", "OFFICIAL:vi_Grassrivers_03", None, None),
        ("He's voiced by Jeremy Dufrene. Lana Del Rey's real husband.", "FACT", "JEREMY DUFRENE|LANA'S HUSBAND",
         "surprised"),
        ("And in real life, he's an airboat captain from Louisiana.", "CLIP:extended_look_10298", None, None),
        ("He guides alligator tours.", "CLIP:trailer_1_00183", None, None),
        ("Jason, meanwhile, meets his alligators up close.", "CLIP:free_KGPht-3mp9Y_r0300_00170", None, "amused"),
        ("Too close.", "CLIP:free_KGPht-3mp9Y_r0300_00230", None, None),
        ("And the best part? In the game, Mud Dog Mike and Delta Dawne are a couple.", "OFFICIAL:vi_Grassrivers_04",
         None, None),
        ("So a real couple plays a couple, on the radio in Jason and Lucia's car.", "OFFICIAL:vi_Jason_and_Lucia_03",
         None, "warm"),
        ("Lana even gave GTA 6 one of her unreleased songs, Crazy for You.", "FACT", "CRAZY FOR YOU|UNRELEASED SONG",
         None),
        ("Back Country Radio: keep it on, or switch it off? Tell me.", "CLIP:extended_look_10196", None, None),
    ],
    facts=[
        {"claim": "WAFB (24 Nov 2026): Lana Del Rey plays Delta Dawne, a radio personality who co-hosts Back Country "
                  "Radio (with Morgan Wallen); her husband Jeremy Dufrene, an airboat captain from Des Allemands, "
                  "Louisiana (headline: 'Louisiana alligator tour guide husband'), plays Mud Dog Mike, who reports from "
                  "the swamps as the station's weather reporter; she also gave her previously unreleased song 'Crazy "
                  "for You' to the soundtrack.",
         "sources": [WAFB_LANA], "main": True},
        {"claim": "GTA Wiki, Mud Dog Mike: voiced by Jeremy Dufrene (airboat captain and wildlife tour guide); "
                  "Back Country Radio meteorologist who broadcasts live from his airboat in Grassrivers; the lover "
                  "(partner) of co-host Delta Dawne, voiced by Lana Del Rey, Dufrene's wife.",
         "sources": [WIKI_MUDDOG], "main": True},
        {"claim": "Gameplay (Playlon, free to use): Jason on the shore beside an alligator, which lunges and grabs him.",
         "sources": ["https://www.youtube.com/watch?v=KGPht-3mp9Y"], "main": False},
    ],
    description="Lana Del Rey hosts Back Country Radio in GTA 6 as Delta Dawne, and her real husband, Louisiana "
                "airboat captain Jeremy Dufrene, is the station's swamp weatherman, Mud Dog Mike. In the game they are "
                "a couple too.\nSources: WAFB, GTA Wiki.",
    hashtags=["#GTA6", "#LanaDelRey", "#GTA6Radio"],
)

YQK = "https://www.youtube.com/watch?v=yQkb6x6IavY"
S["gta6-jason-hangar"] = dict(
    # G1 (14 Dec): the last fresh gameplay cut (GameOn Sonu). A bike from a lot, an abandoned airfield, a plane in the
    # hangar, the game's 'standout vehicle' message (corner text, cropped out of 9:16: FACT card with its exact words),
    # then the plane rolls out and down a cracked runway. The cut never shows it take off, so the script never says.
    title="Jason Found a FORGOTTEN Plane in GTA 6 💀",
    thumb_text="A FORGOTTEN PLANE",
    hook_card="JASON FINDS A PLANE",
    cover_lines=["JASON TOOK A BIKE", "FOUND A HIDDEN PLANE", "ON A DEAD AIRFIELD"],
    cover_frame={"shot": "free_yQkb6x6IavY_r0172_00180", "f": 0.25, "x": 0.4},   # Jason under the red plane's wing (dry render: the bike frame hid his face under the logo)
    headline="Jason finds a hidden plane",
    open="motion",
    experiment="G1-gameplay-story",
    beats=[
        ("Jason rode out to a dead airfield, and found this inside.", "CLIP:free_yQkb6x6IavY_r0172_00060", None,
         "curious"),
        ("It started with a row of parked motorbikes.", "CLIP:free_yQkb6x6IavY_r0085_00150", None, None),
        ("He picked one and rode off.", "CLIP:free_yQkb6x6IavY_r0085_00240", None, "amused"),
        ("All the way to an old hangar, overgrown and empty.", "CLIP:free_yQkb6x6IavY_r0172_00000", None, None),
        ("Inside, in the dark: a small red plane.", "CLIP:free_yQkb6x6IavY_r0172_00180", None, "surprised"),
        ("And the game told him: you've found a standout vehicle.", "FACT", "YOU'VE FOUND A|STANDOUT VEHICLE", None),
        ("Some of its parts may be unique, and can't be reapplied if modified.", "CLIP:free_yQkb6x6IavY_r0172_00300",
         None, None),
        ("So Jason rolled it out into the sun.", "CLIP:free_yQkb6x6IavY_r0172_00330", None, None),
        ("Onto a runway full of cracks and weeds.", "CLIP:free_yQkb6x6IavY_r0172_00500", None, "amused"),
        ("He turned it around, lined it up,", "CLIP:free_yQkb6x6IavY_r0172_00640", None, None),
        ("and rolled down the runway, straight at us.", "CLIP:free_yQkb6x6IavY_r0172_00800", None, "excited"),
        ("A random bike for a forgotten plane. Would you fly it? Tell me.", "CLIP:free_yQkb6x6IavY_r0172_00720",
         None, None),
    ],
    facts=[
        {"claim": "Gameplay video (GameOn Sonu, free to use, " + YQK + "), from 1:25: Jason (floral shirt) walks up to "
                  "parked motorbikes in a sandy lot and rides off on one; from 2:52: he rides up to an old overgrown "
                  "hangar on an abandoned airfield, walks in and finds a small red plane (N26614V); the game shows "
                  "'You've found a standout vehicle. Some of its parts may be unique and can't be reapplied if "
                  "modified.'; the plane rolls out of the hangar, taxis along a cracked, overgrown runway, turns, and "
                  "rolls head-on towards the camera. The cut does not show it take off.",
         "sources": [YQK], "main": True},
    ],
    description="Jason takes a bike from a lot, rides to an abandoned airfield and finds a red plane in the hangar. "
                "Real GTA 6 gameplay.",
    hashtags=["#GTA6", "#JasonDuval", "#GTA6Gameplay"],
)

VAR_UTA = "https://variety.com/2026/gaming/news/gta-6-jason-lucia-actors-uta-manni-perez-dylan-rourke-1236967857/"
CS_UTA = "https://www.comingsoon.net/movies/news/2240886-gta-6-jason-lucia-actors-hollywood-career-move-uta"
S["gta6-actors-uta"] = dict(
    # R11 real people behind Jason and Lucia (14 Dec web): both actors signed with UTA (Variety via ComingSoon, 8 Dec).
    title="GTA 6's Jason and Lucia Actors Just Got HOLLYWOOD Agents",
    thumb_text="HOLLYWOOD AGENTS",
    hook_card="JASON + LUCIA GO HOLLYWOOD",
    cover_lines=["JASON AND LUCIA", "SIGNED IN HOLLYWOOD", "THE ACTORS, FOR REAL"],
    cover_frame={"image": "img9", "zone": "lower"},   # vi_Jason_and_Lucia_09: both on the motorbike, faces high (dry render: the kitchen frame put the logo on Lucia's mouth)
    headline="Jason and Lucia's actors",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason and Lucia's actors just signed with a big Hollywood talent agency.", "CLIP:extended_look_10196", None,
         "excited"),
        ("It's called UTA, and it signed both of them.", "FACT", "UTA|SIGNED BOTH", None),
        ("Manni L. Perez plays Lucia.", "OFFICIAL:vi_Lucia_Caminos_02", "MANNI L. PEREZ", None),
        ("Dylan Rourke plays Jason.", "OFFICIAL:vi_Jason_Duval_02", "DYLAN ROURKE", None),
        ("UTA will represent them in film, TV, endorsements and speaking.", "FACT", "FILM + TV|ENDORSEMENTS", None),
        ("Perez studied acting at NYU, and you've seen her in Law and Order and Jessica Jones.",
         "OFFICIAL:vi_Lucia_Caminos_03", None, None),
        ("She even played a clubber in GTA 5.", "OFFICIAL:vi_Lucia_Caminos_10", None, "amused"),
        ("Rourke has been on Grey's Anatomy, Station 19 and Modern Family.", "OFFICIAL:vi_Jason_Duval_06", None, None),   # 15 Dec check: 04 and 09 showed a headless torso in the crop
        ("On stage, he played Happy in Death of a Salesman.", "OFFICIAL:vi_Jason_Duval_10", None, None),
        ("And Perez just won Best Performance at The Game Awards.", "OFFICIAL:vi_Lucia_Caminos_06", "BEST PERFORMANCE",
         "warm"),
        ("So the next time you see Jason and Lucia's faces, it might be on a movie screen.",
         "OFFICIAL:vi_Jason_and_Lucia_09", None, None),
        ("Who do you want to see in a movie first: Jason or Lucia? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_06", None,
         None),
    ],
    facts=[
        {"claim": "ComingSoon.net (8 Dec 2026, citing Variety): Manni L. Perez and Dylan Rourke, who play Lucia Caminos "
                  "and Jason Duval in GTA 6, have both signed with the talent agency UTA, which will represent them "
                  "across film, television, endorsements, speaking engagements and more. Perez studied acting at "
                  "NYU's Tisch School of the Arts; TV: Law & Order: SVU, The Blacklist, Jessica Jones, Chicago P.D.; "
                  "she played Clubber #2 in GTA V. Rourke: Grey's Anatomy, Station 19, Modern Family, 9-1-1: Lone "
                  "Star; on stage Happy Loman in a 70th-anniversary revival of Death of a Salesman.",
         "sources": [CS_UTA, VAR_UTA], "main": True},
        {"claim": "Manni L. Perez won Best Performance at The Game Awards (10 Dec 2026) for Lucia.",
         "sources": [VOH_PEREZ], "main": False},
    ],
    description="Manni L. Perez (Lucia) and Dylan Rourke (Jason) have both signed with Hollywood talent agency UTA, "
                "for film, TV, endorsements and speaking. Her credits: Law & Order: SVU, Jessica Jones, a clubber in "
                "GTA V. His: Grey's Anatomy, Station 19, Modern Family, Death of a Salesman on stage.\nSources: "
                "Variety, ComingSoon.net.",
    hashtags=["#GTA6", "#JasonDuval", "#LuciaCaminos"],
)

WLRN_PIGS = "https://www.wlrn.org/government-politics/2026-12-09/jason-lucia-pigs-pardon-gta-vi-miami"
WUSF_PIGS = "https://www.wusf.org/arts-culture/2026-12-09/jason-and-lucia-pardoned-pigs-named-after-gta-vi-given-clemency-in-miami-dade"
S["gta6-jason-lucia-pigs"] = dict(
    # R11 + real Miami (14 Dec web): Miami-Dade's mayor pardoned two pigs named Jason and Lucia (9 Dec, 9th annual pig
    # pardon; Latin Cafe named them and called it 'Grand Theft Lechon'). Quotes word for word from WUSF/WLRN.
    title="Miami Pardoned Pigs Named After GTA 6's JASON and Lucia",
    thumb_text="PARDONED PIGS",
    hook_card="JASON + LUCIA PARDONED",
    cover_lines=["JASON AND LUCIA", "GOT PARDONED IN MIAMI", "THE PIGS, FOR REAL"],
    cover_frame={"image": "img4", "zone": "lower"},   # vi_Jason_and_Lucia_01: both faces, skyline (dry render: the convertible frame cut both faces at the edges)
    headline="Pigs named Jason and Lucia",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason and Lucia just got pardoned in real-life Miami.", "CLIP:extended_look_10132", None, "excited"),
        ("Well, two pigs named after them.", "FACT", "TWO PIGS NAMED|JASON + LUCIA", "amused"),
        ("On December 9th, Miami-Dade's mayor, Daniella Levine Cava, spared them in a Christmas tradition.",
         "OFFICIAL:vi_Vice_City_15", None, None),
        ("It's the ninth year Miami has pardoned pigs before the holiday feasts.", "OFFICIAL:vi_Vice_City_03", None,
         None),
        ("This year, Latin Cafe named the pair after GTA 6's heroes.", "OFFICIAL:vi_Jason_and_Lucia_01", None, None),
        ("They called it Grand Theft Lechon.", "FACT", "GRAND THEFT|LECHON", "amused"),
        ("And the mayor played along. These pigs are gonna spend their days at the animal sanctuary run by a "
         "firefighter,", "FACT", "ANIMAL SANCTUARY|RUN BY A FIREFIGHTER", None),
        ("and they are gonna live happily with zero wanted stars.", "OFFICIAL:vi_Lucia_Caminos_07", None, "amused"),
        ("Some local leaders fought the county's Vice City deal with Rockstar.",
         "OFFICIAL:vi_Vice_City_01", None, "serious"),
        ("But the mayor said: I think we were able to show that this game actually would highlight us in a good way.",
         "OFFICIAL:vi_Vice_City_08", None, None),
        ("Would you name a pet after Jason or Lucia? Tell me.", "OFFICIAL:vi_Jason_and_Lucia_13", None, None),
    ],
    facts=[
        {"claim": "WUSF / WLRN (9 Dec 2026): at the ninth annual Miami-Dade pig pardoning (Wednesday 9 Dec), Mayor "
                  "Daniella Levine Cava pardoned two pigs; 'Latin Cafe called the event \"Grand Theft Lechón\" and "
                  "named the pigs after the game's main characters' Jason and Lucia; modeled on the turkey pardon, "
                  "since many families eat pork for the winter holidays. Levine Cava: 'These pigs are gonna spend their "
                  "days at the animal sanctuary run by a firefighter,' 'they're gonna soak up the Florida sunshine and "
                  "they are gonna live happily with zero wanted stars'; on the county's Vice City branding deal with "
                  "Rockstar, which some local leaders criticized: 'I think we were able to show that this game actually "
                  "would highlight us in a good way.'",
         "sources": [WUSF_PIGS, WLRN_PIGS], "main": True},
    ],
    description="Miami-Dade's mayor pardoned two pigs named Jason and Lucia at the county's ninth annual pig pardon "
                "('Grand Theft Lechón', Latin Cafe). They'll live at an animal sanctuary 'with zero wanted stars'.\n"
                "Sources: WUSF, WLRN.",
    hashtags=["#GTA6", "#Miami", "#JasonAndLucia"],
)

PCG_JOKER = "https://www.pcgamer.com/games/grand-theft-auto/florida-joker-gets-his-wish-hes-a-special-voice-actor-in-grand-theft-auto-6/"
GR_JOKER = "https://gamesradar.com/infamous-florida-joker-who-believes-gta-6-trailer-parodies-him-now-wants-dollar1-2m-from-rockstar-games"
VGC_JOKER = "https://www.videogameschronicle.com/news/florida-man-claims-joker-like-character-from-gta-6-trailer-is-based-on-his-likeness"
S["gta6-florida-joker"] = dict(
    # R11 real person (14 Dec web): the 'Florida Joker' (Lawrence Sullivan) said the purple-haired, face-tattooed
    # prisoner in trailer 1's news flash (1:05, trailer_1_00645) was him and asked for 'a mill or two' (Dec 2023);
    # GTA 6's credits list a Lawrence Sullivan under 'The Local Population' (PC Gamer, 20 Nov 2026). Rockstar never
    # said the trailer character is him: the script says so.
    title="The Florida Joker Said GTA 6 STOLE His Face. Now He's In It",
    thumb_text="HE'S IN IT NOW",
    hook_card="THE FLORIDA JOKER",
    cover_lines=["HE SAID GTA 6", "STOLE HIS FACE", "NOW HE'S IN THE GAME"],
    cover_frame={"shot": "trailer_1_00645", "f": 0.5, "x": 1.0},   # the purple-haired prisoner's face, top half (dry render: the 00084 frame showed a prison clerk)
    headline="The Florida Joker vs GTA 6",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Lucia wasn't the only prisoner in GTA 6's first trailer.", "CLIP:trailer_1_00084", None, "curious"),
        ("Look at this one.", "CLIP:trailer_1_00645", None, None),
        ("A real Florida man saw it, and said that face was his.", "OFFICIAL:vi_Vice_City_17", None, None),
        ("Lawrence Sullivan, known online as the Florida Joker. Purple hair, face tattoos.", "FACT",
         "THE FLORIDA JOKER|LAWRENCE SULLIVAN", None),
        ("That's me. That's me.", "CLIP:trailer_1_00645", None, "amused"),
        ("Then he told Rockstar:", "OFFICIAL:vi_Vice_City_08", None, None),
        ("You gotta give me like a mill or two.", "FACT", "A MILL OR TWO", "amused"),
        ("Rockstar didn't respond. Three years later, GTA 6 came out.", "OFFICIAL:vi_Vice_City_27", None, None),
        ("And in its credits, under The Local Population, is the name Lawrence Sullivan.", "OFFICIAL:vi_Vice_City_03",
         None, "surprised"),
        ("He posted: Special voice actor for GTA 6. This ain't no gimmick, this ain't no lie!", "FACT",
         "SPECIAL VOICE ACTOR|FOR GTA 6", "excited"),
        ("Is it really him?", "CLIP:trailer_1_00645", None, "serious"),
        ("Rockstar hasn't said. Copied, or did he talk his way in? Pick a side.", "OFFICIAL:vi_Vice_City_17", None,
         None),
    ],
    facts=[
        {"claim": "VGC (10 Dec 2023): trailer 1 has 'a brief flash of a Spanish-language news bulletin' showing 'a "
                  "character in prison clothes, with purple hair, dark tattoos around his eyes and around his mouth'; "
                  "Sullivan: 'Ya'll took my likeness, you took my life.'",
         "sources": [VGC_JOKER], "main": True},
        {"claim": "GamesRadar (9 Dec 2023): 'That's me. That's the person they got the inspiration from. That's me. "
                  "That's me.' / 'GTA, we gotta talk. Or no, you gotta give me like a mill or two.'",
         "sources": [GR_JOKER], "main": True},
        {"claim": "PC Gamer (20 Nov 2026): Lawrence Sullivan, known online as Florida Joker; Rockstar did not respond "
                  "to his calls; Rockstar's full GTA 6 credits list him among 'The Local Population'; in an Instagram "
                  "video he said 'Special voice actor for GTA 6. This ain't no gimmick, this ain't no lie!' and 'For "
                  "the last three years a lot of people were saying I was not going to be in the game.' Rockstar has "
                  "not said the trailer character is based on him.",
         "sources": [PCG_JOKER], "main": True},
    ],
    description="In 2023 the 'Florida Joker', Lawrence Sullivan, said a face-tattooed prisoner in GTA 6's first "
                "trailer was him and asked Rockstar for 'a mill or two'. Now GTA 6's credits list a Lawrence Sullivan "
                "under 'The Local Population'. Rockstar has never said the trailer character is him.\nSources: PC "
                "Gamer, GamesRadar, VGC.",
    hashtags=["#GTA6", "#FloridaJoker", "#GTA6Trailer"],
)


# ---- 16 Dec 2026 (15 Dec run). jason-snub (Jason's actor) got 2,907 YouTube views in its first day, the best first day of
# all GTA Shorts; dylan-bro 3,069 and jason-quiet 2,554 are the same person/pattern -> two Dylan Rourke stories (F85).
NBC_QUIET = "https://www.notebookcheck.net/GTA-6-Jason-is-apparently-a-man-of-few-words-in-real-life-too.1475732.0.html"
ARY_QUIET = "https://arynews.tv/gta-6-actor-dylan-rourke-mirrors-jason-quiet-style-off-screen"
S["gta6-rourke-reply"] = dict(
    title="GTA 6's Jason Actor Congratulated Lucia With NO Words",
    thumb_text="NO WORDS",
    hook_card="JASON SAID NOTHING",
    cover_lines=["LUCIA WON THE AWARD", "JASON SAID NOTHING", "JUST ONE PICTURE"],
    cover_frame={"image": "img5", "zone": "lower"},   # vi_Jason_Duval_06: Jason at the bar, deadpan
    headline="Jason's wordless reply",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason's actor congratulated Lucia's actress without a single word.", "CLIP:extended_look_10330", None,
         "curious"),
        ("On December 10, Manni Perez, who plays Lucia, won Best Performance at The Game Awards.",
         "OFFICIAL:vi_Lucia_Caminos_09", "MANNI L. PEREZ", None),
        ("Dylan Rourke, who plays Jason, wasn't even nominated.", "OFFICIAL:vi_Jason_Duval_11", "DYLAN ROURKE", None),
        ("So the awards show posted about her win on Instagram, and he replied. With one picture.", "FACT",
         "HIS REPLY:|ONE PICTURE", None),
        ("Jason, playing basketball.", "CLIP:extended_look_10330", None, "amused"),
        ("That's it. No text. Fans on Reddit lost it.", "OFFICIAL:vi_Jason_Duval_10", None, "amused"),
        ("One joked he's played Jason so long, he can't congratulate anyone in more than three words.",
         "OFFICIAL:vi_Jason_Duval_06", None, None),
        ("Others answered the way Jason would: Yeah. Ok. Nice, Lu.", "FACT", "YEAH. OK.|NICE LU", "amused"),
        ("Because in the game, Jason barely talks either. And Rockstar did that on purpose.",
         "OFFICIAL:vi_Jason_Duval_02", None, "serious"),
        ("They looked at Steve McQueen, an actor famous for pulling lines out of scripts.",
         "OFFICIAL:vi_Jason_Duval_18", None, None),
        ("So is Rourke still in character, or is he just like that? It's not clear.", "OFFICIAL:vi_Jason_Duval_01", None,
         None),
        ("Cold, or the perfect Jason reply? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_07", None, None),
    ],
    facts=[
        {"claim": "Notebookcheck (12 Dec 2026, citing a Reddit post) and ARY News: Dylan Rourke (Jason), who was not "
                  "nominated, replied to The Game Awards' Instagram post about Manni L. Perez's Best Performance win "
                  "with only an image of Jason playing basketball, no text. u/sleepywalnnut joked he has played Jason "
                  "so long he can no longer congratulate someone in more than three words; fans replied 'Yeah', 'Ok' and "
                  "'Nice Lu'. It is unclear whether he is deliberately staying in character.",
         "sources": [NBC_QUIET, ARY_QUIET], "main": True},
        {"claim": "Rockstar said Jason's few words are intentional, drawing on Steve McQueen in The Getaway, who 'was "
                  "famous for pulling lines out of scripts'.", "sources": [GR_JASON_QUIET, NBC_QUIET], "main": True},
        {"claim": "Manni L. Perez won Best Performance at The Game Awards on 10 December 2026.",
         "sources": [BRO_PEREZ], "main": True},
    ],
    description="Lucia's actress Manni L. Perez won Best Performance. Jason's actor, Dylan Rourke, replied with one "
                "picture of Jason playing basketball and no text, and fans say he's still in character.\nSources: "
                "Notebookcheck (citing Reddit), ARY News, GamesRadar, BroBible.",
    hashtags=["#GTA6", "#JasonDuval", "#DylanRourke"],
)

DEX_BRINK = "https://dexerto.com/gta/rumored-gta-6-actor-denies-claims-hes-playing-jason-3422645"
GR_SONIC = ("https://www.gamesradar.com/games/grand-theft-auto/while-gta-6-fans-try-to-figure-out-whos-voicing-jason-sonic-"
            "the-hedgehog-and-assassins-creed-actor-denies-his-involvement-not-my-voice")
IBT_BAKER = "https://ibtimes.sg/who-jasons-voice-actor-gta-6-dylan-rourke-rumors-troy-baker-denial-what-rockstar-revealed-96395"
S["gta6-wrong-jason"] = dict(
    # Pattern of wrong-actress (Instagram reach 1,806, our best of December) told about Jason's actor.
    title="Fans Named the WRONG Actor as GTA 6's Jason",
    thumb_text="WRONG ACTOR",
    hook_card="NOT YOUR GUY",
    cover_lines=["HE SOUNDED LIKE JASON", "I'M NOT YOUR GUY", "WHO WAS IT THEN"],
    cover_frame={"image": "img3", "zone": "lower"},   # vi_Jason_Duval_11: Jason close-up on the motorbike
    headline="The wrong Jason",
    open="motion",
    experiment="R10-myth-test",
    beats=[
        ("Fans were sure they'd found Jason's real actor. They were wrong.", "CLIP:extended_look_10330", None,
         "curious"),
        ("It was October, weeks before launch, and Rockstar still hadn't named anyone.", "OFFICIAL:vi_Jason_Duval_10",
         None, None),
        ("Then a video of an actor called Rob Brinkmann spread online. Fans said he sounded just like Jason.", "FACT",
         "ROB BRINKMANN|THE SAME VOICE?", "excited"),
        ("So he posted an answer. I'm so sorry, I'm not your guy.", "FACT", "I'M SO SORRY|I'M NOT YOUR GUY", "amused"),
        ("And he wasn't the first one.", "OFFICIAL:vi_Jason_Duval_11", None, None),
        ("Back in 2025, the voice of Sonic the Hedgehog had to write: Nope. Not me.", "FACT",
         "THE VOICE OF SONIC|NOPE. NOT ME.", "amused"),
        ("Troy Baker, from The Last of Us, said it wasn't him either.", "OFFICIAL:vi_Jason_Duval_02", None, None),
        ("He wanted that guy, whoever it is, to get credit for his work.", "OFFICIAL:vi_Jason_Duval_01", None, "warm"),
        ("Then, on launch day, that guy finally posted: Dylan Rourke.", "OFFICIAL:vi_Jason_Duval_06",
         "JASON: DYLAN ROURKE", "surprised"),
        ("And here's the wild part. One YouTuber had named him back in May 2024.", "OFFICIAL:vi_Jason_Duval_18", None,
         "excited"),
        ("Could you keep a secret that big, or would you tell one friend? Be honest.", "OFFICIAL:vi_Jason_and_Lucia_07",
         None, None),
    ],
    facts=[
        {"claim": "Dexerto (29 Oct 2026): after a video of actor Rob Brinkmann spread online, fans said his voice was "
                  "remarkably similar to Jason's; he answered on Instagram 'I'm so sorry, I'm not your guy.' Rockstar "
                  "had not officially named either actor.", "sources": [DEX_BRINK], "main": True},
        {"claim": "GamesRadar: on 7 May 2025 Roger Craig Smith (Sonic the Hedgehog, Ezio) wrote 'Nope. Not me. Just to "
                  "clarify. #GTA6.' Troy Baker (The Last of Us) also denied being Jason.", "sources": [GR_SONIC],
         "main": True},
        {"claim": "IBTimes: Troy Baker denied it in April 2024: 'I want that guy, whoever it is, to get credit for his "
                  "work.'", "sources": [IBT_BAKER], "main": True},
        {"claim": "GGRecon (20 Nov 2026): Dylan Rourke confirmed the role on launch day, 19 Nov 2026, in a joint Instagram "
                  "post; in May 2024 a YouTuber claimed a source had named Rourke as Jason.", "sources": [GGR_ROURKE],
         "main": True},
    ],
    description="Weeks before GTA 6, fans decided Rob Brinkmann was the voice of Jason. 'I'm so sorry, I'm not your guy.' "
                "Sonic's voice actor and Troy Baker had to deny it too. The real one: Dylan Rourke.\nSources: Dexerto, "
                "GamesRadar, IBTimes, GGRecon.",
    hashtags=["#GTA6", "#JasonDuval", "#DylanRourke"],
)

TR_BOGUE = ("https://techradar.com/gaming/gta-5-actor-says-i-mustve-auditioned-for-over-60-characters-for-gta-6-but-rockstar-"
            "ghosted-him-i-feel-like-someone-whos-in-love-with-a-girl-and-then-she-just-dumped-me")
GR_BOGUE = ("https://www.gamesradar.com/games/grand-theft-auto/im-a-little-disappointed-with-rockstar-gta-5-and-red-dead-"
            "redemption-actor-auditioned-for-over-60-roles-in-gta-6-and-never-heard-back/")
S["gta6-haines-ghosted"] = dict(
    # R9 older-GTA link + a real person + a feeling everyone knows (ghosted).
    title="GTA 5's Steve Haines Actor Got GHOSTED by GTA 6",
    thumb_text="GHOSTED",
    hook_card="ROCKSTAR GHOSTED HIM",
    cover_lines=["HE TRIED OVER AND OVER", "ROCKSTAR GHOSTED HIM", "A GTA 5 STAR"],
    cover_frame={"image": "img4", "zone": "lower"},   # vi_Jason_Duval_10: hooded Jason, dark mood
    headline="Ghosted by Rockstar",
    open="motion",
    experiment="R9-older-gta",
    beats=[
        ("Rockstar ghosted one of its own GTA 5 actors.", "CLIP:launch_trailer_00119", None, "curious"),
        ("Robert Bogue. He played Steve Haines, the FIB agent in GTA 5.", "OFFICIAL:v_24ba6644de", None, None),
        ("For GTA 6, he said: I must've auditioned for over 60 characters.", "FACT", "60+ CHARACTERS|ONE ACTOR",
         "surprised"),
        ("Some big, some small. He so badly wanted to work on it.", "OFFICIAL:vi_Vice_City_15", None, None),
        ("And Rockstar's answer? Nothing. He says they never called back.", "OFFICIAL:vi_Jason_Duval_10", None, "serious"),
        ("He said he felt like someone who's in love with a girl, and then she just dumped me.", "FACT",
         "THEN SHE JUST|DUMPED ME", "amused"),
        ("And this is no stranger. He first worked with Rockstar in 2004, on Red Dead Revolver.", "FACT",
         "RED DEAD REVOLVER|2004", None),
        ("Then The Ballad of Gay Tony, Red Dead Redemption, and GTA 5.", "OFFICIAL:v_fdac18d437", None, None),
        ("But he's not bitter. He told GamesRadar rejection is part of the job, and he enjoyed working with them.",
         "OFFICIAL:vi_Jason_Duval_02", None, "warm"),
        ("And he got one thing out of it: he'd read bits of the script before GTA 6 came out.",
         "OFFICIAL:vi_Jason_and_Lucia_05", None, "excited"),
        ("Ghosted 60 times. Would you try again, or walk away? Tell me.", "OFFICIAL:vi_Jason_Duval_14", None, None),
    ],
    facts=[
        {"claim": "TechRadar (6 Aug 2026): Robert Bogue, GTA 5's FIB agent Steve Haines, said 'I must've auditioned for "
                  "over 60 characters. Some were big, some were small.', 'I so badly wanted to work on GTA 6.' and that he "
                  "feels 'like someone who's in love with a girl and then she just dumped me'; Rockstar never called him "
                  "back.", "sources": [TR_BOGUE], "main": True},
        {"claim": "GamesRadar (9 Aug 2026): Bogue worked on Red Dead Revolver (2004), The Ballad of Gay Tony, Red Dead "
                  "Redemption and GTA 5; he knows small details of GTA 6 from script excerpts he read in auditions; he told "
                  "them rejection is part of the job and stressed how much he enjoyed working with Rockstar.",
         "sources": [GR_BOGUE], "main": True},
    ],
    description="Robert Bogue played FIB agent Steve Haines in GTA 5. He says he auditioned for over 60 GTA 6 characters "
                "and never heard back: 'like someone who's in love with a girl and then she just dumped me.'\nSources: "
                "TechRadar, GamesRadar (August 2026).",
    hashtags=["#GTA6", "#GTA5", "#SteveHaines"],
)

CS_MARVEL = "https://www.comingsoon.net/games/news/2244833-gta-6-lucia-actor-hidden-marvel-connection"
TVM_JJ = "https://www.tvmaze.com/recaps/2973/marvels-jessica-jones-aka-three-lives-and-counting-recap"
S["gta6-lucia-marvel"] = dict(
    # R11 famous name (14 Dec web, trending): Lucia's actress in Marvel's Jessica Jones, shoved in a dog kennel.
    title="Jessica Jones LOCKED Up GTA 6's Lucia Years Ago",
    thumb_text="LOCKED UP",
    hook_card="MARVEL LOCKED HER UP",
    cover_lines=["MARVEL LOCKED HER UP", "IN A DOG KENNEL", "NOW SHE'S LUCIA"],
    cover_frame={"shot": "trailer_2_00631", "f": 0.5, "x": 0.43},   # Lucia in the prison yard (faces list)
    headline="Lucia vs Jessica Jones",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Before Lucia went to prison, Marvel locked her actress in a dog kennel.",
         "CLIP:free_9FL_IE9FJnM_r0000_00540", None, "curious"),
        ("That's a real scene, and fans just found it again.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("Manni Perez, who plays Lucia, was in Netflix's Jessica Jones, back in 2018.", "FACT",
         "JESSICA JONES|NETFLIX, 2018", None),
        ("She played Tina, who works at a vet clinic. Jessica wants answers. Tina wants money.", "FACT",
         "SHE PLAYED TINA|AT A VET CLINIC", None),
        ("Bad idea.", "CLIP:free_95zY2c2IKxg_04469", None, "amused"),
        ("Jessica shoves her in a dog kennel until she talks.", "FACT", "IN A DOG KENNEL|UNTIL SHE TALKS",
         "surprised"),
        ("Years later, GTA 6 put the same actress behind bars again.", "CLIP:free_9FL_IE9FJnM_r0278_00180", None,
         "serious"),
        ("This time, in an orange jumpsuit.", "OFFICIAL:vi_Lucia_Caminos_05", None, None),
        ("And last week, she won Best Performance at The Game Awards for it.", "OFFICIAL:vi_Lucia_Caminos_09",
         "MANNI L. PEREZ", "excited"),
        ("From a dog kennel, to one of gaming's biggest stages.", "OFFICIAL:vi_Lucia_Caminos_08", None, "warm"),
        ("So, rematch. Lucia against Jessica Jones. Who wins? Pick a side.", "OFFICIAL:vi_Lucia_Caminos_03", None, None),
    ],
    facts=[
        {"claim": "ComingSoon.net (14 Dec 2026): Manni L. Perez played Tina, an employee at Greenleaf Veterinary, in "
                  "Jessica Jones season 2 episode 11 (Netflix, 8 March 2018); Tina asks for money for information and "
                  "Jessica locks her in a dog cage to get her to cooperate; fans resurfaced it on 13 December 2026.",
         "sources": [CS_MARVEL], "main": True},
        {"claim": "TVmaze recap: 'the attendant Tina demands money for what they know ... Jessica shoves her in a dog "
                  "kennel and demands answers'.", "sources": [TVM_JJ], "main": True},
        {"claim": "Perez won Best Performance at The Game Awards (one of gaming's biggest stages) on 10 December 2026.",
         "sources": [BRO_PEREZ], "main": True},
    ],
    description="In 2018, GTA 6's Lucia actress Manni L. Perez played Tina in Marvel's Jessica Jones, and Jessica shoved "
                "her in a dog kennel until she talked. Now she's Lucia.\nSources: ComingSoon.net, TVmaze, BroBible.",
    hashtags=["#GTA6", "#LuciaCaminos", "#JessicaJones"],
)

TG_FAKE = "https://www.thegamer.com/gta-6-leaked-2022-jason-lucia-character-models/"
BB_FAKE = "https://brobible.com/culture/article/leaked-versions-of-jason-lucia-in-grand-theft-auto-6/"
LI_FAKE = "https://leonidainteractive.com/news/gta-6-jason-lucia-lookalike-carjacking/"
S["gta6-fake-couple"] = dict(
    # Jason + Lucia meet their own 2022 leak models. No leaked footage is shown.
    title="A FAKE Jason and Lucia Will Rob You in GTA 6",
    thumb_text="FAKE COUPLE",
    hook_card="ROBBED BY THEMSELVES",
    cover_lines=["A FAKE JASON + LUCIA", "WANT YOUR CAR", "LOOK FAMILIAR?"],
    cover_frame={"shot": "launch_trailer_00263", "f": 0.5, "x": 0.25},   # Lucia at the red convertible (faces list)
    headline="The fake Jason and Lucia",
    open="motion",
    experiment="R10-jaw-drop-secret",
    beats=[
        ("Jason and Lucia can get robbed in GTA 6.", "CLIP:trailer_2_00795", None, "curious"),
        ("By Jason and Lucia.", "CLIP:extended_look_10196", None, "amused"),
        ("You're driving along, and a red car is blocking the road.", "CLIP:free_BrUkfMb7pj4_r0055_00005", None, None),
        ("A couple wants your car, and the woman has a gun.", "FACT", "A STRANGE COUPLE|WANTS YOUR CAR", None),
        ("And they look a lot like these two.", "OFFICIAL:vi_Jason_and_Lucia_07", None, "surprised"),
        ("One player posted: I just got jumped by people cosplaying as Lucia and Jason?", "FACT",
         "JUMPED BY|LUCIA AND JASON?", "amused"),
        ("But players noticed something. They look like the old Jason and Lucia.", "OFFICIAL:vi_Jason_Duval_10", None,
         None),
        ("In 2022, about 90 clips of the unfinished game leaked after a hack.", "FACT", "2022|THE BIG LEAK", "serious"),
        ("That was our first look at them, and their faces were very different.", "OFFICIAL:vi_Jason_and_Lucia_03", None,
         None),
        ("TheGamer says Rockstar kept those old models, and turned them into strangers.",
         "OFFICIAL:vi_Jason_and_Lucia_05", None, None),
        ("So the real Jason and Lucia end up fighting their own first draft.", "OFFICIAL:vi_Jason_and_Lucia_20", None,
         "excited"),
        ("Brilliant joke, or a bit creepy? Pick a side.", "OFFICIAL:vi_Jason_and_Lucia_09", None, None),
    ],
    facts=[
        {"claim": "TheGamer (30 Nov 2026): GTA 6 reuses the Jason and Lucia models from the 2022 leak as NPCs who cut off "
                  "the real pair and try to jack their car; the leak was the first time they were shown and the models "
                  "looked very different from the final game.", "sources": [TG_FAKE], "main": True},
        {"claim": "BroBible (30 Nov 2026): players' posts, e.g. 'I just got jumped by people cosplaying as Lucia and Jason? "
                  "They even got the same car WTF'; about 90 clips of unfinished gameplay leaked in September 2022 after a "
                  "hack of Rockstar.", "sources": [BB_FAKE], "main": True},
        {"claim": "Leonida Interactive: a red car sits across the road, a woman walks to the driver's door holding a gun, "
                  "the game labels the attackers 'Stranger', and it turns into a fight beside the car.",
         "sources": [LI_FAKE], "main": True},
    ],
    description="A couple who look a lot like Jason and Lucia can stop you in GTA 6 and go for your car. TheGamer says "
                "they're the old character models from the 2022 leak.\nSources: TheGamer, BroBible, Leonida Interactive.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GTA6EasterEgg"],
)


# ---- 17 Dec 2026 (16 Dec run): 0 G1 (no fresh footage), 5 stories around Jason, Lucia and the people behind them ----
TABP_LIVE = "https://tabplugins.com/gta-6s-rumored-lucia-actor-breaks-silence-with-rare-live-appearance/"
RETRO_LIVE = "https://www.retrocade.store/manni-perez-addresses-gta-6-lucia-casting-rumours/"
GG_LIVE = "https://games.gg/news/gta-6-lucia-actress-manni-perez-livestream-viral/"
IG_LIVE = "https://insider-gaming.com/gta-6s-rumored-lucia-refuses-to-acknowledge-the-game-in-new-livestream/"
HF_LIVE = "https://www.hypefresh.com/gta-6-lucia-actress-manni-l-perez-shares-pre-fame-waitress-story-and-studio-life/"
FW_RAUL = "https://fandomwire.com/gta-6-raul-bautista-actor-manny-perez-almost-rejected-role/"
LH_YES = "https://leonidahub.org/en/news/how-each-actor-said-yes-to-gta-6-the-stories-behind-the-cast"
NBC_RAUL = "https://notebookcheck.net/gta-6-actor-manny-perez-bought-a-ps5-just-to-play-the-game-he-s-part-of.1459748.0.html"
FW_HOOKUP = "https://fandomwire.com/gta-6-hidden-dialogue-confirms-jason-mandy-history/"
XBG_HOOKUP = "https://www.xboxygen.com/en/News-en/376228-gta-6-hidden-dialogue-jason-mandy-relationship"
VGT_FORBS = "https://vgtimes.com/gaming-news/175555-gta-6-actor-says-he-worked-on-the-game-for-nearly-five-years.html"
IXBT_FORBS = "https://ixbt.games/en/news/2026/11/25/pocti-piat-let-v-taine-akter-gta-vi-rasskazal-o-rabote-nad-igroi.html"
NAC_BAFTA = "https://www.nacionale.com/en/articles/why-wasnt-dylan-rourke-nominated-game-awards-gta-6-jason-bafta-longlist"
BEE_BAFTA = "https://beebom.com/bafta-game-awards-2027-longlist/"
VGC_BAFTA = "https://www.videogameschronicle.com/news/gta-6-leads-bafta-games-awards-2027-longlist-with-12-nominations/"

S["gta6-lucia-regular"] = dict(
    # R11 real person behind Lucia, in her own public words. Her pay is unknown and we say so.
    title="GTA 6's Lucia Told Everyone She's NOT Rich",
    thumb_text="NOT RICH",
    hook_card="NO MILLIONAIRE",
    cover_lines=["LUCIA'S ACTRESS", "SAYS SHE'S NOT RICH", "THEN GTA 6 CAME OUT"],
    cover_frame={"image": "img2", "zone": "lower"},   # vi_Lucia_Caminos_10: Lucia close-up in purple neon
    headline="Lucia's actress: not rich",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Lucia's actress went live and told everyone: I am not rich, people.", "CLIP:free_95zY2c2IKxg_04529", None,
         "curious"),
        ("This was October. Fans only suspected Manni Perez was Lucia.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("So the chat filled up with: Hi Lucia. Vice City. When does the NDA end?", "FACT",
         "HI LUCIA. WHEN DOES|THE NDA END?", "amused"),
        ("She didn't answer a single one.", "OFFICIAL:vi_Lucia_Caminos_09", None, None),
        ("Instead she talked about her cooking, her dog, and her small used car.", "OFFICIAL:vi_Jason_and_Lucia_20", None,
         "warm"),
        ("Her words: I ain't no millionaire. I'm a regular person.", "OFFICIAL:vi_Lucia_Caminos_08", "NO MILLIONAIRE", None),
        ("A few weeks later, GTA 6 came out. It made 3.79 billion dollars in one day.", "FACT",
         "$3.79 BILLION|IN ONE DAY", "surprised"),
        ("And the credits proved the fans right. She was Lucia all along.", "OFFICIAL:vi_Lucia_Caminos_05", None,
         "excited"),
        ("What did Rockstar pay her? Nobody outside knows. She's never said.", "OFFICIAL:vi_Lucia_Caminos_03", None,
         None),
        ("But last week, the regular person won Best Performance.", "OFFICIAL:vi_Lucia_Caminos_02", None, "warm"),
        ("Should the stars get a share of those billions? Yes or no?", "CLIP:extended_look_10196", None, None),
    ],
    facts=[
        {"claim": "Tab Plugins (26 Oct 2026) + Retrocade (27 Oct 2026): weeks before release, Manni Perez held an "
                  "11-minute Instagram Live; she said she is not wealthy, drives a small used sedan and does her own "
                  "cooking; 'I am not rich, people.' 'I ain't no millionaire ... I'm a regular person.' GAMES.GG: she "
                  "talked about cooking and living with her dog and ignored GTA comments; Rockstar had not confirmed her.",
         "sources": [TABP_LIVE, RETRO_LIVE, GG_LIVE], "main": True},
        {"claim": "Insider Gaming (26 Oct 2026): commenters asked 'hi Lucia', 'Vice City' and 'When does the NDA end?'; "
                  "she didn't acknowledge these.", "sources": [IG_LIVE], "main": True},
        {"claim": "HypeFresh (15 Dec 2026): Rockstar's credits listed her as Lucia on 19 Nov; GTA VI reportedly made $3.79 "
                  "billion on its first day; she has never published her pay; she won Best Performance on 10 Dec.",
         "sources": [HF_LIVE], "main": True},
    ],
    description="Weeks before GTA 6, Manni L. Perez went live on Instagram: 'I am not rich, people. I ain't no "
                "millionaire.' Then the credits named her as Lucia, and the game made $3.79 billion in a day. What she was "
                "paid has never been made public.\nSources: Tab Plugins, Retrocade, GAMES.GG, Insider Gaming, HypeFresh.",
    hashtags=["#GTA6", "#LuciaCaminos", "#ManniPerez"],
)

S["gta6-raul-nephew"] = dict(
    # A funny human story: the nephew who made him say yes. Not the biography told on 10 Dec (raul-perez).
    title="GTA 6's Bank Robber Said NO Until His NEPHEW Spoke Up",
    thumb_text="HE SAID NO",
    hook_card="NO TO GTA 6",
    cover_lines=["HE REFUSED GTA 6", "ONE CALL CHANGED IT", "THANK HIS NEPHEW"],
    cover_frame={"image": "img3", "zone": "lower"},   # vi_Raul_Bautista_01: Raul on the phone, face clear (one call changed it)
    headline="He said no to GTA 6",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason and Lucia's bank robber friend first said no to GTA 6.",
         "CLIP:free_9FL_IE9FJnM_r0115_00400", None, "curious"),
        ("He's Manny Perez, and he plays Raul Bautista.", "OFFICIAL:vi_Raul_Bautista_04", "RAUL BAUTISTA", None),
        ("About four years ago, his agent called about a video game. He said he had no time to play games.", "FACT",
         "NO TIME TO|PLAY GAMES", "amused"),
        ("Almost a year later, the agent tried again. So Manny called his nephew.", "OFFICIAL:vi_Raul_Bautista_01", None,
         None),
        ("And his nephew said: Bro, we've been waiting 13 years for that game.", "FACT", "BRO, WE'VE BEEN|WAITING 13 YEARS",
         "excited"),
        ("Suddenly, he had time.", "OFFICIAL:vi_Raul_Bautista_03", None, "amused"),
        ("He told his agent to lock this thing ASAP.", "OFFICIAL:vi_Raul_Bautista_04", None, None),
        ("He spent about three years on it. Now he calls it the biggest career break and opportunity I've ever had.",
         "FACT", "THE BIGGEST|CAREER BREAK", "warm"),
        ("He even bought a PS5 to play it. And he's struggling. He calls the controller the stick.",
         "OFFICIAL:vi_Raul_Bautista_03", None, "amused"),
        ("Who would yell at you for saying no to GTA 6? Tell me.", "OFFICIAL:vi_Raul_Bautista_04", None, None),
    ],
    facts=[
        {"claim": "FandomWire (6 Dec 2026, citing the Providence Journal and LA Times): Manny Perez plays bank robber Raul "
                  "Bautista; first contacted about four years ago, he said he didn't have time to play games; approached "
                  "again almost a year later he called his nephew: 'Bro, we've been waiting 13 years for that game'; he "
                  "told his agent to 'lock this thing ASAP'; about three years of work; 'the biggest career break and "
                  "opportunity I've ever had'; he bought a PS5 and finds the controller challenging.",
         "sources": [FW_RAUL, LH_YES], "main": True},
        {"claim": "Notebookcheck (25 Nov 2026): he bought a PS5 to play the game and jokingly called the DualSense "
                  "controller 'the stick'.", "sources": [NBC_RAUL], "main": True},
    ],
    description="Manny Perez plays Raul Bautista, GTA 6's bank robber. He first said he had no time for games. Then he "
                "called his nephew: 'Bro, we've been waiting 13 years for that game.'\nSources: FandomWire (citing the "
                "Providence Journal and LA Times), Leonida Hub, Notebookcheck.",
    hashtags=["#GTA6", "#GTAVI", "#RaulBautista"],
)

S["gta6-jason-confess"] = dict(
    # Couple secret with Jason's exact words. Mandy is fans' theory and said so.
    title="Jason CONFESSES Something to Lucia in GTA 6",
    thumb_text="JASON CONFESSED",
    hook_card="HIS CONFESSION",
    cover_lines=["JASON TOLD LUCIA", "ABOUT ANOTHER WOMAN", "FANS THINK THEY KNOW"],
    cover_frame={"shot": "trailer_1_00728", "f": 0.5, "x": 0.3},   # Lucia leaning over Jason, motel (faces list)
    headline="Jason confesses to Lucia",
    open="motion",
    experiment="R10-jaw-drop-secret",
    beats=[
        ("Jason has a confession for Lucia. And you can miss it.", "CLIP:trailer_1_00728", None, "curious"),
        ("It only comes out when Lucia sits down to meditate.", "OFFICIAL:vi_Lucia_Caminos_09", None, None),
        ("That's when you hear old conversations again.", "OFFICIAL:vi_Lucia_Caminos_10", None, None),
        ("And in one of them, Jason admits there was another woman.", "OFFICIAL:vi_Jason_Duval_02", None, "surprised"),
        ("Yeah, okay, we hooked up once, but, you know, barely.", "FACT", "WE HOOKED UP ONCE|BUT, BARELY", "amused"),
        ("And it was a long time ago.", "OFFICIAL:vi_Jason_Duval_06", None, "amused"),
        ("He never says her name.", "OFFICIAL:vi_Jason_Duval_11", None, "serious"),
        ("Fans think it's Mandy, who says she and Jason were supposed to get married. It's still only a theory.", "FACT",
         "FANS SAY: MANDY|JUST A THEORY", "excited"),
        ("Then he tells Lucia: I know how good I got it. I'm not gonna screw that up.", "OFFICIAL:vi_Jason_and_Lucia_13",
         None, "warm"),
        ("Again.", "OFFICIAL:vi_Jason_Duval_18", None, "amused"),
        ("If you were Lucia: forgive him, or walk out? Be honest.", "OFFICIAL:vi_Jason_and_Lucia_14", None, None),
    ],
    facts=[
        {"claim": "FandomWire (28 Nov 2026): in an optional dialogue heard during Lucia's meditation, Jason says 'Yeah, "
                  "okay, we hooked up once, but, you know, barely. And it was a long time ago.' and 'I know how good I got "
                  "it. I'm not gonna screw that up... again.' He never names the woman; fans suspect Mandy, who claims in "
                  "the Pipework mission that they were supposed to get married; 'still a theory'.",
         "sources": [FW_HOOKUP], "main": True},
        {"claim": "Xboxygen (15 Dec 2026): Lucia's optional meditation sessions let players hear earlier conversations "
                  "between characters; Mandy is never named in this one.", "sources": [XBG_HOOKUP], "main": True},
    ],
    description="When Lucia meditates in GTA 6, you can hear Jason admit to another woman: 'Yeah, okay, we hooked up once, "
                "but, you know, barely.' He never names her. Fans suspect Mandy, but that's only a theory.\nSources: "
                "FandomWire, Xboxygen.",
    hashtags=["#GTA6", "#JasonAndLucia", "#GTA6EasterEgg"],
)

S["gta6-actors-secret"] = dict(
    # How long the leads' actors kept quiet, told through the one man who has talked about it (Mike Forbs).
    title="GTA 6's Jason and Lucia Actors Hid This for YEARS",
    thumb_text="YEARS OF SECRETS",
    hook_card="THEY TOLD NOBODY",
    cover_lines=["THE ACTORS HID THIS", "NO PHOTOS. NO TALKING", "FOR YEARS"],
    cover_frame={"image": "img3", "zone": "lower"},   # vi_Boobie_Ike_02: Boobie with his phone, face clear of the logo
    headline="Hidden for years",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason and Lucia's actors reportedly started on GTA 6 back in 2020.", "CLIP:extended_look_10132", None,
         "curious"),
        ("That's from a man who kept the same secret. Mike Forbs, the actor behind Boobie Ike.",
         "OFFICIAL:vi_Boobie_Ike_01", "BOOBIE IKE", None),
        ("At his audition, nobody told him what the game was.", "OFFICIAL:vi_Boobie_Ike_02", None, None),
        ("Only when rehearsals began did he find out. It was GTA 6.", "FACT", "THE SECRET GAME:|GTA 6", "surprised"),
        ("Then came the rules. No photos in the studio. No talking about it. For almost five years.", "FACT",
         "NO PHOTOS|NO TALKING", "serious"),
        ("To become Boobie, he shaved his beard.", "OFFICIAL:vi_Boobie_Ike_03", None, None),
        ("Then he spent half a day surrounded by about 100 cameras, just making faces.", "FACT",
         "HALF A DAY|100 CAMERAS", "amused"),
        ("He says great things take time.", "OFFICIAL:vi_Vice_City_11", None, "warm"),
        ("And if he's right about 2020, Jason and Lucia's actors had to stay quiet even longer.",
         "OFFICIAL:vi_Jason_and_Lucia_03", None, None),
        ("Who's the first person you would have told? Be honest.", "OFFICIAL:vi_Jason_and_Lucia_09", None, None),
    ],
    facts=[
        {"claim": "VGTimes (24 Nov 2026) and iXBT (25 Nov 2026), from Mike Forbs' interview with the creator Burak: he plays "
                  "Boobie Ike and worked on GTA 6 from 2021 to early 2026, nearly five years; he auditioned without "
                  "knowing the project and learned it was GTA 6 when rehearsals began; confidentiality rules barred "
                  "discussing it or taking photos in the studio; he shaved his facial hair and spent half a day in a "
                  "capture rig with about 100 cameras; he said Manni L. Perez and Dylan Rourke started in 2020; 'Great "
                  "things take time.'", "sources": [VGT_FORBS, IXBT_FORBS], "main": True},
    ],
    description="Mike Forbs, who plays Boobie Ike, says he auditioned without knowing it was GTA 6, then kept quiet for "
                "almost five years. He also says Jason and Lucia's actors started back in 2020; Rockstar hasn't confirmed "
                "that.\nSources: VGTimes, iXBT.",
    hashtags=["#GTA6", "#JasonAndLucia", "#BoobieIke"],
)

S["gta6-rourke-bafta"] = dict(
    # Sequel to jason-snub (2,982 on YouTube, our best first day): the BAFTA longlist has him, next to Lucia's actress.
    title="GTA 6's Jason Actor Is Now Up AGAINST Lucia",
    thumb_text="JASON VS LUCIA",
    hook_card="JASON VS LUCIA",
    cover_lines=["JASON WAS LEFT OUT", "NOW HE FACES LUCIA", "ONE AWARD"],
    cover_frame={"shot": "trailer_2_01418", "f": 0.5, "x": 0.42},   # Jason on the motorbike, sunglasses, clear face
    headline="Jason vs Lucia",
    open="motion",
    experiment="R11-real-people",
    beats=[
        ("Jason's actor is back in the awards race.", "CLIP:trailer_2_01418", None, "excited"),
        ("He's Dylan Rourke. In November, The Game Awards left him off the Best Performance list.",
         "OFFICIAL:vi_Jason_Duval_02", "DYLAN ROURKE", None),
        ("Lucia's actress was on it. And on December 10, she won.", "OFFICIAL:vi_Lucia_Caminos_06", None, None),
        ("Rourke was in the crowd. He led the standing ovation.", "FACT", "HE STOOD UP|FOR HER", "warm"),
        ("But BAFTA has an award for leading roles too.", "OFFICIAL:vi_Jason_Duval_11", None, "curious"),
        ("And on its longlist, both of them are there.", "OFFICIAL:vi_ULTIMATE_EDITION_02", "BOTH OF THEM", "surprised"),
        ("So now it's Jason against Lucia.", "CLIP:extended_look_10132", None, "excited"),
        ("And against James Bond, Batman and Wolverine.", "FACT", "PLUS JAMES BOND|BATMAN, WOLVERINE", "amused"),
        ("It's only a longlist. The final names come out on March 11.", "OFFICIAL:vi_Jason_Duval_10", None, None),
        ("Some fans said his Jason was fine, just not award-worthy.", "OFFICIAL:vi_Jason_Duval_06", None, "serious"),
        ("Others said quiet is exactly who Jason is.", "OFFICIAL:vi_Jason_Duval_18", None, None),
        ("So who wins this one: Jason or Lucia? Pick one.", "OFFICIAL:vi_ULTIMATE_EDITION_01", None, None),
    ],
    facts=[
        {"claim": "Nacionale (Dec 2026): Dylan Rourke was not among the five Best Performance nominees announced 17 Nov 2026; "
                  "Manni L. Perez was, and won on 10 Dec; Rourke led a standing ovation (LADbible); BAFTA longlisted him for "
                  "Performer in a Leading Role on 8 Dec 2026; final nominations 11 March 2027; some fans called his voice "
                  "fine but not award-worthy, or suited to a quiet character.", "sources": [NAC_BAFTA], "main": True},
        {"claim": "Beebom (10 Dec 2026) and VGC (8 Dec 2026): the BAFTA 2027 longlist for Performer in a Leading Role "
                  "includes Dylan Rourke (Jason), Manni L. Perez (Lucia), Patrick Gibson (James Bond), Shai Matheson "
                  "(Batman) and Liam McIntyre (Wolverine).", "sources": [BEE_BAFTA, VGC_BAFTA], "main": True},
    ],
    description="The Game Awards left Jason's actor, Dylan Rourke, off the Best Performance list. BAFTA's longlist has him, "
                "right next to Lucia's actress, Manni L. Perez. Final nominees come out on 11 March 2027.\nSources: "
                "Nacionale, Beebom, VGC.",
    hashtags=["#GTA6", "#JasonDuval", "#DylanRourke"],
)


def build(topic: str, v: dict) -> dict:
    images, scenes = {}, []
    for i, beat in enumerate(v["beats"], 1):
        # 1 Dec 2026 (Hinglish test, H1): a 5th item is what the voice says (Hindi in Devanagari + English words); the
        # 1st stays the caption text in Roman letters, word for word.
        text, shot, callout, delivery = beat[:4]
        fact = None
        if shot == "FACT":
            # 1 Dec 2026 (owner: the pictures often don't match the words): no official shot shows this, so the beat
            # shows the fact itself in big words ("LINE 1|LINE 2", callout field) over the previous beat's picture,
            # blurred. Never an unrelated scene.
            fact, callout = callout, None
            key = scenes[-1]["image"]
        else:
            key = next((k for k, s in images.items() if s == shot), None) or f"img{len(images) + 1}"
            images[key] = shot
        scenes.append({"id": f"b{i}", "narration": text, "image": key, "delivery": delivery, "focus": None,
                       "motion": "push" if i % 3 else "drift", "transition": "cut", "callout": callout, "pop": None,
                       "arrow": None, "card_text": None, "tone": "normal", "markers": None,
                       **({"say": beat[4]} if len(beat) > 4 and beat[4] else {}),
                       **({"fact": fact} if fact else {})})
        if callout:   # 19 Nov 2026: the caption font has no rupee sign (it rendered as an empty box)
            scenes[-1]["callout"] = callout.replace("₹", "RS ")
    return {"viable": True, "title": v["title"], "thumb_text": v["thumb_text"], "hook_card": v["hook_card"],
            "hooks": [v["beats"][0][0]], "chosen_hook": 0, "images": images, "scenes": scenes,
            "facts": v["facts"], "description": v["description"], "hashtags": v["hashtags"],
            "affiliate_product": None, "written_by": "Claude in session (verified)",
            "experiment": v.get("experiment"),     # docs/GTA_LEARNINGS.md experiment id, e.g. "E1-short"
            "open": v.get("open"),                 # "motion" = no still title card (E7, 27 Nov 2026)
            # P1 packaging (4 Dec 2026): one short line on screen for the whole video (white box, top), no big logo
            **({"headline": v["headline"]} if v.get("headline") else {}),
            **({"voice": v["voice"]} if v.get("voice") else {}),   # a voice from channel.yaml voices (1 Dec: raunak)
            **({"lang": v["lang"]} if v.get("lang") else {}),       # "hinglish" (H1 test)
            # M1 meme format (4 Dec 2026): no narration; beats carry words only for timing; meme_text is the video
            **({"format": "meme", "meme_text": v["meme_text"], "seconds": v["seconds"],
                **({"text_y": v["text_y"]} if v.get("text_y") else {})} if v.get("format") == "meme" else {}),
            # cover + opening card words, written here (no paid cover call); the picture is the first beat's shot
            "cover": {"image": "img1", "lines": v.get("cover_lines") or [v["hook_card"]], "why": "written in session",
                      **({"frame": v["cover_frame"]} if v.get("cover_frame") else {})}}


def check_meme(topic: str, s: dict, shots: dict, cat: dict) -> list[str]:
    """M1 meme (4 Dec 2026): 1-3 clean CLIP shots that show exactly what the line jokes about, 5-15 s, one line of
    text (at most 110 characters), a title that is the joke's setup, never a fact claim we cannot back."""
    errs = []
    sec = float(s.get("seconds") or 0)
    if not 5 <= sec <= 15:
        errs.append(f"STRICT {topic}: meme must be 5-15 s (got {sec})")
    if not s.get("meme_text") or len(s["meme_text"]) > 110:
        errs.append(f"STRICT {topic}: meme_text must be 1-110 characters")
    if not 1 <= len(s["scenes"]) <= 3:
        errs.append(f"STRICT {topic}: meme has 1-3 beats")
    if s.get("text_y") and not 250 <= int(s["text_y"]) <= 1150:
        errs.append(f"STRICT {topic}: text_y must be 250-1150 (the bottom of the frame is under the app's buttons)")
    per = sec / max(1, len(s["scenes"]))
    for sc in s["scenes"]:
        kind, _, sid = s["images"].get(sc["image"], "").partition(":")
        if kind != "CLIP" or sid not in shots or shots[sid].get("avoid"):
            errs.append(f"STRICT {topic} {sc['id']}: meme beats use clean CLIP shots only ({sid})")
        elif (shots[sid]["end"] - shots[sid]["start"]) * 1.6 < per:
            errs.append(f"STRICT {topic} {sc['id']}: shot {sid} too short for {per:.1f} s")
    return errs


def check(topic: str, s: dict) -> list[str]:
    shots = json.loads((ROOT / "assets/official/shots.json").read_text())
    shots = shots.get("shots", shots)
    cat = json.loads((ROOT / "assets/official/catalogue.json").read_text())
    cat = cat.get("images", cat)
    if s.get("format") == "meme":
        return check_meme(topic, s, shots, cat)
    errs = []
    # 4 Dec 2026 (P1 packaging): every narrated Short carries one short headline on screen for the whole video.
    _hl = (s.get("headline") or "").strip()
    if not _hl:
        errs.append(f"STRICT {topic}: needs headline= (one line on screen for the whole video, P1)")
    elif not 3 <= len(_hl.split()) <= 10 or len(_hl) > 60:
        errs.append(f"STRICT {topic}: headline must be 3-10 words, at most 60 characters ({_hl})")
    # 3 Dec 2026 (analysis of 83 GTA Shorts, F39-F43 in docs/GTA_LEARNINGS.md): titles with a number got a YouTube
    # median of 717 views vs 1,040, questions 694 vs 1,022; openings that start with a series label or a vague
    # "GTA 6 has a secret ..." had the worst skip rates (39-56 %). Binding for scripts not made yet.
    import re as _r3
    _t = _r3.sub(r"GTA ?(VI|V|IV|6|5|4|3)\b", "", s.get("title") or "")
    if s.get("lang") != "hinglish":
        if _r3.search(r"\d", _t):
            errs.append(f"STRICT {topic}: no numbers in the title (F41: YouTube median 717 vs 1,040)")
        if "?" in (s.get("title") or ""):
            errs.append(f"STRICT {topic}: the title is a statement, not a question (F41: 694 vs 1,022)")
    _h = (s["scenes"][0]["narration"] if s.get("scenes") else "").strip()
    if _r3.match(r"(?i)(lucia files|part \d|episode|number one|#\d)", _h):
        errs.append(f"STRICT {topic}: the first sentence cannot start with a series label (F40: 56 % skip)")
    if _r3.match(r"(?i)GTA 6 has (a|its own) (secret|hidden)", _h):
        errs.append(f"STRICT {topic}: no 'GTA 6 has a secret ...' opening; say the surprise with a name (F40)")
    if not _r3.search(r"(?i)lucia|jason|actress|actor|michael|trevor|franklin|niko|tommy|cal\b|boobie|brian|real", _h):
        print(f"  warning {topic}: the first sentence names no person (F40: named openings skip 25 % vs 30 %)")
    for k, ref in s["images"].items():
        kind, _, sid = ref.partition(":")
        if kind == "CLIP" and (sid not in shots or shots[sid].get("avoid")):
            errs.append(f"{topic}: bad shot {sid}")
        if kind == "OFFICIAL" and sid not in cat:
            errs.append(f"{topic}: bad image {sid}")
        # 30 Nov 2026: lucia-files-2 used vi_Jason_and_Lucia_15 ("avoid: violence"; it showed masked Jason with a gun
        # over a line about Lucia). Older published scripts use some of these, so it is a warning, not an error.
        if kind == "OFFICIAL" and (cat.get(sid) or {}).get("avoid"):
            print(f"  warning {topic}: image {sid} is marked avoid ({cat[sid]['avoid']})")
    # 30 Nov 2026 (F37): the one Reel that described a strip-club job ("bartender and dancer") got Instagram reach 2
    import re as _rs
    for sc in s["scenes"]:
        if _rs.search(r"strip|stripper|dancer|pole|sex|naked|nude|lap dance|private dance", sc["narration"], _rs.I):
            print(f"  warning {topic} {sc['id']}: suggestive word (Instagram may not recommend the Reel, F37)")
    # 1 Dec 2026 (H1 Hinglish test): captions are matched to the spoken words one for one, so "say" and "narration"
    # must have the same number of words; a Hinglish script must name its voice.
    if any(sc.get("say") for sc in s["scenes"]):
        if not s.get("voice"):
            errs.append(f"{topic}: a Hinglish script needs voice= (e.g. raunak)")
        for sc in s["scenes"]:
            say = sc.get("say") or ""
            if not say:
                errs.append(f"{topic} {sc['id']}: every beat needs a 'say' line in a Hinglish script")
            elif len(say.split()) != len(sc["narration"].split()):
                errs.append(f"{topic} {sc['id']}: say has {len(say.split())} words, captions "
                            f"{len(sc['narration'].split())} (must match)")
            if "[" in say:
                errs.append(f"{topic} {sc['id']}: no audio tags inside 'say' (use the delivery field)")
    words = sum(len(sc["narration"].split()) for sc in s["scenes"])
    lo, hi = (65, 155) if s.get("open") == "motion" else (95, 175)   # E7 25-35 s; 4 Dec (R11, F41): 120-150 words best
    if not lo <= words <= hi:
        errs.append(f"{topic}: {words} words (want {lo}-{hi})")
    # 29 Nov 2026: an E7 video (no title card) opens on beat 1's footage, so that shot must be one clean CLIP of a
    # Jason/Lucia face: the first E7 render (tourist-trap) opened on a porch and a stranger for 2.5 s ("opens on X,
    # then Y" shots keep only their middle piece).
    if s.get("open") == "motion" and s["scenes"]:
        kind, _, sid = s["images"].get(s["scenes"][0]["image"], "").partition(":")
        shows = (shots.get(sid) or {}).get("shows", "") if kind == "CLIP" else ""
        import re as _re0
        if kind != "CLIP" or _re0.search(r"opens on|from behind|\bback\b|no face", shows) or not _re0.search(
                r"\b(Jason|Lucia)\b", shows):
            errs.append(f"{topic}: E7 beat 1 needs one clean moving Jason/Lucia face shot (has {kind}:{sid})")
    # 29 Nov 2026: the pipeline refuses a story script outside these beat counts (lucia-flowers failed with 7)
    blo = 6 if s.get("open") == "motion" else 8
    if not blo <= len(s["scenes"]) <= 28:
        errs.append(f"{topic}: {len(s['scenes'])} beats (want {blo}-28)")
    # 1 Dec 2026 (owner: "what's being said does not match what's being shown"): FACT cards replace unrelated
    # pictures; a few per video at most (a slideshow of cards loses viewers), never the opening beat.
    facts_n = [sc for sc in s["scenes"] if sc.get("fact")]
    if len(facts_n) > 3:
        errs.append(f"STRICT {topic}: {len(facts_n)} FACT cards (max 3; pick a topic the footage can show)")
    if s["scenes"] and s["scenes"][0].get("fact"):
        errs.append(f"STRICT {topic}: beat 1 cannot be a FACT card (the hook needs a moving face)")
    for sc in facts_n:
        ls_ = [x for x in sc["fact"].split("|") if x.strip()]
        if not 1 <= len(ls_) <= 3 or any(len(x.strip()) > 20 for x in ls_):
            errs.append(f"STRICT {topic} {sc['id']}: FACT card must be 1-3 lines of at most 20 characters ({sc['fact']})")
    # A name label over a picture says "this is that person". hell-mission put "MEET BEELZEBUB" on an unrelated man.
    import re as _rn
    for sc in s["scenes"]:
        m = _rn.match(r"\s*(?:MEET|THIS IS|THAT'S)\s+(.+)", (sc.get("callout") or ""), _rn.I)
        if m:
            kind, _, sid = s["images"].get(sc["image"], "").partition(":")
            shows = ((shots.get(sid) or {}) if kind == "CLIP" else (cat.get(sid) or {})).get("shows", "")
            name = m[1].split(",")[0].strip().split()[0]
            if name.lower() not in shows.lower():
                errs.append(f"STRICT {topic} {sc['id']}: label '{sc['callout']}' names someone the picture does not show")
    for sc in s["scenes"]:
        if len(sc["callout"] or "") > 34:
            errs.append(f"{topic}: long callout {sc['callout']}")
        # 19 Nov 2026: a 5 s beat on a 1.5 s shot ran on into an unrelated in-game social post. Mark beats whose shot
        # is clearly shorter than the line (about 2.8 spoken words a second; clips slow down at most 1.6x).
        kind, _, sid = s["images"].get(sc["image"], "").partition(":")
        if kind == "CLIP" and sid in shots:
            secs = len(sc["narration"].split()) / 2.8
            have = shots[sid]["end"] - shots[sid]["start"]
            # 1 Dec 2026: beats no longer run on into other shots (they showed scenes the words weren't about); a shot
            # slows to 1.6x at most, then freezes. Longer lines need a longer shot, a split line, or a FACT card.
            if have * 1.6 < secs - 0.3:
                errs.append(f"STRICT {topic} {sc['id']}: line ~{secs:.1f}s but shot {sid} is {have:.1f}s (pick a longer shot "
                            "or split the line)")
            elif have * 1.25 < secs:
                print(f"  warning {topic} {sc['id']}: line ~{secs:.1f}s, shot {sid} {have:.1f}s (slowed down)")
            # 19 Nov 2026: "QUOTE: <name>" over a character reads as if that character were the real person. Long
            # shot ranges (> 8 s) often hide other scenes with people, so they are not safe either.
            import re as _re
            who = (sc["callout"] or "").upper().partition("QUOTE:")[2].split(",")[0].strip()
            if who and who not in ("ROCKSTAR", "ROCKSTAR GAMES", "TAKE-TWO") and (
                    have > 8 or _re.search(r"\b(man|woman|men|women|couple|person|jason|lucia|girl|guy)\b",
                                           shots[sid].get("shows", ""), _re.I)):
                errs.append(f"{topic} {sc['id']}: quote label over people or a long mixed shot ({sid})")
    return errs


def _recent_plan(days: int) -> list:
    """PLAN rows from (today - 1) to today + days, plus reserves: the scripts whose covers are checked strictly."""
    import datetime as dt
    sys.path.insert(0, str(ROOT / "scripts"))
    try:
        import gta_queue as q
    except Exception:  # noqa: BLE001
        return []
    lo = max(dt.date.today().isoformat(), "2026-11-21")       # the rule starts with the 21 Nov videos
    hi = (dt.date.today() + dt.timedelta(days=days)).isoformat()
    return [r for r in q.PLAN if lo <= r[0] <= hi] + [(None, None, t) for t in getattr(q, "RESERVE", [])]


if __name__ == "__main__":
    out, errs = {}, []
    for t, v in S.items():
        out[t] = build(t, v)
        errs += check(t, out[t])
        print(t, sum(len(sc["narration"].split()) for sc in out[t]["scenes"]), "words,",
              len(out[t]["scenes"]), "beats,", len(set(out[t]["images"].values())), "shots")
    # 21 Nov 2026 (owner): cover words must say what the video is about -> 3 lines, 6-12 words, each <= 22 characters,
    # never starting with "GTA 6" (the real logo is above them). And no cover picture repeated from a recent video.
    new = {t for t in out if t in {x[2] for x in _recent_plan(4)}}
    import datetime as _dt
    _ist = (_dt.datetime.utcnow() + _dt.timedelta(hours=5, minutes=30)).date().isoformat()
    todo = {x[2] for x in _recent_plan(4) if x[0] is None or x[0] > _ist}     # not made yet (tomorrow on + reserves)
    # 23 Nov 2026 (cost): 10 of 10 morning scripts on 22-23 Nov were held by the paid script check, mostly for one
    # word stronger than the source ("never" for "still hasn't", "the biggest hint", a year not in the sources).
    # Catch those here for free: an absolute word or a year in the narration that no fact claim contains.
    import re as _re
    _abs = ("never", "biggest", "only", "always", "every", "all-time", "highest", "most", "best", "record",
            "nobody", "no one", "confirmed", "official", "joke")      # "first"/"ever" were mostly harmless ordinals
    for t in todo & set(out):
        ftxt = " ".join(f["claim"] for f in out[t]["facts"]).lower()
        for sc in out[t]["scenes"]:
            low = sc["narration"].lower()
            for w in _abs:
                if _re.search(rf"\b{_re.escape(w)}\b", low) and not _re.search(rf"\b{_re.escape(w)}\b", ftxt):
                    print(f"  warning {t} {sc['id']}: '{w}' is not in any fact claim (make sure the source says it, or reword)")
            for y in _re.findall(r"\b(19\d\d|20\d\d)\b", sc["narration"]):
                if y not in ftxt:
                    print(f"  warning {t} {sc['id']}: year {y} is not in any fact claim")
    seen = {}
    for t in list(out)[::-1]:
        c = out[t].get("cover") or {}
        lines = c.get("lines") or []
        if t in new:
            words = sum(len(x.split()) for x in lines)
            if len(lines) != 3 or not 6 <= words <= 12 or any(len(x) > 22 for x in lines):
                errs.append(f"{t}: cover_lines must be 3 lines, 6-12 words, each <= 22 characters ({lines})")
            # 21 Nov 2026: a 24-character callout ("32.5M COPIES PRE-RELEASE") ran under the corner logo and lost
            # its first digit; 23 characters fit ("AVATAR: $2.92B ALL-TIME").
            for sc in out[t]["scenes"] if t in todo else []:
                if len(sc["callout"] or "") > 23:
                    errs.append(f"{t} {sc['id']}: callout over 23 characters runs under the logo ({sc['callout']})")
            if any(x.upper().startswith(("GTA 6", "GTA VI")) for x in lines):
                errs.append(f"{t}: a cover line starts with 'GTA 6' (the logo already says it)")
        fr = c.get("frame") or {}
        if fr.get("shot"):
            key = ("CLIP:" + fr["shot"], round(float(fr.get("f", 0.5)), 1))
        else:
            img = fr.get("image") or c.get("image") or "img1"
            key = (out[t]["images"].get(img, ""), round(float(fr.get("t", -1)), 1))
        # 21 Nov analysis (R3 in docs/GTA_LEARNINGS.md): a clear Lucia/Jason face on the cover wins, faceless ones flop
        faces = {f["shot"] for f in json.loads((ROOT / "assets/official/attention_shots.json").read_text()).get("faces", [])}
        if t in new and fr.get("shot") and fr["shot"] not in faces:
            print(f"  warning {t}: cover shot {fr['shot']} is not in the 'faces' list (rule R3: use a Lucia/Jason face)")
        if t in new and key in seen and seen[key] != t:
            print(f"  warning {t}: cover picture {key[0]} (t={key[1]}) also used by {seen[key]}; set cover_frame")
        seen.setdefault(key, t)
    # 1 Dec 2026: the picture-vs-words rules ("STRICT") bind scripts not made yet; published ones only print them
    strict = [e for e in errs if e.startswith("STRICT ")]
    errs = [e for e in errs if not e.startswith("STRICT ")]
    for e in strict:
        t_ = e.split()[1].rstrip(":")
        if t_ in todo:
            errs.append(e[7:])
        elif t_ in out and t_ not in {x[2] for x in _recent_plan(0)}:
            pass
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    (ROOT / "config/gta_scripts.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print("wrote config/gta_scripts.json")
