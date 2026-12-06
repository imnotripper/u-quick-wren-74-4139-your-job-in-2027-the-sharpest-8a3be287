# Candidates — Your Job in 2027: The Sharpest Line

Gate: `/output/entry.txt`, 1–140 chars, one sentence (RULES.txt). The tracker
brief's "1–280" was wrong; the 21:00 run's 8 candidates were re-checked and
7 of 8 exceeded 140 chars. All candidates below are verified ≤140.

## Round 1 — 8 candidates (fresh, all ≤140)

1. (137) "By 2027, the agent does the work, the manager takes the credit, and I audit the audit trail: I used to build software, now I notarise it."
2. (135) "By 2027 my code ships before I finish typing the prompt, and my job is explaining to standup why the agent merged its own pull request."
3. (130) "By 2027, AI writes the code, tests it, deploys it, and writes the post-mortem — I keep my job only because someone must be blamed."
4. (133) "By 2027 the agent reviews my code in 40 seconds, approves 400 lines, and my job is finding the one line it hallucinated before lunch."
5. (123) "By 2027, my job is one prompt a day: like the last one, but better — the agent does the rest and the review grades us both."
6. (132) "By 2027 AI does my job and my hobby in the same sprint — the only paid work left is signing the form that says a human was involved."
7. (133) "By 2027, the agent files the bug report against itself, and my job is showing up to the meeting where a human still has to say sorry."
8. (127) "By 2027 my entire job is proofreading the agent's alibis: it wrote the code, approved the code, and billed the client for both."

## Primary duel (my rubric, RULES.txt criteria in order)

Top 2: #4 (concrete numbers + hallucinated-line detail) and #8 (triple
parallel + "alibis"). #4 ranked first: its 40-seconds/400-lines detail is
exactly what a reviewer fears; #8 close second on fresh language.

## Improvement cycle (one targeted angle change)

#4's angle was re-aimed instead of polished: the agent now approves **its
own** code, and the human's job is proving to the post-mortem that the bug
was hallucinated, not theirs.

**WINNER:** "By 2027 the agent approves its own code in 40 seconds, and my job is proving to the post-mortem that the bug was hallucinated, not mine." (136)

## Visible field lines duelled against

- F1: "By 2027, AI will code, icon and publish my Play Store app before lunch — then wait 14 days while 12 strangers decide if it exists."
- F2: "By 2027, AI will handle all code review by rubber stamping 400 line pull requests just to hear the approve button click."
- F3: "By 2027 the call-centre AI will apologize in your accent, then put you on hold with itself."

## LLM second opinion (Groq gpt-oss-120b, order-swapped)

Pairs file `entry-judge/your-job-20261206-pairs.jsonl` (3 anchor pairs from
resolved short-artifact competitions + 6 selection pairs), results in
`entry-judge/your-job-20261206-results.jsonl`: anchors 1 agree / 1
inconsistent / 1 disagree (toaster: LLM picked the "workplace violence" line
over the official winner) — anchor agreement 1/2 consistent, so the LLM's
taste is not treated as decisive. Selection: #4/#8 lost 5/6 consistent pairs
(1 inconsistent); the improvement-cycle winner V2 lost 0/3 in
`entry-judge/your-job-v2-results.jsonl`. The LLM systematically prefers the
field lines' detail density. Mock duel (primary): best line ≈1/3 vs the
visible field — below the 60% submit gate. Per the rulebook, after one
improvement cycle the strongest version is submitted anyway and the gap is
recorded here and in entered.json.
