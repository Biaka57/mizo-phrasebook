# Help review Chibai

## Review one translation

1. Open [Chibai](https://biaka57.github.io/mizo-phrasebook/) and find a word or phrase you use.
2. Select **Suggest edit** on that card. GitHub opens a draft with the current wording and entry link.
3. Give your suggested spelling or meaning, then a short example of when you would use it. Mention regional usage if relevant. Read the draft before posting it publicly.

No coding is required. To discuss a phrase outside GitHub, choose **Copy link** and share it with a speaker you know. Leave names and private details out of examples.

## Add or correct an entry in a pull request

Fork the repository, make a branch and edit phrases.json. Each entry is an array of two nonempty strings in Mizo, then English. For example, the existing greeting is stored as:

```json
["Chibai", "Hello"]
```

Keep diacritics in the source. Include an example of the intended sense and explain your familiarity with the phrase. Use your own translations or material licensed for redistribution. Avoid copying dictionary entries. If two meanings are both valid, describe the context for each.

## Check your change

Run `python3 -m unittest -v` or `py -m unittest -v`. Then run the server as described in the README. Check the full spelling, a plain keyboard spelling and the English search. Check that the right answer appears in practice mode.

Keep each pull request focused on one change or a related group of entries. Describe what you tested. Automated checks verify formatting and search behavior. A fluent speaker still needs to review the meaning.
