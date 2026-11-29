"""Long-form video specs, written and fact-checked by Claude (owner, 29 Nov 2026: long-form videos alongside Shorts).

Run: PYTHONPATH=. python3 scripts/longform_specs.py  -> config/longform/<id>.json (checked by shorts.longform.check).
Every claim comes from the sources listed with the spec (the same verified facts as the Shorts in
scripts/gta_scripts.py). Rockstar's video policy: no ending or major story spoilers, no exploits.
Beat = [spoken line, shot id from assets/official/shots.json, on-screen callout or None].
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

SPECS = {}

SPECS["lucia-file"] = {
    "id": "lucia-file",
    "title": "Who Is Lucia? The Full Story of GTA 6's Real Main Character",
    "publish_at": None,
    "music": "series_epic_tech",
    "tags": ["GTA 6", "GTA VI", "Lucia", "Lucia Caminos", "Jason Duval", "Grand Theft Auto 6", "Manni L Perez",
             "GTA 6 story", "GTA 6 characters", "Leonida", "Vice City"],
    "description": ("Everything we know about Lucia Caminos, GTA 6's leading lady: where she comes from, why the game "
                    "opens with her in prison, why Rockstar cut the cast from four heroes to two, the relationship "
                    "system that has real men buying flowers, and the actress who was hiding in GTA 5 all along. "
                    "No ending spoilers.\n\nJason or Lucia: who is the real main character? Tell us in the comments."),
    "thumbnail": {"shot": "trailer_1_00084", "f": 0.6, "x": 0.5, "side": "left", "lines": ["THE REAL", "HERO?"]},
    "chapters": [
        {"title": None, "beats": [
            ["She's five foot three.", "trailer_1_00065", None],
            ["Her father taught her to fight before she could even walk.", "extended_look_10387", None],
            ["And the very first thing GTA 6 does is lock her in a prison cell.", "trailer_1_00084", None],
            ["Her name is Lucia Caminos.", "extended_look_10196", None],
            ["You might think she's Jason's sidekick.", "trailer_2_00976", None],
            ["She isn't.", "trailer_1_00686", None],
            ["Rockstar threw out a four-hero idea to build the game around her and Jason,", "extended_look_03021", None],
            ["her love meter has real men going out to buy flowers,", "trailer_2_00795", None],
            ["and the woman who plays her was hiding inside GTA 5 for years.", "trailer_2_00631", None],
            ["This is the full story of GTA 6's real main character. No ending spoilers.", "extended_look_07899", None],
        ]},
        {"title": "A Liberty City girl", "beats": [
            ["Let's start with where she comes from.", "trailer_1_00300", None],
            ["Lucia isn't from Vice City at all.", "trailer_1_00026", None],
            ["Rockstar says she moved there from Liberty City.", "trailer_2_00346", "FROM LIBERTY CITY"],
            ["That's GTA's version of New York, the city of GTA 4.", "extended_look_12327", "GTA 4's CITY"],
            ["And her official bio has one line that says a lot.", "extended_look_10196", None],
            ["Lucia's father taught her to fight as soon as she could walk.", "extended_look_10387", None],
            ["That's not a throwaway detail.", "launch_trailer_00631", None],
            ["It's the first thing Rockstar wants you to know about her.", "trailer_1_00686", None],
            ["The other half of her story is her mom.", "extended_look_03894", None],
            ["More than anything, Lucia wants the good life her mom has dreamed of since their days in Liberty City.",
             "extended_look_04180", None],
            ["Her mom dreamed about it.", "extended_look_05748", None],
            ["Lucia is the one prepared to take matters into her own hands.", "trailer_1_00625", None],
            ["Then players found something Rockstar never announced.", "extended_look_09166", None],
            ["Lucia's in-game driver's licence.", "extended_look_08816", "DRIVER'S LICENCE"],
            ["It was issued in Liberty City.", "trailer_1_00356", None],
            ["It says she's five foot three.", "extended_look_10132", "5 FT 3 IN"],
            ["And it gives her date of birth as November the twentieth, two thousand.", "extended_look_09026",
             "BORN 20 NOV 2000"],
            ["That makes her twenty six.", "trailer_2_00882", "AGE 26"],
            ["And here's the funny part.", "trailer_1_00248", None],
            ["GTA 6 came out on November the nineteenth.", "trailer_1_00398", None],
            ["So if the licence is right, Lucia turned twenty six the day after her own game came out.",
             "launch_trailer_00670", None],
            ["Rockstar hasn't confirmed the ages itself, but the licence is right there in the game.",
             "extended_look_07899", None],
        ]},
        {"title": "Leonida Penitentiary", "beats": [
            ["Now, the prison.", "trailer_2_00498", None],
            ["GTA 6 doesn't open with a heist or a car chase.", "trailer_1_00050", None],
            ["It opens with Lucia's prison prologue.", "trailer_1_00065", "PRISON PROLOGUE"],
            ["Remember the orange jumpsuit from the first trailer?", "trailer_1_00084", None],
            ["That's where the whole game begins.", "trailer_2_00631", None],
            ["So what did she do?", "trailer_2_00605", None],
            ["Rockstar keeps it short.", "trailer_2_00518", None],
            ["Fighting for her family landed her in the Leonida Penitentiary.", "trailer_2_00498",
             "LEONIDA PENITENTIARY"],
            ["Not greed. Family.", "extended_look_10196", None],
            ["And how did she get out?", "trailer_1_00050", None],
            ["Rockstar's answer is two words.", "trailer_1_00065", None],
            ["Sheer luck.", "trailer_2_00860", "SHEER LUCK"],
            ["Her bio also has a promise to herself.", "launch_trailer_00631", None],
            ["Only smart moves from here.", "extended_look_09026", "ONLY SMART MOVES"],
            ["Which is funny, because the trailers also show her robbing a convenience store in a red bandana.",
             "trailer_1_00686", None],
            ["Meanwhile, on the outside, Jason is getting ready for her.", "trailer_2_00081", None],
            ["Early in the game, when you play as Jason, he prepares his home for Lucia's return.",
             "trailer_2_00232", None],
            ["Groceries. Repairs. Flowers.", "trailer_2_00416", None],
            ["Remember the flowers. They matter later.", "trailer_2_00114", None],
        ]},
        {"title": "Why two heroes, not four", "beats": [
            ["Here's something most players don't know.", "trailer_1_00300", None],
            ["Rockstar first talked about something very different.", "extended_look_03021", None],
            ["GTA 5 let you switch between three heroes: Michael, Franklin and Trevor.", "extended_look_09766",
             "GTA 5: 3 HEROES"],
            ["So Rockstar asked the obvious question.", "extended_look_12920", None],
            ["Rob Nelson, co-head of Rockstar North, told IGN what they asked themselves.", "extended_look_06719", None],
            ["How do we follow up three characters? Is it four characters now?", "extended_look_07351",
             "FOUR HEROES?"],
            ["They decided against it.", "extended_look_10196", None],
            ["Nelson said they worried about diluting the amount of player time with each character,",
             "extended_look_09166", None],
            ["and so the connection you feel with them.", "extended_look_07899", None],
            ["So they went the other way.", "trailer_2_01400", None],
            ["Two characters, in a relationship.", "launch_trailer_00670", "2 HEROES, 1 COUPLE"],
            ["And then came the hard part.", "trailer_2_01437", None],
            ["How do you make players feel, I love them both?", "trailer_2_00795", None],
            ["Nelson called chemistry a notoriously hard thing to do in any sort of entertainment.",
             "trailer_1_00728", None],
            ["Either the characters and the actors have it, or they don't.", "trailer_2_00976", None],
            ["His verdict: I think we've got it.", "launch_trailer_00263", None],
            ["Which means Lucia was never a side character.", "extended_look_10132", None],
            ["She's one of the two people the whole game is built around.", "extended_look_08816", "1 OF 2 HEROES"],
        ]},
        {"title": "The love meter", "beats": [
            ["And that relationship isn't just in the cutscenes.", "trailer_2_00882", None],
            ["It's a system you play.", "extended_look_04180", None],
            ["Fix the car. Buy flowers. Pick up groceries.", "extended_look_04835", None],
            ["Order a necklace. Get a haircut. Do repairs around the house.", "extended_look_03826", None],
            ["Each one pops up with the same message.", "extended_look_02226", None],
            ["Lucia will appreciate this.", "trailer_2_00882", "LUCIA WILL APPRECIATE THIS"],
            ["When something changes how they feel, a heart notification appears.", "trailer_1_00728", None],
            ["You can hold R2 to hold hands.", "launch_trailer_00670", None],
            ["And as Vice put it, even robbing a bank together counts as quality time.", "extended_look_09994",
             None],
            ["There are four levels.", "extended_look_10196", None],
            ["Hot Together. Crazy in Love. Not So Hot. And Running on Empty.", "trailer_2_01437",
             "4 LOVE LEVELS"],
            ["And it drops faster than people expected.", "extended_look_09432", None],
            ["Players on Reddit say they lost a level after less than one in-game day apart.", "extended_look_02502",
             None],
            ["Ignore her calls, leave her behind on a trip, and it slides.", "extended_look_09166", None],
            ["Some story paths even need the couple at Crazy in Love or Hot Together.", "trailer_2_00976", None],
            ["So, can they break up?", "trailer_2_01437", None],
            ["This is where Rockstar's answers sound like two different things.", "extended_look_12920", None],
            ["In August, Nelson told IGN, They will remain partners in crime.", "extended_look_03021",
             "PARTNERS IN CRIME"],
            ["Romantically close or not, they will still work together.", "extended_look_09994", None],
            ["Then in November he told Edge Magazine, We start them wanting to be together.",
             "launch_trailer_00670", None],
            ["It's yours to keep or yours to lose.", "trailer_2_00759", "YOURS TO KEEP OR LOSE"],
            ["Put those together and the answer is simple.", "extended_look_07899", None],
            ["They can stop being a couple. They never stop being partners in crime.", "trailer_1_00686", None],
        ]},
        {"title": "Training the men", "beats": [
            ["And then GTA 6 did something nobody predicted.", "trailer_1_00300", None],
            ["It started changing what real people do.", "extended_look_15564", None],
            ["Remember the flowers?", "trailer_2_00416", None],
            ["Right after launch, a post on X said GTA 6 might be training men on the skills necessary to be "
             "a better boyfriend.", "extended_look_11437", None],
            ["It was viewed one point four million times.", "extended_look_12606", "1.4M VIEWS"],
            ["Then a woman named Monroe Cammack posted on Threads about her husband.", "extended_look_04815", None],
            ["He left his gaming session to buy cat food.", "extended_look_07057", None],
            ["He came home with flowers and ice cream for her.", "extended_look_06535", None],
            ["His reason? If he has to get Lucia flowers, he has to get her flowers too.", "trailer_2_00795", None],
            ["One reply summed it up. They're training the men.", "extended_look_06595", "TRAINING THE MEN"],
            ["But not everyone was laughing.", "extended_look_10037", None],
            ["Across TikTok, X and Reddit, couples argued about whether dating Lucia counts as cheating.",
             "extended_look_03894", "IS IT CHEATING?"],
            ["One Reddit user said, Don't treat AI better than your actual girl.", "extended_look_05543", None],
            ["Others pushed back. If a digital character ends your relationship, it was going to end anyway.",
             "extended_look_10919", None],
            ["Some couples even signed ten-day contracts so their partner wouldn't interrupt their missions.",
             "extended_look_12920", "10-DAY CONTRACTS"],
            ["A love meter in a crime game, causing real arguments at home.", "trailer_2_01437", None],
            ["That's how real Lucia feels to people.", "extended_look_10196", None],
        ]},
        {"title": "The woman behind Lucia", "beats": [
            ["Which brings us to the person who makes her feel that real.", "launch_trailer_00631", None],
            ["Lucia is played by Manni L. Perez.", "extended_look_10132", "MANNI L. PEREZ"],
            ["She shared the character graphic on her own Instagram.", "extended_look_02226", None],
            ["And here's the twist.", "trailer_1_00300", None],
            ["Her very first credit on IMDb is a character called Clubber 2.", "launch_trailer_00450", "CLUBBER 2"],
            ["In GTA 5.", "extended_look_09766", "GTA 5"],
            ["She's also credited as an unnamed blackjack dealer in a GTA Online update from 2019.",
             "extended_look_12606", "GTA ONLINE, 2019"],
            ["So the woman leading GTA 6 was inside GTA 5 for years, and almost nobody noticed.", "trailer_2_00631",
             None],
            ["She isn't just acting tough, either.", "extended_look_10387", None],
            ["She trains in Muay Thai, Brazilian jiu-jitsu and MMA.", "launch_trailer_00570", "MUAY THAI, BJJ, MMA"],
            ["On TV, her big break was Law and Order, Special Victims Unit, in 2020.", "trailer_2_01293", None],
            ["She played a young boxer called Esperanza Morales.", "extended_look_10196", None],
            ["Perez said, I basically just played myself, but a bit less animated.", "launch_trailer_00631", None],
            ["That role won her an Imagen Award for best supporting actress.", "extended_look_12735", None],
            ["And this year, her work as Lucia earned a nomination for best performance at The Game Awards.",
             "extended_look_07446", "GAME AWARDS NOMINEE"],
            ["Back in 2018, she told an interviewer her biggest fear.", "extended_look_08816", None],
            ["My biggest fear is to play a woman that needs to be saved by a man.", "trailer_1_00065", None],
            ["Now think about Lucia.", "trailer_2_00631", None],
            ["She starts the game in a cell. Her father raised her to fight.", "extended_look_10387", None],
            ["And Rockstar's promise is only smart moves from here.", "trailer_1_00625", None],
        ]},
        {"title": "The secret smart answer", "beats": [
            ["A few last things most Lucia fans miss.", "extended_look_03021", None],
            ["In Chapter 1, there's a quiet scene you can lose forever.", "extended_look_04180", None],
            ["After the mission Down to Earth, go back to Jason's house in the morning.", "trailer_2_00081", None],
            ["Follow Lucia to the balcony and she guides Jason through meditation.", "launch_trailer_00670",
             "CHAPTER 1 ONLY"],
            ["After Chapter 1, it's gone for good.", "trailer_2_00831", None],
            ["Her heist friend in Chapter 2, Vicki, works at a strip club called Delights.", "extended_look_12606",
             None],
            ["And she's reportedly played by an actress from Orange Is the New Black, a show set in a women's prison.",
             "trailer_2_00605", "REPORTED, NOT CONFIRMED"],
            ["And community guides count fifteen extra looks for Lucia, hidden in magazines around Leonida.", "extended_look_10699",
             "15 HIDDEN LOOKS"],
            ["So, who is Lucia?", "extended_look_10196", None],
            ["Here's the secret smart answer.", "trailer_1_00398", None],
            ["She isn't Jason's sidekick, and she isn't a love interest.", "trailer_2_00976", None],
            ["Rockstar dropped a four-hero idea to make her one of two leads.", "extended_look_03021", None],
            ["The game opens on her, not him.", "trailer_1_00084", None],
            ["And the woman playing her was afraid of exactly one thing: playing someone who needs saving.",
             "launch_trailer_00631", None],
            ["Lucia was built to be the one who saves herself.", "extended_look_08816", None],
            ["So be honest.", "trailer_2_01400", None],
            ["Who is the real main character of GTA 6, Lucia or Jason?", "extended_look_07899", None],
            ["Pick a side in the comments.", "launch_trailer_00670", "LUCIA OR JASON?"],
        ]},
    ],
    "sources": [
        "https://www.gamesradar.com/games/grand-theft-auto/liberty-city-lives-on-in-spirit-as-gta-6-reveals-new-protagonist-lucia-is-from-gtas-new-york",
        "https://www.gtaboom.com/everything-confirmed-about-jason-and-lucia-in-gta-6-cc2c",
        "https://www.unilad.com/technology/gta-6-players-discover-jason-lucia-ages-202979-20261126",
        "https://www.forbes.com/sites/brianmazique/2026/11/12/gta-6-unlocks-at-midnight-on-november-19-but-millions-of-americans-can-start-playing-the-night-before/",
        "https://www.notebookcheck.net/GTA-6-PC-ports-reach-gameplay-despite-Take-Two-s-GitHub-DMCA.1459752.0.html",
        "https://openthemagazine.com/lifestyle/gta-6s-lucia-is-making-boyfriends-and-husbands-step-up-meet-the-actor-behind-the-viral-sensation",
        "https://www.dexerto.com/gta/gta-6-almost-had-four-playable-characters-instead-of-just-jason-and-lucia-3403255/",
        "https://outputlag.com/guides/gta-6-lucia-relationship/",
        "https://www.vice.com/en/article/gta-6-dating-vice-city/",
        "https://vipgamenews.com/gta-6-jason-lucia-relationship-decay",
        "https://gamerant.com/gta-6-jason-lucia-relationship-deterioration-quickly/",
        "https://www.gamesradar.com/games/grand-theft-auto/gta-6-wont-let-you-break-up-lucia-and-jason-no-matter-how-poorly-you-treat-them-they-will-remain-partners-in-crime/",
        "https://gamesradar.com/games/grand-theft-auto/gta-6-lets-you-break-up-jason-and-lucia-if-you-want-and-we-can-thank-red-dead-redemption-2s-arthur-morgan-for-the-choice",
        "https://newsweek.com/in-gta-6-the-ultimate-male-fantasy-is-being-a-good-boyfriend-12741017",
        "https://www.ibtimes.co.uk/gta-6-lucia-inspires-flowers-ice-cream-gesture-1835112",
        "https://www.unilad.com/technology/gta-6-sparks-fierce-debate-in-game-courtship-counts-as-cheating-513504-20261119",
        "https://www.ladbible.com/entertainment/gaming/gta-6-jason-lucia-manni-perez-dylan-rourke-484374-20261119",
        "https://www.yahoo.com/entertainment/celebrity/article/the-gta-6-voice-actor-for-lucia-has-finally-been-revealed-what-to-know-about-manni-perez-161144388.html",
        "https://www.tvline.com/2325622/gta-6-lucia-actress-manni-l-perez-law-and-order-special-victims-unit-role/",
        "https://gameriv.com/gta-6-dont-miss-this-secret-lucia-activity-in-chapter-1/",
        "https://www.videogameschronicle.com/guide/gta-6-vicki-can-you-romance-vicki-in-gta-6/",
        "https://www.playstationlifestyle.net/2026/11/23/gta-6-orange-is-the-new-black-star-cabaret-bar",
        "https://www.notebookcheck.net/GTA-6-Waink-app-unlocks-new-hairstyles-and-makeup-for-Jason-and-Lucia.1458943.0.html",
    ],
}


def main() -> int:
    from shorts import longform as LF
    out = ROOT / "config" / "longform"
    out.mkdir(parents=True, exist_ok=True)
    bad = 0
    for sid, spec in SPECS.items():
        errs = LF.check(spec)
        words = sum(len(b[0].split()) for ch in spec["chapters"] for b in ch["beats"])
        print(f"{sid}: {words} words (~{words / 150:.1f} min), {sum(len(c['beats']) for c in spec['chapters'])} beats"
              + ("" if not errs else "\n  - " + "\n  - ".join(errs)))
        bad += bool(errs)
        (out / f"{sid}.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
