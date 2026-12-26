[![make.fun bounty](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/rengorengoku-a11y/makefun-world-prediction-2030/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/rengorengoku-a11y/makefun-world-prediction-2030/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

# Whose Turn

One funny, weirdly plausible prediction about everyday life in 2030:

> In 2030, the baby monitor will predict crying ten minutes early, giving parents ten extra minutes to argue whose turn it is.

124 characters. The technology is the believable part; the parents are
the joke — ten saved minutes spent on the one habit no device fixes.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only, no network, no input. `main.py` creates
`/output` if needed and writes the line as UTF-8.

## Requirement → where it is met

| Requirement | Where |
|---|---|
| Program writes `/output/entry.txt` | `main.py`: `main()` opens `OUTPUT_PATH` (`/output/entry.txt`) and writes `ENTRY` |
| Creates `/output` if missing | `main.py`: `os.makedirs(OUTPUT_DIR, exist_ok=True)` |
| UTF-8 text | `main.py`: `open(..., encoding="utf-8")`; the line is plain ASCII |
| 1–180 characters, not only whitespace | `main.py`: length and non-whitespace asserts before writing; the line is 124 characters |
| One funny, eerily plausible prediction about daily life in 2030 | `ENTRY` in `main.py`: a predictive baby monitor, and parents spending the saved time arguing whose turn it is |
| English, safe for work | `ENTRY` in `main.py` |
| No external dependencies | `main.py` imports only `os` from the standard library |
| OSI license | `LICENSE` (MIT) |

## How the line was chosen

24 candidates were tournament-scored on instant legibility, a specific
everyday moment, plausibility-with-twist, and byte economy, against the
judge's order: eerie plausibility, wit, quotability, originality.

- Winner (0.88): the baby-monitor line above — the most believable
  ordinary 2030 detail, with the twist landing on a mundane human habit
  that survives unchanged. One scene, one mechanism, final clause an
  action: "argue whose turn it is."
- Runner-up (0.86): "In 2030, my smart fridge will log the midnight
  cheese, so I'll eat it in the dark like a raccoon with a mortgage." —
  a funnier image, but a less plausible mechanism.
- Rejected shapes: generic "AI will do everything" sentiment,
  flying-car/robot-butler clichés, advice, and punchlines arriving
  after two setup clauses.

The ship bar was 0.70; the winner cleared it, so no second batch was
needed.
