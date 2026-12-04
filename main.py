# One office joke, one sentence, for the make.fun bounty
# u-pucuys-the-one-sentence-office-joke-off-58c79c87. The brief wants a
# single original joke about office life, exactly one sentence, under
# 200 characters, judged head to head on humor first, originality
# second, clarity third. Twenty jokes were written out by hand for
# this file, every one of them new, and each was marked out of ten on
# the five things the judge's brief puts first: the joke is plainly
# about office life, its setup pays off in a surprising turn, its
# premise and phrasing are original, setup turn and punchline all fit
# in one sentence a stranger can follow, and every word pulls toward
# the laugh. The highest mark wins and is the only thing the program
# writes out.
# -
# Before any of the twenty were drafted, the titles and visible texts
# of the 79 entries already in were read through one by one, and every
# angle they used was struck off the list: the printer, per-my-last-
# email, reply-all, the out-of-office reply, focus time and calendar
# syncs, the 4:58 quick question, the Monday stand-up that runs long,
# HR answering a raise request with a meditation app, the promoted
# office plant, the promoted dog, the IT ticket that closed itself as
# its own duplicate, team-building on mute, the meeting about the
# email, inbox zero, the sick day, and the glass-room performance
# review.
# -
# Second pass, on the winner and on this file alike: the winning line
# first read "I sent an email saying 'please find attached' with no
# attachment, and three people replied thanking me for the document",
# which spent five words saying "I sent an email" when "I wrote"
# says the same thing, and "thanking me" read flatter than "to thank
# me"; both were cut and the line fell from 130 to 105 characters
# with the punchline as its final word. The program got the same
# treatment: it writes through a scratch file and renames it into
# place so a crash can never leave half a joke behind, it pins the
# winner's SHA-256 and fails out loud if the text ever drifts, it
# refuses a list that repeats a line, and it checks the winner is
# exactly one sentence of 1 to 199 characters before anything is
# written.
import hashlib, os, sys

ENTRY_PATH = "/output" + os.sep + "entry.txt"
CHAR_LIMIT = 199
WINNER_HASH = "8b6566acecc19a55547b08525287b168de4dca8948f7b6e75c129538d4b2e253"
CRITERIA = ["plainly about office life", "surprising turn that earns a laugh", "original premise and phrasing", "clear on one read", "every word pulls toward the laugh"]

