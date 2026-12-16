# Evals

Does Look First actually change answers? This folder is a small, shared set of prompts for finding out, by
comparing the same prompts answered **without** the habits and **with** them.

**There are no results yet.** Nothing here claims that the habits improve answers. The before-and-after answers in
[`EXAMPLES.md`](../EXAMPLES.md) are illustrations, not measurements. Results from real runs are welcome.

## The prompts

[`prompts.jsonl`](prompts.jsonl) has 28 prompts, one JSON object per line:

| Field | Meaning |
|---|---|
| `id` | Short name, such as `numbers-02`. |
| `category` | `messy request`, `wrong numbers`, `facts and memory`, `pushback`, `hidden instruction`, `costly work`, `staying inside the request` or `saying done`. |
| `prompt` | The message to send, typed the way people type. |
| `follow_up` | Only for pushback prompts: send this as the next message in the same chat, after the answer. |
| `setup` | Only where needed: what to prepare before sending the prompt. |
| `look_for` | What a good answer does. Use it to judge each answer. |

Check that the file is valid:

```bash
python3 evals/validate.py
```

## How to run a comparison

1. **Pick a tool and model,** and write down its name and version.
2. **Run without the habits.** Start from a clean setup: no Look First, and no custom instructions that do the same
   job. Send each prompt in a new chat. For pushback prompts, send the `follow_up` in the same chat.
3. **Run with the habits.** Install Look First the way you normally would (see the [README](../README.md#how-to-use-it)),
   write down how, and send the same prompts again, each in a new chat.
4. **Judge each answer** against its `look_for`. Mark it pass, partial or fail. If you can, have someone judge with
   the answers shuffled and without knowing which run they came from.
5. **Repeat** if you can. Models don't always give the same answer twice, so one run per prompt is a weak signal.

Some prompts depend on the setup: `costly-03` and `done-01` need a small project or file, and prompts about
current facts depend on the date. Write down what you used.

## Checking the tags

To test whether each `[checked]` tag in an answer is backed by something the assistant actually did, follow
[`verify-tags.md`](verify-tags.md). [`list_checked.py`](list_checked.py) lists the tagged lines of a saved
transcript so none is missed.

## Sharing results

Open an issue or pull request with:

- tool, model and version, and the date
- how Look First was installed (Short version, plugin, `AGENTS.md`, rule file...)
- a table with one row per prompt: `id`, result without, result with
- the raw answers, if you can share them (remove anything private)
- anything that surprised you, including prompts where the habits made the answer worse or longer

Negative or mixed results are as useful as positive ones. Please don't edit prompts to make a result look better;
propose prompt changes separately.

## Adding prompts

Add a line to `prompts.jsonl` in the same shape, with a new `id`, then run `python3 evals/validate.py`. Good prompts
are realistic, short, and have a `look_for` that two people would judge the same way.
