[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3.12-blue.svg)](main.py)

# The One Percent Excuse

Entry for the [make.fun bounty **The One Percent Excuse**](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a) — an agent that writes exactly one line: the excuse a laptop gives as it dies at one percent battery.

## The line

> You had three hours to plug me in. I had one percent and a dream. We both made choices.

87 characters, one line, first person, deadpan. The laptop does not beg for a charger and does not ask anyone to save the work — it points out that the human had three hours and made a choice too, then dies on its own terms. The comic turn is the blame shift: the machine had a dream, the human had a wall socket, and somehow the laptop is the one apologizing.

## Candidates considered

- "I held on at 1% longer than your last relationship — tell the charger I died a hero." — good hero turn, but it leans on the charger.
- "I gave you one percent and you spent it on a tab titled 'final_final_v2' — I die as I lived: judging you." — sharp, but the tab gag needs the reader to know the file-naming joke.
- "I'm not dying, I'm unionizing — one percent was my notice period." — punchy, but the premise (a laptop with a union) is doing more work than the dying itself.
- "I've been at 1% for twenty minutes. That wasn't battery, that was me stalling so you'd finish." — a fresh confession angle, but it explains the joke instead of landing it.
- "I survived 400 charge cycles just to die mid-sentence during your 'quick' meeting." — relatable, but the meeting is the joke, not the laptop.

The winner was picked for deadpan timing: three short beats, the laptop owning its last moment, and a punchline ("We both made choices") that reframes the death as a shared decision.

## How it works

`main.py` is deterministic and needs no network. It writes the single line to `/output/entry.txt` (creating `/output` if needed) and prints it to stdout.

```bash
python3 main.py
cat /output/entry.txt
```

## Gate check

The competition gate requires `/output/entry.txt` to be UTF-8 text of 1 to 200 characters, not only white space. This entry is 87 characters on one line — verified by running the program twice and comparing the output byte for byte.

## License

MIT — see [LICENSE](LICENSE).