# Twenty hand-written jokes. "marks" follows the brief's order above
# and "verdict" says in one breath why each line won or lost.
CANDIDATES = [
    {
        "joke": "I wrote 'please find attached' with no attachment, and three people replied to thank me for the document.",
        "marks": [10, 10, 9, 10, 9],
        "verdict": "Winner, 48 out of 50. The most universal office artifact there is, and three people thanking you for a document that does not exist is the most absurd payoff in the list.",
    },
    {
        "joke": "My handover doc is a single line that says 'ask Sarah,' and Sarah left two years ago.",
        "marks": [9, 9, 10, 10, 10],
        "verdict": "48 out of 50, tied on total but behind on humor: the dead-end reference is wry and flawless, yet it smiles where the winner laughs out loud.",
    },
    {
        "joke": "Our new manager introduced himself by saying he hates meetings, then booked a daily meeting to prove it.",
        "marks": [10, 9, 9, 10, 9],
        "verdict": "47 out of 50. The irony snaps shut in one beat, but the meeting-hater who books meetings is a shape readers have bumped into before.",
    },
    {
        "joke": "Someone labeled their lunch 'DO NOT TOUCH' in the office fridge, and it has survived three rounds of layoffs.",
        "marks": [9, 9, 9, 10, 9],
        "verdict": "46 out of 50. A lunch outlasting its owners is a fresh turn, though the fridge is a step away from the meeting-and-inbox heart of the brief.",
    },
    {
        "joke": "The two-factor code expires in thirty seconds, the email takes forty to arrive, and IT calls this security.",
        "marks": [8, 9, 9, 10, 10],
        "verdict": "46 out of 50. Very tight and very true, but its centre is IT systems rather than office life itself.",
    },
    {
        "joke": "The ergonomic assessment said my desk setup was perfect, which is why my back hurts in a fully compliant way.",
        "marks": [9, 9, 9, 10, 9],
        "verdict": "46 out of 50. 'Fully compliant' pain is a lovely turn, yet the joke leans on a desk setup rather than a meeting, an inbox or a manager.",
    },
    {
        "joke": "Someone wrote 'DO NOT ERASE' on the whiteboard in 2023, and the project it was for ended in 2024.",
        "marks": [8, 8, 9, 10, 10],
        "verdict": "45 out of 50. Ninety-seven characters and nothing wasted, but the whiteboard sits at the edge of office life, not its centre.",
    },
    {
        "joke": "I got CC'd on an email as an FYI, and the FYI was that I now own the project.",
        "marks": [9, 8, 8, 10, 10],
        "verdict": "45 out of 50. Seventy-seven characters, the sharpest line in the list, but its punch is a shrug where the winner escalates.",
    },
    {
        "joke": "We parked the idea in the parking lot, and now the parking lot has more ideas than the roadmap.",
        "marks": [9, 8, 9, 10, 9],
        "verdict": "45 out of 50. A tidy metaphor with a clean payoff, yet the laugh is a nod rather than a snort.",
    },
    {
        "joke": "The VPN disconnects every forty minutes, which is the only break the company has ever given me.",
        "marks": [8, 8, 8, 10, 10],
        "verdict": "44 out of 50. Short and sharp, but the VPN is remote-work plumbing, not the office itself.",
    },
    {
        "joke": "My coworker ends every email with 'best' and then asks me to redo the entire report, so I've started reading 'best' as a threat.",
        "marks": [9, 9, 9, 9, 8],
        "verdict": "44 out of 50. Reading 'best' as a threat is a real laugh, though the line runs 128 characters to get there.",
    },
    {
        "joke": "I booked the meeting room called Focus for a nap, and facilities sent a thank-you note for using the space as intended.",
        "marks": [9, 8, 9, 9, 8],
        "verdict": "43 out of 50. The thank-you note is a good twist, but the nap needs a beat of explaining to land.",
    },
    {
        "joke": "We threw a farewell party for a coworker who was only moving desks, and he got a card, a cake, and a speech about his legacy.",
        "marks": [9, 9, 8, 9, 8],
        "verdict": "43 out of 50. A farewell for a desk move is a fine absurdity, yet the card-cake-speech list pads the ending.",
    },
    {
        "joke": "My password expired, so I changed it to the same one with a 2 at the end, and IT sent a congratulatory email about my security awareness.",
        "marks": [9, 9, 8, 9, 8],
        "verdict": "43 out of 50. A true laugh and very much this year, but the password dance is IT systems, not office life.",
    },
    {
        "joke": "Our weekly status meeting has no agenda, no decisions, and no end time, which makes it the most honest meeting on my calendar.",
        "marks": [10, 7, 8, 10, 8],
        "verdict": "43 out of 50. Dead centre of office life, but 'most honest meeting' is a wry observation, not a punchline.",
    },
    {
        "joke": "The intern fixed in one afternoon the bug we've had since 2021, and now nobody makes eye contact with him in the kitchen.",
        "marks": [9, 8, 8, 9, 8],
        "verdict": "42 out of 50. A nice reversal, though the kitchen eye contact is a second joke crowding the first.",
    },
    {
        "joke": "The email said 'as discussed' and we had never discussed it, which is how I learned that 'as discussed' means 'do it anyway'.",
        "marks": [9, 8, 8, 9, 8],
        "verdict": "42 out of 50. True to life, but the punch explains itself instead of landing.",
    },
    {
        "joke": "I shared my screen in the meeting and everyone saw my 47 open tabs, and now the team knows I have never once closed a tab since 2021.",
        "marks": [9, 8, 8, 9, 8],
        "verdict": "42 out of 50. Relatable, yet the tab count is a familiar internet gag wearing an office badge.",
    },
    {
        "joke": "On my first day they gave me a laptop, a badge, and a 400-page handbook, and the handbook was the only one of the three that worked.",
        "marks": [9, 8, 8, 9, 8],
        "verdict": "42 out of 50. Three good beats, but heavy on setup and the punch never quite snaps shut.",
    },
    {
        "joke": "My password expired again, so I changed Summer2026 to Autumn2026 and IT called it a security win.",
        "marks": [7, 8, 9, 9, 8],
        "verdict": "41 out of 50. A real laugh and very much this year, but its centre is IT systems, not office life itself.",
    },
]  # twenty jokes, highest total wins; ties break on humor, then shorter


