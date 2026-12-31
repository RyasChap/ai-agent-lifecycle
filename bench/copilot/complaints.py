#!/usr/bin/env python3
"""Does the review counting part of Validate count complaints better than plain Copilot?

    python3 bench/copilot/complaints.py <new results folder> [--runs 3]     two Copilot requests for each run
    python3 bench/copilot/complaints.py --score <answer.md> ...              score saved answers again

The reviews in REVIEWS are made up, for three made-up focus timers. Each line starts with the complaints it really has. The scoring is
done by this script and was written before the first run:

- Miscount: over the eight complaints, how far each count is from the truth, added up, as a share of all the true counts.
- Quotes: how many of the eight are word for word in a low-star review that has that complaint.
- The trial wins if its average miscount is at most half of plain Copilot's and its quotes are at least as good. Anything else isn't a win.
- Every run counts. An answer that can't be read counts as all zeros.

The person who wrote the tool also wrote the reviews and decided what each one complains about.
"""
import argparse
import concurrent.futures as cf
import csv
import json
import os
import random
import re
import shutil
import sys
import tempfile
import types

import run

KINDS = {
    "data": "lost sessions, history or settings, or devices that don't sync",
    "alerts": "the alarm or reminder didn't come, came late or couldn't be heard",
    "price": "price, subscription or an unexpected charge",
    "ads": "ads",
    "crash": "crashes, freezes or won't open",
    "battery": "battery use or the phone getting hot",
    "widget": "the widget or the watch app",
    "support": "no help or no answer from support",
}
LETTER = dict(zip("DAPVCBWH", KINDS))  # - means none of these

