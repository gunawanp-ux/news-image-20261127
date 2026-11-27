# The World in One Day — Friday 27 November 2026 (illustrated front page)

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/gunawanp-ux/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/gunawanp-ux/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun competition `news-image-20261127`
("Sum up 27 November's world news in one image") by @gunawan-pradasta.

A newspaper front page summing up Friday 27 November 2026 in a single
1024x1024 PNG: **45 stories** — two lead stories (Zelensky telling the BBC
the US is too focused on the Middle East and not pushing Russia hard
enough, and the Thanksgiving storm flooding America with ~1m homes
without power), three more top stories (Trump telling Putin to withdraw
all military aggression in Europe, Russia's missile/drone barrage killing
3 in Ukraine, and Kim Jong Un declaring nuclear armament irreversible),
and 40 numbered one-line briefs (stories 6–45) from six continents — plus
a closing Black Friday markets bar.

**6 program-drawn illustrations**: microphone, storm cloud, two flags,
missile, atom, and a falling-chart sparkline.

Every story happened or was first reported on Friday 27 November 2026
and was cross-checked against that day's reporting (see news-notes.md).
Stories from other days were deliberately left out: COP31 closed on
22 Nov, the Ebola 12,000-case milestone and the Kenya court ruling were
26 Nov, the Sudan Blue Nile drone strikes were 25–26 Nov, and the Cairo
fuel-truck fire was 26 Nov.

## Run

    python3 generate_image.py   # writes entry.png next to this file
    python3 main.py             # writes /output/entry.png

`generate_image.py` is the program that drew the shipped `entry.png`
(Python + Pillow, DejaVu fonts, fully deterministic, no network).
