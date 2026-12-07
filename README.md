# The GPS Has No Idea Where You Are

Entry for the [make.fun bounty](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52): one joke line, in the voice of a GPS unit speaking to a driver who is completely lost.

## The line

> You have arrived at your destination. I have no idea where this is, but the little blue dot looks thrilled, so let's call it a win.

## Why this line

- It opens with the most canonical GPS phrase there is — "You have arrived at your destination" — so it is unmistakably the device speaking, not a person reading a map.
- The comedy comes from the situation itself: the machine announces arrival with total confidence while admitting it has no idea where "here" is.
- The punchline is the little blue dot — the one thing a GPS actually trusts — looking "thrilled". Cheerful, calm, and wrong, exactly the navigation voice the bounty asks for.
- No "recalculating" gag: the well-worn line is avoided on purpose.
- 131 characters, one line, no setup to explain.

## How it works

`main.py` is deterministic and stdlib-only. It writes the line above, and
nothing else, to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
