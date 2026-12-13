# ShotGate 镜检门

Preflight gates for AI video generation — measure first, prompt second, log every generation.

AI video tools fail in predictable ways: you generate before measuring the reference, your prompt leaves timing and camera stops vague, and you retry the same failing approach with slightly different parameters. ShotGate turns those lessons into three small, dependency-free Python gates that block the work until it is ready.

## The three gates

1. **Measure gate** (`check_measure.py`) — Before replicating or remixing a reference clip, fill in a measurement sheet (aspect, duration, cut points, composition, rhythm, sound, text/brand placement, route choice, boundary call). Empty fields block the start.
2. **Prompt gate** (`check_prompt.py`) — A video prompt must contain per-second shot beats, a camera stop point / final framing, a negative list, locked dialogue (exact line, nothing after), and a "drama sentence" tying camera moves to an emotional event. Missing pieces block generation.
3. **Generation log gate** (`genlog.py`) — Every generation is logged in one line. The same segment failing twice with the same approach class raises an alarm: change the class of approach, not just the parameters.

## Usage

```bash
# 1. Measure gate
python3 check_measure.py measure-sheet-template.md

# 2. Prompt gate
python3 check_prompt.py your-prompt.txt

# 3. Generation log
python3 genlog.py add ledger.md segment-1 image-to-video fail "face drifted"
python3 genlog.py check ledger.md
```

Exit code `0` = gate passed, `1` = blocked, with the missing items printed.

## Why

These gates come from a daily AI-video production pipeline. The rule behind them: prose rules guide judgment, machine rules do the blocking. A checklist you can skip will be skipped; a script that exits non-zero will not.

## Status

Early but in daily use. Issues and pull requests welcome — especially new gate checks that encode a real production failure.

## License

MIT
