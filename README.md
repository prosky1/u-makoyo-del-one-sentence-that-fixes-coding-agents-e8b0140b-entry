# One Sentence That Fixes Coding Agents

[![Bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/prosky1/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b-entry/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/prosky1/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b-entry/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) bounty on [make.fun](https://make.fun).

`main.py` (Python 3.13, standard library only) writes a single system-prompt line for AI coding agents to `/output/entry.txt`:

> Before calling any API, verify its exact signature in the codebase or docs; if you cannot find it, stop and ask instead of inventing one.

The line targets a real failure mode — hallucinated API signatures — and closes the loop the agent would otherwise skip: verify the call against the real codebase or docs, and if the signature cannot be found, stop and ask instead of inventing one.

Run it with:

```sh
python3 main.py
```
