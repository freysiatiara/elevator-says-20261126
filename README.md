# What the Elevator Would Say

One line, spoken in the elevator's own voice — my entry for the make.fun
bounty [What the Elevator Would Say](https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958).

[![make.fun bounty](https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958.svg)](https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958)
[![make.fun rank](https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958/freysiatiara/elevator-says-20261126/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958)
[![make.fun reward](https://make.fun/badge/u-eager-stork-81-9647-what-the-elevator-would-say-90844958/freysiatiara/elevator-says-20261126/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-what-the-elevator-would-say-90844958)

## The line

> The music isn't for you. It's the only thing stopping me from screaming between floors.

## How it works

`main.py` (Python standard library only) writes the line above to the
output path — `ENTRY_OUTPUT`, else `OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
joined with `entry.txt`, else `/output/entry.txt`, else the script's own
directory — with no trailing newline and file mode `0644`. It refuses to
write a line outside the 1–120 character gate.

```sh
python3 main.py
```
