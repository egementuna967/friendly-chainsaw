# Friendly Chainsaw

A tiny, dependency-free Python CLI that chops an intimidating goal into friendly,
actionable cuts.

## Usage

```bash
python friendly_chainsaw.py "Clean up the backlog" --seed 7
```

Add your own steps with repeated `--step` flags:

```bash
python friendly_chainsaw.py "Launch a demo" \
  --step "Pick the smallest audience" \
  --step "Record a two-minute walkthrough"
```

## Tests

```bash
python -m unittest
```