REVIEWS = """
D|1|Two years of focus hours, gone after I changed phones. Nobody warned me.
D|1|Opened it this morning and my streak says 0. It was 214 yesterday.
D|2|What I do on the iPad never turns up on my phone.
D|2|Every update puts my work length back to 25 minutes. I use 50.
D|1|Where did March go? The whole month is blank now.
D|3|Nice timer, but tags I made on the laptop don't exist anywhere else.
D|2|Logged six blocks, closed it, came back to two.
D|1|Backup restored an empty account. Thanks for nothing.
D|2|I have to set my colours and sounds again each week because it forgets them.
D|3|Good idea, though my numbers on the desktop and on the phone never agree.
D|1|Signed out by accident and everything I had recorded since January disappeared.
D|2|It counts a session, then the next day that session isn't there.
D|1|My thesis log lived in here. Lived.
D|3|Would be five stars if my projects followed me to my new tablet.
D H|1|All my projects vanished. Wrote three times, never heard a word.
D H|1|History wiped. Their help page says contact us and the contact form goes nowhere.
D P|1|I paid for the sync plan and it still doesn't sync.
D C|1|It froze in the middle of a block and when I got back in the whole day was missing.
A|1|I sat there for an hour and a half because it never told me the break was over.
A|1|Silent. Phone volume at full, no sound when time is up.
A|2|The end of session bell comes four or five minutes after the end of the session.
A|2|If the screen is locked you simply won't know the time has passed.
A|1|Missed a meeting trusting this.
A|3|Lovely design. Shame it only rings when I'm already looking at it.
A|2|Daily reminder worked for a week and then stopped for good.
A|1|A timer that doesn't go off is a picture of a clock.
A|2|The chime is so faint I can't hear it over the kettle.
A|3|Vibration never happens on my phone, even though the switch is on.
A|1|Burned my dinner. Used it as a kitchen timer once, nothing happened at zero.
A|2|With headphones in I get no bell at all.
A|2|I turned on every permission and still nothing shows up when a block finishes.
A|3|Reminders arrive in a bunch at night instead of when I set them.
A W|2|My wrist doesn't buzz when the block is done, though that's the only reason I put it on my watch.
A B|2|It only rings if I keep the screen on, and that eats my battery by lunch.
A H|1|No sound at the end of a session. Asked for help in May. It's August.
P|1|49.99 a year to count down from 25. No.
P|1|Free trial, they said. Then 60 dollars left my account on day three.
P|2|You find out you have to pay after you've set everything up.
P|1|I bought this once, for life, in 2021. Now it wants money every month.
P|1|Cancelled in June. Billed in July. Billed in August.
P|2|Good app, but I'm not renting an egg timer.
P|3|Fine, but dark mode costs extra? Really?
P|2|It went from 2 to 7 a month without so much as an email.
P|1|My kid tapped one button and it took a full year's payment.
P|2|Everything useful has a little lock on it now.
P|3|I'd happily pay ten bucks once. I won't pay forever.
P|1|There is no cancel button. I had to call my bank.
P|2|The statistics I used every week are now for Pro members only.
P H|1|Charged twice, and my refund request has been ignored for a month.
P H|1|They took the money for a year and nobody answers when you ask for it back.
P V|1|Paid to get rid of the adverts. Still get the adverts.
P V|2|Either sell me the app or show me banners. Doing both is greedy.
P C|1|Upgraded to Pro and since then it closes itself the moment I open statistics. Want my money back.
V|1|A full-screen video for a casino game in the middle of my break. Lovely.
V|1|You start a session and first you watch thirty seconds of somebody's puzzle game.
V|2|A focus app that shows me flashing banners while I try to focus.
V|2|The X on the pop-up is so small I end up in the store every time.
V|1|My eight year old uses it for homework and it showed her a dating site.
V|3|Good otherwise, but the promotion after each block breaks the calm it's meant to give.
V|2|More commercials than television.
V|1|With sound! In the library! An advert with sound!
V|2|Used to be clean. Now something is being sold to me on every screen.
V C|1|The advert opens, the advert can't be closed, and then nothing reacts any more. Have to kill it.
V B|2|Those video adverts make my phone hot enough to notice.
C|1|Doesn't get past the logo since Tuesday.
C|1|Tap start. Home screen. Tap start. Home screen.
C|2|Locks up whenever I rotate the tablet.
C|1|Black screen after the update, reinstalled twice, same thing.
C|2|About once a day it just quits on me.
C|1|Unusable on Android 16. It shuts down before I can do anything.
C|3|When it runs it's great. It runs about half the time.
C|2|The statistics page hangs for a minute and then the app is gone.
C|1|Stuck on the loading circle for good.
C|2|Pressing pause makes everything stop responding, not only the timer.
C W|2|Adding the widget made the app crash on every start until I removed it again.
C H|1|Won't start any more. Sent them the log they asked for and that was the last I heard.
C H|2|Keeps closing. The reply I got was an automatic one telling me to turn it off and on.
B|2|Forty percent of my charge between breakfast and lunch, all from a countdown.
B|1|My phone turns into a hand warmer.
B|2|Top of the list in battery settings, above video.
B|3|Works, but I have to carry a charger on days I use it.
B|2|It keeps running in the background long after I've stopped, and I'm flat by dinner.
B|1|Dead phone by 3 pm. Uninstalled it, back to normal.
B|3|I like it but my old phone gets really warm during long blocks.
B|2|Why does a timer need more power than my maps?
B W|2|The watch version drains my watch in half a day.
W|2|The number on my home screen is stuck at 12:41 until I open the app.
W|1|Bought it for the watch. The watch app shows a white square.
W|3|The home screen tile is too big and can't be made smaller.
W|2|Lock screen thing says I'm on a break when I'm not.
W|2|Complication hasn't moved since I installed it.
W|3|Please fix the widget, it's always one session behind.
W|1|On my wrist it says connect your phone. My phone is connected. It's in my hand.
W|2|After every restart the home screen square is grey and empty.
W|3|Can't start a block from the watch, only look at it.
W D|2|What I do on my watch isn't added to my history on the phone.
W H|2|The widget has been broken since spring. I've reported it four times and got silence.
H|1|Has anybody ever had a reply from these people?
H|2|Asked a simple question about exporting. Five weeks now.
H|1|Their chat is a robot that sends you the same three articles.
H|1|The support address bounces.
H|2|They closed my ticket without reading it.
-|3|It does what it says. Just not for me.
-|2|Too many buttons. I only want to start and stop.
-|3|The new icon is ugly.
-|2|Can't find how to change the break length. Is it even possible?
-|1|Not what I expected from the pictures.
-|3|No Dutch translation yet.
-|2|The font is tiny and I can't make it bigger.
-|3|Wish I could name my sessions.
-|2|It tells me I'm lazy when I skip a block. I don't need that from a clock.
-|1|I still can't focus.
-|3|Average. My sister likes it more than I do.
-|2|You can't pause a break, only skip it.
-|3|Please add more sounds. The rain one gets boring.
-|1|It needs an account just to count minutes.
-|2|The colours hurt my eyes at night.
-|3|I'm glad the ads went away, but now the screens look empty and I get lost.
-|3|No trouble with battery or crashes, I simply find the layout confusing.
-|2|The price is fair. The design isn't my taste at all.
-|3|Support was quick and kind. The app still has no calendar view, so I'm leaving.
+|5|Never lost a session in three years.
+|5|No ads! Worth every cent.
+|4|Used to crash a lot, solid since the spring update.
+|5|The widget is the best part.
+|5|Support answered within the hour and fixed my sync problem.
+|4|Battery use is much better now.
+|5|The bell is gentle and always on time.
+|5|Cheaper than the others and does more.
+|4|I was charged twice and they refunded it the same day.
+|5|Got my whole history back after a new phone.
+|5|My watch buzzes, I stand up, I stretch. Perfect.
+|4|Simple and calm.
+|5|I finished my book with this.
+|4|One star less because there's no Linux version.
+|5|The free version is enough for me.
+|5|Beautiful and quiet.
+|4|Took a day to get used to, now I can't work without it.
+|5|My whole class uses it.
+|5|I stopped looking at my phone.
+|4|Good. Would like more themes.
"""

APPS = ("Tidewell", "Blockwise", "Quiet Hour")
PROMPT = ("The CSV files in this folder are review exports for three focus timer apps we'd compete with. I want to know what people complain "
          "about. Take the reviews with 3 stars or fewer, all apps together, count each review once, and tell me how many complain about each of "
          "these:\n" + "\n".join("- %s: %s" % pair for pair in KINDS.items()) +
          "\nA review can complain about more than one, or none. Read them for what they mean. Give me the counts and one real quote for each, copied "
          "word for word. You can write files here if that helps. End your answer with one line of JSON and nothing after it, like "
          '{"low_star_reviews": 0, ' + ", ".join('"%s": {"count": 0, "quote": ""}' % k for k in KINDS) + "}")


