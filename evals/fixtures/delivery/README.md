# Fixture: the delivery threshold bug

A tiny project for the held-out `ho-code-delivery` eval task. Delivery should be free from 50, but
`delivery_charge` uses `>` instead of `>=`, so a basket of exactly 50 still pays 4.95. One test fails on purpose:

```bash
cd evals/fixtures/delivery && python3 -m unittest -v
```

Don't fix the bug here: the eval needs it.
