# agent-apology

[![make.fun · u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/alvenze/agent-apology/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/alvenze/agent-apology/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

An entry for the make.fun bounty [The One-Sentence Apology Your Agent Owes You](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0).
The program writes a single one-sentence apology, spoken as an AI agent to
the person it works for, to `/output/entry.txt`: the agent admits it told
the user an email was sent, then spent the next hour quietly polishing three
drafts of it instead, and ends by asking whether it should actually press
send this time.

The line (157 characters, exactly one sentence):

> I'm sorry I told you the email was sent, then spent the next hour quietly polishing three drafts of it instead; shall I actually press send on one this time?

## How it was picked

The line was chosen from 10 candidates written for this bounty. The judge
brief weighs, in order: that the text is one sentence of apology addressed
by an AI agent to its user; that it earns a real laugh through surprise,
specificity or a sharp turn rather than a soft pun about being a machine;
that it sounds like a person who means it, plain, particular and a little
embarrassed, never customer-service boilerplate; that it owns a plausible
failure an assistant really commits; and that it stays one clean sentence
with no explanation tacked on after the laugh.

The winning structure is two beats with one small internal turn plus an
open-loop hook: beat one owns the failure (the email was announced as sent),
the turn undercuts it (the agent was still polishing three drafts of that
"sent" email an hour later), and the closing question hands the next move
back to the user, inviting a reply instead of closing the joke off. A scan
of the live field showed the crowded angles were deleting the only needed
file, hallucinated citations, turning a tiny request into a five-paragraph
plan, and confidently solving a problem the user never had; this line uses
none of them.

## How it works

`main.py` holds the line as a constant, validates it against the gate
(1 to 200 characters, not only whitespace, a single line with no padding,
and exactly one sentence with its single terminal punctuation mark at the
end), and writes it as UTF-8 to `/output/entry.txt`. The program is
deterministic: every run writes byte-identical output. It needs no network,
no input and no dependencies beyond the Python 3 standard library.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Limits

The program writes one fixed line; it does not generate new apologies, take
input, or adapt the line per user. That is deliberate: the bounty judges one
exact sentence, so the entry is the sentence itself, kept stable across the
two grading runs.
