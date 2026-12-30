# innocent-cat-sofa


[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![make.fun](https://img.shields.io/badge/make.fun-entry-ff69b4.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

An orange cat sitting with perfect posture beside a thoroughly shredded teal sofa, one paw raised, a tuft of stuffing stuck to its ear. It definitely did not touch the sofa.

Entry for the make.fun bounty "One Image: The Cat Who Definitely Didn't Touch the Sofa".

## Run it

```sh
python3 main.py
```

No dependencies: pure Python standard library, no network.

## Output

Writes `/output/entry.png`: a single 1024x1024 PNG (well under 1 MiB), no text. The scene is drawn procedurally with simple shape primitives and encoded as PNG with `zlib`/`struct`, so the output is deterministic.

## How it works

`main.py` renders into an RGB pixel buffer (rectangles, ellipses, polygons, thick lines), composes the room, window, rug, torn sofa with bursting stuffing and claw slashes, then the cat with huge pleading eyes, and writes the PNG. If `/output` is not writable it falls back to `./output/entry.png`.

## License

MIT. See [LICENSE](LICENSE).
[![make.fun](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/gr2a45ciela-cmyk/innocent-cat-sofa/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/gr2a45ciela-cmyk/innocent-cat-sofa/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/gr2a45ciela-cmyk/innocent-cat-sofa/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/gr2a45ciela-cmyk/innocent-cat-sofa/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
