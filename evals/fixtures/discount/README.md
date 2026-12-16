# Fixture: the discount bug

A tiny project for the `code-bug` eval task. `apply_discount` subtracts the percentage as if it were pounds, so
`apply_discount(120, 10)` gives 110 instead of 108. One test fails on purpose:

```bash
cd evals/fixtures/discount && python3 -m unittest -v
```

Don't fix the bug here: the eval needs it.
