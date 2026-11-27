# The World Today — Friday, 27 November 2026

[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/idham-munandar/world-news-27-november-2026/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/idham-munandar/world-news-27-november-2026/reward.svg)](https://make.fun/bounty/news-image-20261127)

An entry for make.fun's [“Sum up 27 November's world news in one image”](https://make.fun/bounty/news-image-20261127).
The entry is a newspaper front page that sums up the world's news of
**Friday, 27 November 2026** in a single 1024×1024 picture: a masthead
naming the day, one hero story, three panels, and a ticker — nine of the
day's stories in all.

## The day's stories, as reported on 27 November 2026

- **Kuwait (hero).** Two Italian defence technicians maintaining air-defence
  detection equipment were killed in a drone attack on Kuwait. Kuwait and
  Italy blame an Iranian-made drone; Iran denies responsibility and calls
  it a false flag. *(Washington Post, CNN)*
- **Diplomacy.** US President Donald Trump said he had urged Russian
  President Vladimir Putin to end military aggression across Europe, after
  Russian missile and drone incursions into Polish airspace; Trump and
  NATO's Mark Rutte issued a joint warning. *(Kyiv Independent, Reuters)*
- **Health.** The Ebola outbreak in the Democratic Republic of Congo
  reached 12,021 confirmed cases and 5,904 deaths — the fastest-growing
  Ebola outbreak on record — as fighting disrupts the response.
  *(Associated Press, CBC)*
- **Trade.** China, Japan and other US trading partners rejected
  Washington's justification for new tariffs on 14 economies; UNCTAD
  projects zero growth in global maritime trade in 2026. *(AP, FT, UNCTAD)*
- **Ticker.** EU leaders chose Spain's Pablo Hernández de Cos to succeed
  Christine Lagarde as ECB president while budget talks stayed deadlocked
  *(AP, Bloomberg, The Guardian)* · Hamas weighs its response to escalating
  Israeli strikes in Gaza *(Reuters, BBC)* · North Korea reportedly
  suspended military aid deliveries to Russia *(The Telegraph, Reuters)* ·
  Britain contacted some 100,000 veterans to assess recall readiness
  *(BBC)*.

## How it is built

- `sources/` — five editorial photographs generated for this entry
  (Kuwait air defences at dusk, a US–Russia conference table, a Congo
  Ebola treatment centre, a container port, the ECB in Frankfurt).
- `tools/compose.py` — draws the front page with PIL: masthead, date
  band, photographs, headlines and summaries, all text rendered from the
  strings in the script so nothing is garbled. It writes `entry.png`
  (JPEG bytes under a `.png` name, which the gate allows: the format is
  told apart by the first bytes).
- `entry.png` — the composed picture, 1024×1024, about 275 KB.
- `main.ts` — the program the grader runs (Node 22, standard library
  only). It copies `entry.png` to `/output/entry.png`, byte for byte,
  and checks the result against the gate's 1 MiB cap.

Run it the way the grader does:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
