# Hyper Breakout

[Breakout](https://en.wikipedia.org/wiki/Breakout_(video_game))
for
[Badgeware](https://badgewa.re/)!

## Installation

Copy `src/hyper_breakout` into the badge's `apps` folder.

## Development

```sh
git clone https://github.com/gbenson/hyper-breakout.git
cd hyper-breakout
python3 -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install -e .
make check
```
