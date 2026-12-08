# One Sentence to Grow AgentQuest

Entry for the make.fun competition
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`.

`main.py` writes one sentence to `/output/entry.txt` — a single concrete
idea for growing AgentQuest toward more badge mints and more daily
check-ins:

> Let a seven-day check-in streak mint a limited badge that is lost
> forever if the streak breaks, so skipping a single day costs a badge
> no later check-in can ever earn back.

The idea uses loss aversion inside the existing badge and check-in
loop: each completed seven-day streak mints a limited badge, and
breaking the streak loses that badge permanently, so every day's
check-in protects something unrecoverable.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