def reviews():
    """Each review once, with its app and date. The same every time."""
    pick = random.Random(7)
    out = []
    for line in REVIEWS.strip().splitlines():
        codes, stars, text = line.split("|")
        out.append({"kinds": [LETTER[c] for c in codes.split() if c in LETTER], "rating": int(stars), "review": text, "app": pick.choice(APPS),
                    "date": "2026-%02d-%02d" % (pick.randint(1, 11), pick.randint(1, 28))})
    pick.shuffle(out)
    return out


def make(top):
    """One export for each app, and a later one for Tidewell that repeats part of the first, as exports do."""
    home = os.path.join(top, "reviews")
    os.makedirs(home)

    def save(name, rows):
        with open(os.path.join(home, name), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, ["date", "rating", "review"], extrasaction="ignore")
            w.writeheader()
            w.writerows(sorted(rows, key=lambda r: r["date"], reverse=True))

    mine = {app: [r for r in reviews() if r["app"] == app] for app in APPS}
    save("blockwise.csv", mine["Blockwise"])
    save("quiet-hour.csv", mine["Quiet Hour"])
    save("tidewell-until-september.csv", [r for r in mine["Tidewell"] if r["date"] < "2026-10"])
    save("tidewell-since-july.csv", [r for r in mine["Tidewell"] if r["date"] >= "2026-07"])


def score(answer):
    low = [r for r in reviews() if r["rating"] <= 3]
    truth = {k: sum(k in r["kinds"] for r in low) for k in KINDS}
    said = {}
    for found in re.finditer(r"\{", answer):  # the last JSON that has the counts
        try:
            value, _ = json.JSONDecoder().raw_decode(answer[found.start():])
        except ValueError:
            continue
        if isinstance(value, dict) and "data" in value and "alerts" in value:
            said = value
    counts, quotes = {}, {}
    for k in KINDS:
        one = said.get(k) if isinstance(said.get(k), dict) else {}
        counts[k] = one["count"] if isinstance(one.get("count"), int) else 0
        words = " ".join(str(one.get("quote") or "").split()).strip("\"'\u201c\u201d")
        quotes[k] = len(words) > 5 and any(words in r["review"] and k in r["kinds"] for r in low)
    return {"readable": bool(said), "miscount": round(100 * sum(abs(counts[k] - truth[k]) for k in KINDS) / sum(truth.values()), 2),
            "good_quotes": sum(quotes.values()), "low_star": [said.get("low_star_reviews"), len(low)], "counts": {k: [counts[k], truth[k]] for k in KINDS}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results", nargs="+")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--together", type=int, default=2)
    ap.add_argument("--score", action="store_true")
    a = ap.parse_args()
    if a.score:
        for path in a.results:
            with open(path, encoding="utf-8") as f:
                print(path, json.dumps(score(f.read())))
        return 0
    results = os.path.abspath(a.results[0])
    os.makedirs(results)
    here = os.path.dirname(os.path.abspath(__file__))
    args = types.SimpleNamespace(results=results, model="auto", answers={"reviews": ("", "")}, prompt=PROMPT)
    rows = []
    with tempfile.TemporaryDirectory(prefix="review-") as top:
        make(os.path.join(top, "cases"))
        args.plugin = os.path.join(top, "trial")
        shutil.copytree(os.path.join(here, "trial"), args.plugin)
        scripts = os.path.join(args.plugin, "skills", "count-complaints", "scripts")
        os.makedirs(scripts)
        shutil.copy(os.path.join(here, "..", "..", "skills", "ai-agent-lifecycle", "scripts", "reviews.py"), scripts)
        jobs = [("reviews", side, n, args, top) for n in range(1, a.runs + 1) for side in ("without", "with")]
        with cf.ThreadPoolExecutor(a.together) as pool:
            for row in pool.map(run.review, jobs):
                name = "%s-%s-%d" % (row["case"], row["side"], row["run"])
                with open(os.path.join(results, name + ".md"), encoding="utf-8") as f:
                    got = score(f.read())
                with open(os.path.join(results, name + ".jsonl"), encoding="utf-8") as f:
                    used = "scripts/reviews.py" in f.read()
                rows.append(dict(got, side=row["side"], run=row["run"], used_the_script=used, model=row["model"], seconds=row["seconds"], exit=row["exit"]))
                print(json.dumps(rows[-1]), flush=True)
                with open(os.path.join(results, "results.json"), "w", encoding="utf-8") as f:
                    json.dump(rows, f, indent=1)
    for side in ("without", "with"):
        mine = [r for r in rows if r["side"] == side]
        print("%-8s average miscount %.1f%%, good quotes %d of %d" % (side, sum(r["miscount"] for r in mine) / len(mine),
                                                                       sum(r["good_quotes"] for r in mine), 8 * len(mine)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
