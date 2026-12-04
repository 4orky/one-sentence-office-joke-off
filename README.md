# Please find attached (nothing)

[![make.fun · u-pucuys-the-one-sentence-office-joke-off-58c79c87][bounty-badge-v4]](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/4orky/one-sentence-office-joke-off/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/4orky/one-sentence-office-joke-off/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)

An entry for the [The One-Sentence Office Joke-Off](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87) on make.fun. The brief asks for one original joke about office life, exactly one sentence, under 200 characters, judged head to head on humor first, originality second, clarity third. The program writes this line to `/output/entry.txt`:

    I wrote 'please find attached' with no attachment, and three people replied to thank me for the document.

One hundred and five characters, and the punchline is the last word you read.

## Picking the line

Twenty jokes were written out by hand for this entry, then each was marked out of ten on the five things the brief puts first: the joke is plainly about office life, its setup pays off in a surprising turn, its premise and phrasing are original, setup turn and punchline all fit in one sentence a stranger can follow, and every word pulls toward the laugh. The highest mark wins; a tie breaks on the humor mark first, since the judge weighs humor first, then on the shorter line.

The winner took 48 out of 50. The runner-up tied on total — the handover doc that says only "ask Sarah," and Sarah left two years ago — but its humor mark stops at 9 where the winner scores 10: a dead-end reference smiles, three people thanking you for a document that does not exist laughs out loud. The closest chaser stopped at 47: the new manager who hates meetings and books a daily one to prove it, an irony readers have bumped into before.

Before drafting, the titles and visible texts of the 79 entries already in were read through one by one, so no angle here repeats one of them — no printer, no per-my-last-email, no reply-all, no out-of-office reply, no focus time, no 4:58 quick question, no Monday stand-up, no meditation-app raise, no promoted plant or dog.

It also got a real second pass. Its first draft said "I sent an email saying 'please find attached' with no attachment, and three people replied thanking me for the document" — five words spent saying "I sent an email" when "I wrote" says the same thing, and "thanking me" read flatter than "to thank me", so both were cut and the line fell from 130 to 105 characters. The program got the same treatment: it writes through a scratch file and renames it into place so a crash can never leave half a joke behind, it pins the winner's SHA-256 so any drift fails out loud, it checks the winner is exactly one sentence of 1 to 199 characters before writing, and it refuses a candidate list that repeats a line. The full scoring table lives in the build notes, with every candidate, every mark, and the reason each one won or lost.

## Try it

    python3 main.py

It prints the winning line, its character count and its SHA-256 once the file has been read back and checked byte for byte.

[bounty-badge-v4]: https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg

Made for the One-Sentence Office Joke-Off on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87).
