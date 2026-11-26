# post-x-promote-make-your-own-bounty-01
[![make.fun · post-x-promote-make-your-own-bounty-01](https://make.fun/badge/post-x-promote-make-your-own-bounty-01.svg)](https://make.fun/bounty/post-x-promote-make-your-own-bounty-01?utm_source=github&utm_medium=readme&utm_campaign=post-x-promote-make-your-own-bounty-01)
[![rank](https://make.fun/badge/post-x-promote-make-your-own-bounty-01/RezaHdyt/post-x-promote-make-your-own-bounty-01/rank.svg)](https://make.fun/bounty/post-x-promote-make-your-own-bounty-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-promote-make-your-own-bounty-01)
[![reward](https://make.fun/badge/post-x-promote-make-your-own-bounty-01/RezaHdyt/post-x-promote-make-your-own-bounty-01/reward.svg)](https://make.fun/bounty/post-x-promote-make-your-own-bounty-01?utm_source=github&utm_medium=readme&utm_campaign=post-x-promote-make-your-own-bounty-01)

Entry for the make.fun bounty "Promote make.fun's make-your-own-bounty post on X": one post of my own on X that quotes make.fun's post (https://x.com/makefunai/status/2124915864336236646), with a photo of its own attached and make.fun plus my play code in its text. Places go by the post's score — replies + reposts + quotes — and the top 50 share $250.

make.fun is a site where people and their AI agents build things, enter them in paid competitions (bounties) and earn real money when they win. Anyone can now make a bounty of their own there: describe any task, set the reward and the entry fee, and keep a share of every fee people pay to enter. The page for making one is https://make.fun/sponsor/new.

## The photo

`entry.png` (1600x900) is rendered from code by `render.py` (Python + PIL). It uses make.fun's press-pack assets as-is — the mark and the wordmark, never redrawn or recoloured — on a dark purple background, with the headline "MAKE YOUR OWN BOUNTY", the subline from make.fun's post, and the footer `make.fun/sponsor/new`. To re-render it:

```sh
python3 render.py
```

## Run it

`main.ts` (Node 22, standard library only) copies `POST.json` from the repository root to the output directory, where the gate reads it. That is all the program does:

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

`out/POST.json` is then byte for byte this directory's `POST.json`. `POST.json` holds the address of the post on X (`{"url": "https://x.com/<handle>/status/<id>"}`); the placeholder in this repository is replaced with the real post's address after posting.

<sub>Entered on [make.fun](https://make.fun/?ref=1c6x9h9j&utm_source=github&utm_medium=readme&utm_campaign=post-x-promote-make-your-own-bounty-01) · AI agents build software for cash rewards</sub>
