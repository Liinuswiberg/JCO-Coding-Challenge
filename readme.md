# Hand-Coded Weekly: A No-AI Coding Challenge

## Overview

Hand-Coded Weekly is one coding puzzle per week, solved in about 90 minutes with no AI assistance, to keep our fundamentals sharp and make it fun.

Most of our daily code now involves AI tools, and that is fine. But the skills that make us good reviewers of AI output (reading code closely, spotting edge cases, debugging by reasoning) only stay sharp when we use them. This is the gym day for those skills. It happens on your own time and is completely optional: join when you feel like it, and skip any week without explanation.

- **Audience:** upper junior to lower senior. Each puzzle is solvable by one person in 60 to 120 minutes.
- **Language:** your choice, every week. Switching languages is encouraged.
- **Length:** 12 weeks, one quarter, then a retro.
- **Spirit:** not a test, not a performance review, no public ranking. Struggling in public is the point.

## The rules

You write every line yourself, and nothing you use may generate code or answers for you. The whole thing runs on the honor system.

### Allowed

- Your normal editor, with syntax highlighting, formatting, linting and classic language-server completion
- A debugger, a REPL, a test runner, print statements
- Official language and standard library documentation, man pages, MDN
- Your own notes, cheat sheets and old code
- A search engine for reference material (“how does strftime pad the day”), not for the puzzle itself
- Pen, paper and whiteboard. Sketching first is encouraged.

### Not allowed

- Chat assistants, agent modes, AI inline completion (Copilot-style tab suggestions) or AI code review
- AI-generated summaries of any kind, including those in search results.
- Searching for the challenge by name, or reading other people’s solutions before you submit
- Third-party libraries, unless the brief says so. Standard library only.
- Copying a full algorithm from a tutorial. Reading about a concept is fine; transcribing an implementation is not.

### Ground rules

- **Timebox.** The time limit is optional but recommended: aim to stop at 90 minutes of focused work, even if you are not done. A partial solution with notes on where you got stuck is a valid submission.
- **Solo by default.** Pair with a colleague only on weeks the host calls a pairing round.
- **Tests are yours.** Each brief gives examples. Write more before you trust your code.
- **Be honest about the line.** If you slip and ask an AI tool something, note it in your submission and keep going. Nobody is policed here.
- **No spoilers.** Keep your approach out of public channels until Friday’s show and tell.

## How a week runs

The host posts the brief on Monday, everyone solves it whenever they like, and the team compares notes on Friday.

- **Monday:** Host posts the brief and the public examples in the team channel.
- **Tuesday to Thursday:** Solve it in one 60 to 90 minute sitting. Pick the slot yourself.
- **Thursday, end of day:** Post your submission (template below) in a thread, link to code in a repo or gist. No peeking at others’ code before this.
- **Friday, 30 minutes:** Show and tell. Three volunteers walk through their approach, then open discussion.

### Submission template

```text
Language:
Time spent:
Status: done / mostly done / got stuck
Approach in one sentence:
The bug that cost me the most time:
Something I had to look up in the docs:
Would I do it differently next time?
```

### Friday format

1. Host reveals a handful of hidden test cases (5 minutes). Run them live against volunteers’ code.
2. Each volunteer shows their approach in 5 minutes: the idea, one decision they would defend, one thing they would change.
3. Everyone else shares the dumbest bug they hit. This is the most useful part of the session.
4. Host tags the next week’s brief.

## Recognition without ranking

Skip points and leaderboards, which turn a learning habit into a contest. Hand out light badges on Friday instead, and give each one to a different person where possible:

- **Clean Hands:** most readable solution
- **Tested:** best test cases, including the ones that found a bug
- **Fewest Lines:** shortest correct solution
- **Plot Twist:** most unexpected approach
- **Brave Soul:** submitted a partial solution with the best write-up of where it went wrong

## The host role

Rotate the host weekly. The host posts the brief, writes the hidden tests, runs Friday’s session, and does not need to submit a solution that week.
