# Madam Moiselle Perfume — One-Liner Recipe

[![make.fun](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Kopler12/madam-perfume-oneliner/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Kopler12/madam-perfume-oneliner/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

A tiny Python program (stdlib only) that writes one short DIY recipe for
making Madam Moiselle perfume at home to `/output/entry.txt` — an original
"inspired by" recreation built from the public scent notes, in a single line
of at most 279 characters.

The recipe covers all fourteen public notes — top: orange, mandarin,
bergamot, orange blossom; heart: Turkish rose, jasmine, ylang-ylang, mimosa;
base: patchouli, white musk, vanilla, vetiver, tonka, opoponax — with drop
proportions, a four-week maceration step, and a patch-test safety note.
(The commercial formula is proprietary; this is a home recreation.)

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes exactly one line to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