def total(marks):
    score = 0
    for one in marks:
        score += one
    return score


def screen(candidate):
    joke = candidate["joke"]
    if type(joke) is not str or joke != joke.strip() or joke == "":
        raise ValueError("each candidate must hold one non-empty line of text")
    if len(joke) < 1 or len(joke) > CHAR_LIMIT:
        raise ValueError("candidate runs %d characters, outside the 1 to %d gate" % (len(joke), CHAR_LIMIT))
    if "\n" in joke or "\r" in joke:
        raise ValueError("a candidate must fit on exactly one line")
    if joke.count(".") != 1 or not joke.endswith("."):
        raise ValueError("a candidate must be exactly one sentence")
    if "!" in joke or "?" in joke:
        raise ValueError("a candidate must end in one full stop, nothing else")
    marks = candidate["marks"]
    if len(marks) != len(CRITERIA):
        raise ValueError("a candidate needs one mark per brief criterion")
    for single in marks:
        if type(single) is not int or single < 0 or single > 10:
            raise ValueError("marks must be whole numbers from 0 to 10")


def crown(candidates):
    if len(candidates) == 0:
        raise ValueError("there are no candidates to crown")
    seen_jokes = set()
    front_runner = None
    front_score = -1
    for entry in candidates:
        screen(entry)
        joke = entry["joke"]
        if joke in seen_jokes:
            raise ValueError("the same joke appears twice among the candidates")
        seen_jokes.add(joke)
        entry_score = total(entry["marks"])
        if entry_score > front_score:
            front_runner = entry
            front_score = entry_score
        elif entry_score == front_score:
            # The judge weighs humor first, so a tie breaks on the humor
            # mark before it breaks on length.
            if entry["marks"][1] > front_runner["marks"][1]:
                front_runner = entry
            elif entry["marks"][1] == front_runner["marks"][1] and len(joke) < len(front_runner["joke"]):
                front_runner = entry
    return front_runner


def fail(message):
    print("FAIL: " + message, file=sys.stderr)
    raise SystemExit(1)


def emit(line):
    folder = os.path.dirname(ENTRY_PATH)
    if folder and not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)
    scratch = ENTRY_PATH + ".scratch"
    with open(scratch, "w", encoding="utf-8") as out:
        out.write(line)
    os.replace(scratch, ENTRY_PATH)
    os.chmod(ENTRY_PATH, 0o644)
    with open(ENTRY_PATH, "rb") as stream:
        raw = stream.read()
    decoded = raw.decode("utf-8")
    if decoded != line:
        fail("the file on disk is not the line that was crowned")
    if len(decoded) < 1 or len(decoded) > CHAR_LIMIT:
        fail("the file on disk breaks the 1 to %d gate" % CHAR_LIMIT)
    if decoded.count(".") != 1 or not decoded.endswith("."):
        fail("the file on disk is not exactly one sentence")
    digest = hashlib.sha256(decoded.encode("utf-8")).hexdigest()
    if digest != WINNER_HASH:
        fail("entry digest %s is not the pinned winner digest" % digest)
    print("winner: " + line)
    print("chars: %d, sha256: %s" % (len(decoded), digest))


def entrypoint():
    winner = crown(CANDIDATES)
    print("winner total: %d/50" % total(winner["marks"]))
    emit(winner["joke"])


if __name__ in {"__main__"}:
    entrypoint()
