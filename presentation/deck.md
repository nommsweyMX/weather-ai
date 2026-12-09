---
marp: true
title: Forecasting the storm
description: AI weather forecasting, the 2026 eastern Pacific hurricanes, and the platform behind it
paginate: true
size: 16:9
style: |
  @import url('https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500;700;900&family=Red+Hat+Text:wght@400;500;700&family=Red+Hat+Mono&display=swap');
  section { font-family: 'Red Hat Text', Helvetica, Arial, sans-serif; font-size: 22px; color: #151515; background: #fff; padding: 48px 64px; }
  h1, h2, h3 { font-family: 'Red Hat Display', Helvetica, Arial, sans-serif; color: #151515; letter-spacing: -0.01em; }
  h1 { font-size: 52px; } h2 { font-size: 34px; border-bottom: 4px solid #EE0000; padding-bottom: 8px; }
  strong { color: #151515; } a { color: #0066CC; }
  code, pre { font-family: 'Red Hat Mono', monospace; } pre { background: #151515; color: #E0E0E0; font-size: 14px; line-height: 1.35; border-radius: 4px; }
  table { font-size: 16px; } td, th { padding: 4px 10px; } th { background: #151515; color: #fff; }
  blockquote { border-left: 6px solid #EE0000; background: #F2F2F2; color: #151515; padding: 8px 16px; font-size: 16px; margin-top: 10px; }
  section.lead { background: #151515; color: #fff; } section.lead h1, section.lead h2, section.lead strong { color: #fff; } section.lead h2 { border-color: #EE0000; }
  section.lead blockquote { background: #292929; color: #fff; }
  footer { font-size: 13px; color: #6A6E73; }
  img[alt~="center"] { display: block; margin: 0 auto; }
  section.hero{padding:30px 40px;display:flex;align-items:center;justify-content:center}
  section.hero img{max-width:100%;max-height:100%}
  .launch { position: absolute; top: 10px; right: 40px; display: flex; gap: 8px; z-index: 5; }
  .launch a { font: 700 13px "Red Hat Text", Helvetica, Arial, sans-serif; background: #EE0000; color: #fff !important; text-decoration: none; padding: 4px 12px; border-radius: 999px; }
  section.lead .launch a { background: #fff; color: #151515 !important; }
  section.hero .launch { top: 4px; }
  section.small { font-size: 18px; } section.small h2 { font-size: 30px; } section.small ul { margin: 6px 0; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Forecasting the storm

### How AI is rewriting numerical weather prediction, how it handled the record 2026 Pacific hurricane season, and what it asks of the platforms we build

[Presenter name] · Solution Architecture · December 2026

> **How to read this deck.** Every section ends with three lines: **What it is**, **Why it matters**, and **How an account SA shows the value**. The last section takes the story past NOAA to DHS, IRS and other federal accounts.

<!--
Open with the spiral on screen and don't rush. One line: a hundred years ago forecasting was a physics problem worked by hand; in 2026 the best hurricane track forecast in the world came from a neural network. In the next 15 minutes: how we got here, how it did on Simon, Trudy and Vance, how you run it on a laptop with Red Hat tools, and why this lands on our desks as architects. (About 30 seconds.)
-->

---

<!-- _class: small -->

## Quick launch: every demo in this talk

Each link opens in a new tab. The pill buttons at the top right of a slide open the demo that slide talks about.

| Demo | What it shows | Open |
|---|---|---|
| Physics vs AI, live | All 12 hurricanes of 2026, every model scored against NHC | <a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank">Live demo ↗</a> |
| Season as a screen simulation | Eleven self-playing scenes: terminal, chat assistant, cluster, judgement desk | <a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html" target="_blank">Season simulation ↗</a> |
| Two kinds of AI and one platform | The companion talk: forecast models vs chat assistants, one platform | <a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/index.html" target="_blank">Talk ↗</a> · <a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/companion.html" target="_blank">Companion note ↗</a> |
| Simon in Puerto Vallarta | NHC advisories, the city's view, and the track map | <a href="https://nommsweymx.github.io/vallarta-weather/hurricane-simon/" target="_blank">Simon ↗</a> · <a href="https://nommsweymx.github.io/vallarta-weather/hurricane-simon/map/" target="_blank">Map ↗</a> |
| Laptop and OpenShift demos | Commands, the mock session, the six-command deploy | <a href="https://nommsweymx.github.io/weather-ai/index.html#laptop" target="_blank">Laptop ↗</a> · <a href="https://nommsweymx.github.io/weather-ai/index.html#openshift" target="_blank">OpenShift ↗</a> |
| Recorded walkthrough | Two-minute backup if the network fails | <a href="https://nommsweymx.github.io/weather-ai/presentation/media/ai-weather-demo-walkthrough.mp4" target="_blank">Video ↗</a> |
| Google DeepMind Weather Lab | WeatherNext Cyclones, live | <a href="https://deepmind.google.com/science/weatherlab" target="_blank">Weather Lab ↗</a> |
| For account SAs | Bites, pod use cases, cost calculator, 15 takeaways | <a href="https://nommsweymx.github.io/weather-ai/landing.html#bites" target="_blank">Landing ↗</a> · <a href="https://nommsweymx.github.io/weather-ai/showcase.html" target="_blank">Showcase ↗</a> |


---

## Case study · Hurricane Simon: Category 4, 65 miles off Cabo Corrientes

![bg right:45% fit](assets/simon_ir_loop.webp)

- **140 mph** sustained winds, 11 Oct 2026
- **30 inches** of rain possible in Jalisco, Colima and Michoacán
- The physics models and the AI models told different stories. **Which one should Puerto Vallarta have trusted?**

GOES-18 infrared, 20:00–00:00 UTC, 10 Oct 2026. White line: NHC advisory 14 track. Dot: Puerto Vallarta.

<!-- _footer: "Satellite: NOAA GOES-18 via the vallarta-weather project. Storm facts: Associated Press, 11 Oct 2026." -->

<!--
Start with a real storm. Hurricane Simon on the night of 10 October, a Category 4 about 65 miles off Cabo Corrientes, moving north toward Banderas Bay. The loop is real GOES-18 infrared; the white line is the Hurricane Center's track. Here's the tension: the AI models and the physics models disagreed, in a very specific way. Hold that question; we come back to it with numbers, and with two more storms, Trudy and Vance. (About 45 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/vallarta-weather/hurricane-simon/" target="_blank" rel="noopener">Simon in Vallarta ↗</a><a href="https://nommsweymx.github.io/vallarta-weather/hurricane-simon/map/" target="_blank" rel="noopener">Simon map ↗</a></div>

---

<!-- _class: hero -->

![w:1200](assets/hero-talk.svg)

<!--
The whole talk on one page. Six stops: why forecasting changed, the record 2026 season, the three storms where AI saw the track days ahead, running it on a laptop, the platform, and the agencies beyond NOAA. Leave this up while you say where we are going. (About 30 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html" target="_blank" rel="noopener">Season simulation ↗</a><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/index.html" target="_blank" rel="noopener">Two kinds of AI talk ↗</a></div>

---

<!-- _class: lead -->

# Part 1 · Why forecasting changed

---

## A century in eight steps: from hand calculation to neural networks

| Year | Milestone |
|---|---|
| 1904 | Bjerknes: weather is a physics problem with seven equations |
| 1922 | Richardson works a 6-hour forecast by hand. It takes about six weeks |
| 1950 | ENIAC runs the first computer forecast (Charney, von Neumann) |
| 1960 | TIROS-1, the first weather satellite |
| 1979 | ECMWF issues its first operational medium-range forecast |
| 1980–2020 | The "quiet revolution": about one day of extra skill per decade |
| 2023 | GraphCast beats ECMWF's flagship on 90% of 1,380 test targets |
| 2025–26 | AI goes operational at ECMWF, NOAA and the Hurricane Center |

<!-- _footer: "Sources: Bauer, Thorpe & Brunet, Nature (2015); Lam et al., Science (2023); ECMWF; NOAA." -->

<!--
Ninety seconds on history, because the pattern matters. Forty years of steady gains, about a day of forecast skill per decade, bought with bigger supercomputers. Then in 2023 a neural network beats the best physics model on most metrics, and by 2025 and 2026 these models are in operations. (About 1 minute 15.)
-->

---

## Physics models solve the atmosphere, one time step at a time

1. **Observe.** Satellites, balloons, aircraft and buoys.
2. **Assimilate.** 4D-Var blends them into a starting state.
3. **Integrate.** Step the primitive equations forward on a 3D grid.
4. **Perturb.** Rerun 30 to 50 times as an ensemble.

**The hydrostatic shortcut:** ∂p/∂z = −ρg. Assume vertical pressure balances gravity. It is cheap and stable on grids of about 10 km, and both GFS and ECMWF's IFS still use it. It breaks down in thunderstorms and eyewalls, so hurricane models like NOAA's HAFS go non-hydrostatic at about 2 km.

> **What it is:** numerical weather prediction (NWP), the physics engine every forecast still starts from. **Why it matters:** it is the most compute-hungry workload in government, and its data assimilation is what feeds the AI models too. **How an SA shows the value:** ask the account where their NWP runs, how long a cycle takes and what it costs; that is the baseline every AI and platform conversation is measured against.

<!--
How a physics model works, in four verbs. Hydrostatic: the global models assume the vertical pressure gradient balances gravity. That works at 9 to 13 km, but inside a hurricane eyewall air accelerates vertically and the assumption fails; that's why we need separate non-hydrostatic hurricane models like HAFS. Remember that; it's why intensity is hard. (About 1 minute.)
-->

---

## ECMWF and GFS: same physics, different bets

| | ECMWF IFS (Europe) | NOAA GFS (United States) |
|---|---|---|
| Dynamical core | Spectral, hydrostatic | FV3 cubed-sphere, hydrostatic |
| Grid spacing | About 9 km | About 13 km |
| Data assimilation | 4D-Var | Hybrid 4D ensemble-variational |
| Ensemble | ENS, 51 members to 15 days | GEFS, 31 members to 16 days |
| Compute | Atos supercomputer, Bologna | WCOSS2 supercomputers |
| 2025 eastern Pacific, 72-h track error | 71 nm | 78 nm |

Both are millions of lines of Fortran, run four times a day, and take **hours per cycle on a supercomputer**.

<!-- _footer: "Track errors: NHC 2025 verification (early-model versions EMXI, GFSI), eastern Pacific, as tabulated by Horizon Search Institute." -->

<!--
The two models people mean when they say "the European" and "the American." Hold the 71 and 78 nautical miles: in a few slides you'll see an AI model at 45. The architectural point is the last line: monolithic HPC codes, hours per run, on dedicated supercomputers. (About 1 minute.)
-->

---

<!-- _class: hero -->

![w:1200](assets/hero-two-ai.svg)

<!--
The two kinds of forecast on one picture. Same starting state from the observations. Physics grinds thousands of small steps on a supercomputer; AI makes 40 learned six-hour jumps on one GPU. The cost moved to training, which produces a weights file you can run anywhere. And it is not a chatbot: a graph network over the globe, not a language model. Use this as the anchor for the next three slides. (About 45 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/index.html" target="_blank" rel="noopener">Two kinds of AI talk ↗</a><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/companion.html" target="_blank" rel="noopener">Companion note ↗</a></div>

---

## Why AI takes minutes and physics takes hours

| | Physics (IFS, GFS) | AI (GraphCast, AIFS) |
|---|---|---|
| What it does | Solves the fluid equations | Recalls a learned 6-hour jump |
| Steps for 10 days | Thousands of steps a few minutes long | **40 steps of 6 hours** |
| Work per step | Physics on millions of grid points, thousands of cores | One pass through a trained network on one GPU or TPU |
| Runtime | Hours per cycle on a supercomputer | **Under a minute** (GraphCast, one TPU) to a few minutes |

**The cost moved; it didn't vanish.**
- **Training, once:** AIFS took about a week on 64 A100 GPUs; GraphCast about 4 weeks on 32 TPUs. Both learned from ERA5, 40+ years of reconstructed weather.
- **Starting point, every run:** AI still starts from a physics model's data assimilation (the IFS or GFS analysis). It replaces the forecast step, not the observing system.
- **The catch:** trained on ~25–30 km data to minimise average error, it blurs extremes such as eyewalls, so intensity lags.

> **What it is:** a network that has memorised how the atmosphere evolves and replays it in 40 big steps. **Why it matters:** the expensive part becomes a one-off training run plus cheap, repeatable inference, so forecasting moves from a supercomputer queue to a GPU. **How an SA shows the value:** put this beside the customer's own HPC bill and cycle time, then ask "what would you run with that capacity, and how many more ensemble members would you add?"

<!-- _footer: "Sources: Lam et al., Science (2023); ECMWF AIFS Single v1.0 model card (Hugging Face, 2025); ECMWF (AIFS ~1,000× less energy per forecast)." -->

<!--
Benedittu's question: why minutes, not hours? A physics model has to calculate its way forward: thousands of small time steps of a few minutes each, with all the physics, on millions of grid points, spread across thousands of supercomputer cores. An AI model doesn't calculate the physics. During training it looked at 40-plus years of reconstructed weather, ERA5, and learned what the atmosphere looks like six hours later. At run time it takes 40 jumps of six hours, and each jump is one pass through the network on one GPU. That's why it's minutes. But the cost moved: training took a week on 64 GPUs for AIFS, and every AI forecast still starts from the physics centre's analysis of the observations. And because it learned to minimise average error on coarse data, it smears the eyewall: track good, intensity weak. (About 1 minute 15.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/index.html" target="_blank" rel="noopener">Two kinds of AI talk ↗</a></div>

---

## What training creates: a weights file you can run anywhere

- **Code** describes the network's shape: the mesh, the layers, how messages pass. It is small and open (Apache 2.0).
- **Weights** are the learned numbers inside that shape. Training starts them random and nudges them, millions of times, until 6-hour predictions match decades of history.
- **The output is a file.** AIFS Single: a checkpoint of about **1 GB** of numbers. GraphCast: 36.7M learned numbers. Download it and it runs on your hardware, with no internet needed.

| Model | Where the weights live | Licence | Runs on |
|---|---|---|---|
| ECMWF AIFS | Hugging Face, `ecmwf/aifs-single-1.0` | CC BY 4.0 | Your GPU, cloud or air-gapped |
| GraphCast | Google Cloud Storage | CC BY-NC-SA 4.0 (non-commercial) | Your GPU or TPU |
| NVIDIA Earth-2 models | NGC and Hugging Face | Open models | Your GPU |
| Google WeatherNext | Not downloadable | Commercial service | Google Cloud only |

> **What it is:** a forecast model is a file of learned numbers plus open code to run it. **Why it matters:** open weights mean the agency can run the model inside its own walls, on its own schedule, even disconnected; a service means someone else's hardware and terms. **How an SA shows the value:** "The model is a 1 GB file. Where do you want it to run, and who should control it?" That is the OpenShift AI conversation.

<!-- _footer: "Sources: ECMWF AIFS Single v1.0 model card (checkpoint 1.19 GB, weights only); Lam et al. (2023); Google DeepMind graphcast repository; Google Cloud WeatherNext." -->

<!--
What's a weights file? Think of the code as the empty shape of the brain and the weights as what it learned. Training starts with random numbers and adjusts them, over and over, until the model's six-hour predictions match what actually happened in 40 years of history. When training ends you save those numbers to a file. For AIFS that's about a gigabyte on Hugging Face. Download it and it runs on your own GPU, even in an air-gapped site. GraphCast weights are public too but non-commercial. Google's WeatherNext is a service, so it runs on Google's hardware. That's the platform question for every account. (About 1 minute.)
-->

---

## Inside GraphCast: a graph network that passes weather around the globe

![bg right:42% fit](assets/mesh_loop2.webp)

- **Encode.** Two states, 6 hours apart: 227 variables on a 0.25° grid of about 1 million points.
- **Process.** 16 rounds of message passing on a 40,962-node icosahedral multi-mesh. Long edges carry signals across oceans.
- **Decode.** Predict the 6-hour change and repeat 40 times for 10 days.
- **Size.** 36.7M parameters, trained on 1979–2017 ERA5 in about 4 weeks on 32 TPUs.

<!-- _footer: "Lam et al., Science (2023). Code: Apache 2.0, built on JAX. Weights: CC BY-NC-SA 4.0, non-commercial." -->

<!--
36.7 million parameters, tiny next to an LLM. Note the licence: GraphCast code is Apache 2.0 but the published weights are non-commercial. ECMWF's AIFS weights are CC BY 4.0 and NVIDIA's FourCastNet 3 is Apache 2.0. That matters for customers. (About 1 minute 15.)
-->

---

## A graph neural network is not ChatGPT

**A graph neural network (GNN)** covers the globe with a mesh of points (nodes) joined by edges. Each node holds the weather at its spot. In each round, every node sends a message to its neighbours and updates its own state; long edges carry signals across oceans. After 16 rounds the network outputs the next 6 hours.

| | Weather model (GraphCast, AIFS) | Large language model (ChatGPT, Claude) |
|---|---|---|
| Learns from | Gridded weather: ERA5 and analyses | Text and code |
| Predicts | The next 6-hour state of the atmosphere | The next word |
| Structure | Graph over the sphere (AIFS adds a transformer in the middle) | Transformer over a sequence of words |
| Size | Tens to hundreds of millions of parameters | Billions to trillions |
| Output | Numbers: wind, pressure, temperature | Language |
| Shared idea | Predict the next step, then repeat | Predict the next step, then repeat |

> **What it is:** a physics emulator built from machine learning, not a chatbot. **Why it matters:** customers hear "AI" and think of LLMs, cost and hallucination; this is small, numeric and scored against observations every day. **How an SA shows the value:** correct the picture early: "It's not a chatbot; it's a 1 GB model that predicts the next six hours, checked against reality four times a day."

<!-- _footer: "Sources: Lam et al., Science (2023); ECMWF AIFS Single v1.0 model card (GNN encoder and decoder, sliding-window transformer processor). Pangu-Weather is a 3D vision transformer." -->

<!--
A small correction on vocabulary. These aren't LLMs. A graph neural network puts a mesh of points over the Earth; each point passes messages to its neighbours, like the atmosphere passing energy around, and after a few rounds you get the next six hours. AIFS uses a graph to get in and out and a transformer in the middle; Pangu is a vision transformer. What they share with an LLM is one idea: predict the next step, then repeat. An LLM's next step is a word; theirs is the weather six hours later. And they're tiny by comparison: tens to hundreds of millions of parameters, not billions. (About 1 minute.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/index.html" target="_blank" rel="noopener">Two kinds of AI talk ↗</a></div>

---

## The AI weather model family

| Builder | Model | What it is |
|---|---|---|
| Google DeepMind · 2023 | **GraphCast** | Graph neural network, 0.25°, 10 days |
| Google DeepMind · 2024 | GenCast | Diffusion model that generates ensembles |
| Google DeepMind · 2025–26 | **WeatherNext Cyclones** | Track and intensity, 50 to 1,000 members, fed to NHC |
| Huawei · 2023 | Pangu-Weather | 3D vision transformer, published in Nature |
| NVIDIA · 2022–26 | FourCastNet, Earth-2 | Neural operators; open Earth-2 models in January 2026 |
| ECMWF · 2025 | **AIFS** | Operational in February 2025; ensemble from July 2025 |
| NOAA · 2025 | **AIGFS, AIGEFS** | GraphCast-based, operational December 2025 |
| Microsoft · 2025 | Aurora | Foundation model for weather, air quality and waves |

Bold: in operations or feeding official forecasts in 2026.

<!-- _footer: "Sources: Google DeepMind; ECMWF; NOAA (Dec 2025); NVIDIA (Jan 2026); Nature (2023–26)." -->

---

## From paper to the operations floor in 30 months

| When | What |
|---|---|
| Nov 2023 | GraphCast published in Science |
| Feb 2025 | ECMWF makes AIFS operational |
| Jun 2025 | Google Weather Lab publishes live cyclone forecasts |
| Jul 2025 | NOAA–Google agreement; AIFS ensemble goes live |
| Dec 2025 | NOAA makes AIGFS and AIGEFS operational |
| Jan 2026 | NVIDIA releases Earth-2 open models |
| Aug 2026 | ECMWF adds an AI intensity correction, cutting error about 3× |
| Oct 2026 | NHC's Isaias forecast follows the Google and ECMWF AI aids |

AI isn't replacing physics. It runs **alongside** it, starting from the analyses the physics systems produce.

> **What it is:** AI forecasting is already operational at the two biggest forecast centres. **Why it matters:** "is this real?" is settled; the open question is who can operate it. **How an SA shows the value:** use the timeline to move the account from "pilot someday" to "what is your operating model for AI forecasts this season?"

<!-- _footer: "Sources: NOAA; ECMWF; Google DeepMind; NVIDIA; M. Lowry (Sep, Oct 2026); Horizon Search Institute (Oct 2026)." -->

---

## Show it live: Google DeepMind Weather Lab

**deepmind.google.com/science/weatherlab**

- **Cyclones:** WeatherNext Cyclones tracks and intensity against ECMWF ENS and HRES, with observed NHC tracks
- **Ensembles:** up to 1,000 members per storm since August 2026. A 15-day run takes under a minute on one TPU
- **Archive:** forecasts since about 2023, downloadable as CSV or ATCF. Data older than 1 hour is CC BY 4.0
- **Open source:** code and weights for WeatherNext 2 and Cyclones on GitHub since August 2026
- **The caveat:** experimental research forecasts, not official warnings

<!-- _footer: "Sources: Google DeepMind blog (Jun 2025, Aug 2026); WeatherNext developer guide." -->

<div class="launch"><a href="https://deepmind.google.com/science/weatherlab" target="_blank" rel="noopener">Weather Lab ↗</a></div>

---

<!-- _class: lead -->

# Part 2 · The test: the 2026 Pacific hurricane season

---

## The most active Pacific season on record

![bg right:48% fit](assets/season_loop.webp)

- **359.5** accumulated cyclone energy, a record (old record 318, 2018)
- **20** named storms in the eastern Pacific (average 15)
- **8** major hurricanes, twice the average
- **892 mb** in Hurricane Polo, second-lowest on record after Patricia

Every named storm, June to November, replayed from NOAA HAFS-A analyses on AWS open data (not official best tracks).

<!-- _footer: "Combined eastern and central Pacific. Source: NOAA season summary, 24 Nov 2026." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html" target="_blank" rel="noopener">Season simulation ↗</a><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a></div>

---

## Hurricane Rachel: the eighth major hurricane, and a forecast that held

![bg right:45% fit](assets/rachel_loop.webp)

- **120 mph** peak, Category 3, 1–2 Oct
- **6.1 inches** of rain in Lincoln, Nebraska, a record day
- Rachel stayed offshore, but its moisture and Polo's remnants flooded the central US
- Orange: Rachel's track. Cyan: one HAFS-A 5-day forecast per day, 28 Sep to 11 Oct

<!-- _footer: "Storm facts: AP, Fox Weather, NHC advisory 36 (Sep–Oct 2026). Tracks: NOAA HAFS-A open data on AWS." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html" target="_blank" rel="noopener">Season simulation ↗</a></div>

---

## Google's AI beat every track forecast, even NHC's

Average 5-day (120-hour) track error, eastern Pacific 2025 season, nautical miles

| Forecast | 120 h | 72 h |
|---|---|---|
| **Google DeepMind AI** | **87** | **45** |
| NHC official forecast | 112 | 53 |
| Consensus aid (HCCA) | 121 | 57 |
| ECMWF physics | 136 | 71 |
| GFS physics | 159 | 78 |

2026, through September: lowest average track error in the Atlantic, eastern and central Pacific, beating NHC by up to about 30% at five days. **But on intensity, AI only keeps pace;** hurricane-specific physics still leads.

<!-- _footer: "Sources: NHC 2025 verification (early-model versions), via Horizon Search Institute, Oct 2026; M. Lowry, citing J. Franklin, Sep 2026." -->

---

<!-- _class: lead -->

# Part 3 · We knew days ahead: Simon, Trudy and Vance

> Same forecast cycle, same starting data, same tracker for every model. The AI models placed the storm far better, 3 to 4 days out, while the physics guidance pointed at the coast.

---

## Three storms, three early warnings

| Storm | Forecast made | Lead | AI error | Physics errors | What the physics guidance said | What happened |
|---|---|---|---|---|---|---|
| **Simon** 20E, 134 kt | 9 Oct 00Z | 72 h | **AIFS 34 km** | IFS 119, GFS 206, HAFS-A 259 km | North across Banderas Bay toward Nayarit; HAFS-A inland | Stalled off Cabo Corrientes, ~120 km SW of Puerto Vallarta, then drifted west |
| **Trudy** 21E, 105 kt | 14 Oct 00Z | 96 h | **AIGFS 20 km**, AIFS 129 km | IFS 457, GFS 478, HAFS-A 465 km | Slow, lingering off Guerrero; IFS far to the south | Ran northwest parallel to the coast and moved away from Mexico |
| **Vance** 22E, 99 kt | 24 Oct 12Z | 96 h | **AIFS 189 km** | IFS 369, GFS 582, HAFS-A 327 km | Slowing off Colima and Jalisco | Turned north well offshore, weakened, toward Sinaloa |

Errors are the distance between the forecast and the observed centre at that lead time.

> **What it is:** a replay of every forecast four global models made, scored against NHC's operational fixes. **Why it matters:** decisions to evacuate, close ports or move ships are made 3 to 5 days out, exactly where these gaps were largest. **How an SA shows the value:** replay the customer's own worst storm and ask "what did you do on day 4, and what would you have done with this?"

<!-- _footer: "Source: weather-ai demo verification (NOAA GFS, AIGFS, HAFS-A and TCVitals on AWS open data; ECMWF IFS and AIFS open data, CC BY 4.0). Not an official verification." -->

<!--
This is the slide the brief asked for. Three storms, the same method each time. Read the AI column, then the physics column. Simon: 72 hours out, AIFS put the storm 34 km from where it really was; the physics models carried it north toward Nayarit, and HAFS-A took it inland. Trudy: four days out, NOAA's own AI model, AIGFS, was 20 km off; all three physics models were about 460 km off, lingering near the Guerrero and Michoacán coast. Vance: everyone was too far east, but AIFS was the least wrong, and it already leaned west hours before the Hurricane Center's discussion said the guidance had shifted west. (About 1 minute.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/index.html#cases" target="_blank" rel="noopener">Case study ↗</a><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a></div>

---

<!-- _class: small -->

## Simon: AI held it off Cabo Corrientes; physics brought it ashore

![bg right:50% fit](assets/case-simon.svg)

**Forecast made 9 Oct 00Z, verified 12 Oct 00Z (72 h)**

- Observed: **19.7N 105.8W**, offshore SW of Cabo Corrientes
- AIFS: 20.0N 105.75W, **34 km**
- IFS 119 km and GFS 206 km to the north; **HAFS-A 259 km, inland in Nayarit**
- Jalisco Civil Protection called preventive evacuations on 8 Oct; tourism businesses had guests sheltered by 9 Oct afternoon
- Simon passed ~120 km SW of the city and stalled. The city saw little wind and rain

**The honest part:** AIFS forecast a 42 kt peak for a 134 kt storm. Sheltering was right; AI's value was **where**, not **how strong**.

<!-- _footer: "Evacuations: Out & About Puerto Vallarta, 8 Oct 2026. Pass distance: the person's Simon · Puerto Vallarta page. Landfall details unconfirmed until NHC's Tropical Cyclone Report." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a><a href="https://nommsweymx.github.io/vallarta-weather/hurricane-simon/map/" target="_blank" rel="noopener">Simon map ↗</a></div>

---

<!-- _class: small -->

## Puerto Vallarta's view: what the city was told on Saturday

![bg right:42% fit](assets/simon-pv.svg)

**NHC advisory 14, 3 PM CST Sat 10 Oct** (from the vallarta-weather project)

- Category 4, **150 mph, 932 mb**, 325 km SSE of Cabo Corrientes, moving north at 7 km/h
- Hurricane warning from Punta San Telmo to El Roblito and the Islas Marías
- Official track: **"on the coast"** at 19.4N 105.1W by Sunday noon, then **inland at 20.8N 105.2W by Sunday midnight, 20 km from Puerto Vallarta**
- Chance of winds in the city: **63%** tropical-storm force, 22% 50 kt, **4%** hurricane force; most likely Sunday noon to midnight
- Rain at Amapas, Sat noon to Mon noon: 12 models ranged **4 mm (GEM) to 195 mm (IFS)**. 212 ensemble members: median 49 mm. **AIFS ensemble median 40 mm vs IFS ensemble 143 mm**
- What happened: Simon **stalled offshore**, closest about **118 km SW** of the city on 12 Oct 00Z, then drifted west

<!-- _footer: "vallarta-weather repo, hurricane-simon/data/forecast.json (generated 10 Oct 22:31Z from NHC TCP/TCM/PWS advisory 14 and Open-Meteo) and hurricane-simon/map (GOES-18 eye fixes). Observed positions: NHC TCVitals." -->

<!--
This is the view from the ground, from the vallarta-weather pages we built that weekend. On Saturday afternoon the official forecast brought a Category 4 onto the coast by Sunday noon and inland right over Banderas Bay by midnight, 20 km from the city. The probabilities were more cautious: 63% for tropical-storm winds, only 4% for hurricane-force. And the rain forecasts for one address ranged from 4 mm to 195 mm. Then Simon stalled offshore and drifted west. The map shows where each forecast said the centre would be at Sunday midnight.
-->

<div class="launch"><a href="https://nommsweymx.github.io/vallarta-weather/hurricane-simon/" target="_blank" rel="noopener">Simon in Vallarta ↗</a><a href="https://nommsweymx.github.io/vallarta-weather/hurricane-simon/map/" target="_blank" rel="noopener">Simon map ↗</a></div>

---

<!-- _class: small -->

## 36 hours out: the official track came ashore at Vallarta; the AI track did not

![bg right:42% fit](assets/simon-pv.svg)

Where each forecast put Simon at **12 Oct 06Z (Sunday midnight CST)**

| Forecast | Position | From Puerto Vallarta | Error |
|---|---|---|---|
| **NHC official**, adv 14 (3 PM CST Sat) | 20.8N 105.2W, inland (52 km off 12 h earlier) | **20 km** | 137 km |
| **AIFS (AI)**, run from 6 AM CST Sat | 20.5N 106.0W (19 km off 12 h earlier) | 81 km | **68 km** |
| IFS (physics), same run | 21.0N 106.25W | 114 km | 123 km |
| HAFS-A (hurricane physics), same run | 21.9N 105.9W, toward San Blas | 158 km (43 km 12 h earlier) | 223 km |
| **Observed** | 19.9N 106.1W, offshore | **121 km** | |

> **Why it matters:** 100 km decides whether a city of about 290,000 evacuates its coast or watches the storm pass. **SA move:** ask which line the customer's plan followed, and what it cost.

<!-- _footer: "Official forecast: NHC advisory 14 via the vallarta-weather project. Model runs: weather-ai demo (10 Oct 12Z cycle). NHC's track is a blend of guidance, not a single model; AIFS and IFS share the same ECMWF starting data." -->

<div class="launch"><a href="https://nommsweymx.github.io/vallarta-weather/hurricane-simon/map/" target="_blank" rel="noopener">Simon map ↗</a></div>

---

<!-- _class: small -->

## Why each model did, or didn't, do well with Simon

| Model | Track | Strength | Why (our reading) |
|---|---|---|---|
| **AIFS, AIGFS** (AI, 25 km) | **Best.** Kept Simon off Cabo Corrientes | **Worst.** Peak 42 kt vs 134 kt | Where a storm goes depends on the large-scale steering pattern, which AI learned well from 40 years of ERA5. The same smoothing that blurs the eyewall keeps the storm shallow, so it followed the low-level flow, as the real, weakening Simon did |
| **HAFS-A** (hurricane physics, 2 km) | **Worst.** North across the bay into Nayarit | **Best.** 112 kt | Right strength, but a deep, intense vortex is steered by winds higher up, which pulled it north. The real storm weakened from 134 to 99 kt near the coast and stopped feeling that pull |
| **IFS, GFS** (global physics, 9–13 km) | In between, biased north | Too weak, 80–90 kt | Hydrostatic grids only partly resolve the core. In the weak steering of a stall, small differences in the vortex send it different ways |
| **NHC official** | Followed the consensus north and inland | Close (110 kt vs 115 kt on Sunday noon) until its track took Simon inland | A blend of all of the above. The consensus inherited the physics models' northward pull |

**The pattern:** the models that made Simon strongest sent it furthest north. Strength and track trade off, so you need both kinds of model.

<!-- _footer: "Explanations are our reading of the forecasts, consistent with the data (strongest vortex = furthest north; Simon weakened 134 → 99 kt between 11 Oct 06Z and 12 Oct 06Z), not a published diagnosis. Check against NHC's Tropical Cyclone Report." -->

<!--
Why did they do what they did? Our reading, and say it's our reading. AI models are good at the large-scale steering pattern, the ridge and the weakness, because that's exactly what 40 years of reanalysis teaches. Their weakness is the eyewall, so their Simon was a shallow, weak storm, and a shallow storm follows low-level winds. That turned out to be right, because the real Simon weakened fast near the coast. HAFS-A got the strength right, and a deep, strong storm feels winds higher up that pulled it north into Nayarit. Notice: the stronger each model made Simon, the further north it went. That's why the answer is hybrid.
-->

---

## Why track is the number that pays for advance planning

| When | Decisions that move money | Depends on |
|---|---|---|
| **5 to 4 days out** | Close ports, send fleets to sea or dock them, stage supplies and crews, cancel bookings | **Where** |
| **3 to 2 days out** | Evacuation orders, shelter tourists, close schools | **Where**, then how strong |
| **36 to 12 hours** | Hurricane warning, final shelters, power crews | Where and how strong |

- **Track sets the size of the area you move.** Every 100 km of extra coastline warned is more people, ports and roads. Pre-landfall evacuations alone can cost tens of millions per hurricane (NBER w32548)
- **Strength can be fixed late, track can't.** Inside the warned area you prepare for a major hurricane anyway; strength is refined in the last 48 hours by HAFS, recon flights and AI corrections (ECMWF's cut error about 3×). Once ports close and buses move, the money is spent
- **AI's lead sits exactly in the 3 to 5 day window.** Simon: 36 h out, AIFS kept the centre ~80 km offshore while the official track came ashore. Trudy and Vance: 4 days out, AI was 300 to 450 km closer than the physics models

> **What it is:** a planning timeline mapped to forecast skill. **Why it matters:** most of the cost of a storm is committed before its strength is known. **How an SA shows the value:** put the customer's own decisions on this ladder, mark which depend on "where", and show the AI track skill at those lead times.

<!-- _footer: "Cost figure: Molina & Rudik, NBER w32548. Intensity correction: ECMWF (Aug 2026). Hybrid use (AI for where, physics for how strong) is our recommendation, not an official NHC practice." -->

---

<!-- _class: small -->

## Trudy: four days out, NOAA's AI saw it slide past

![bg right:50% fit](assets/case-trudy.svg)

**Forecast made 14 Oct 00Z, verified 18 Oct 00Z (96 h)**

- Observed: **17.9N 105.4W**, moving northwest, offshore
- AIGFS: **20 km**. AIFS: 129 km
- GFS 478 km and HAFS-A 465 km, lingering off **Guerrero**, south-east of Lázaro Cárdenas; IFS 457 km, far to the south
- NHC, 13 Oct: "Confidence in the track forecast is low, especially beyond day 3"; several Google DeepMind ensemble members showed landfall
- NHC, 18 Oct: "the hurricane will move away from southwest and west-central Mexico"

Four days out, the physics tracks pointed at the Guerrero and Michoacán coast and its ports. AI had the storm sliding past to the north-west.

<!-- _footer: "NHC Trudy discussions 1 (13 Oct), 7 (14 Oct), 22 (18 Oct). Port closures after Trudy reported by Latin Times citing Vallarta Daily; not verified." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a></div>

---

<!-- _class: small -->

## Vance: everyone was too far east; AI was least wrong, first

![bg right:50% fit](assets/case-vance.svg)

**Forecast made 24 Oct 12Z, verified 28 Oct 12Z (96 h)**

- Observed: **18.8N 109.2W**, well offshore, weakening
- AIFS: **189 km**, already west of every physics model
- IFS 369 km and HAFS-A 327 km off **Colima and Jalisco**; GFS 582 km, far to the south-east
- NHC, 24 Oct 9 PM CST, 15 hours after that run's start time: guidance "shifted significantly to the west", including the GDMI and HCCA aids
- NHC, 28 Oct: forecast landfall north of Mazatlán; "threat of tropical storm conditions over land remains low"

Fishing fleets were docked across Guerrero and Michoacán and hotel cancellations piled up while the track was still uncertain.

<!-- _footer: "NHC Vance discussions 3, 15, 28. Impacts: Latin Times, 24 Oct 2026 (journalist description, no figures). Intensity sources disagree (AccuWeather: briefly major; NHC discussion 15: 80 kt)." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a></div>

---

## Be straight about what this shows

- **These are selected runs.** Over the whole season (145 cases, all four models), mean 72-h track error was **AIFS 89 km, IFS 114, AIGFS 121, GFS 143**. AI won on average, not every run.
- **AI was badly wrong on strength.** At 48 h the AI models were 30 to 41 kt too weak; HAFS-A about 5 kt.
- **The official forecast is a blend.** NHC's track followed the HCCA consensus and the Google aid. We compare model guidance, not NHC's forecast.
- **Observed positions** are NHC's real-time fixes (TCVitals). NHC's final best tracks will differ slightly.
- **Ensembles matter.** Some Google ensemble members did show a Trudy landfall. Probabilities, not single lines, drive decisions.


<!-- _footer: "weather-ai demo verification, 20 Jul–28 Oct 2026. Not an official forecast: follow NHC, SMN-CONAGUA and Protección Civil." -->

---

<!-- _class: hero -->

![w:1200](assets/hero-value.svg)

<!--
Land it. Why a better track matters for life, property and commerce, the four numbers to ask every account for, and the one sum to start with: cost of one day, times days of head start, times storms per season. Their numbers, ranges not points. (About 45 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/landing.html#cost" target="_blank" rel="noopener">Cost calculator ↗</a></div>

---

## What a day of warning is worth

| Evidence | Figure | Source |
|---|---|---|
| Forecast improvements since 2007 cut total hurricane costs | **23%, about $2 billion per hurricane** | Molina & Rudik, NBER w32548 (2024, rev. 2026), 31 US landfalls |
| Pre-landfall evacuation cost | **Can exceed tens of millions of dollars per hurricane** | same, citing Beatty et al. (2019) |
| Under-forecasting wind by 10 m/s | **+$177M damages, +$23M recovery** per county | same |
| Value of an accurate forecast vs its cost | **6.2×** | NOAA, via the HFIP flyer |
| A narrower warning: 515 km instead of 645 km | **about $80M saved per storm** (2005 dollars) | R. Pielke Jr., in IEEE Spectrum (2005) |

**Illustration, not a measurement:** if a 96-hour AI track had let one state hold off moving fleets, closing ports or evacuating one stretch of coast for a day, US figures put that in the **tens of millions per storm**. No 2026 cost figures for Simon, Trudy or Vance have been published.

> **What it is:** published economics of forecast skill. **Why it matters:** it turns "better model" into budget language. **How an SA shows the value:** pick one decision the customer makes every storm (a port closure, a convoy, a call-centre surge), cost one day of it, and multiply by the days the AI head start would have saved.

<!-- _footer: "The “$1 million per mile of coast” evacuation rule of thumb is widely quoted but critiqued as an underestimate (Pielke, 2005). Use the ranges, not a single number." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/landing.html#cost" target="_blank" rel="noopener">Cost calculator ↗</a></div>

---

<!-- _class: lead -->

# Part 4 · On a laptop, what used to take a supercomputer

---

## What runs where, honestly

| Job | Used to need | Now |
|---|---|---|
| **Make the starting state** (data assimilation) | Supercomputer | Still a supercomputer, at ECMWF and NOAA. Open data publishes the result |
| **Run a 10-day global forecast** | Hours on an HPC cluster | **AIFS Single 2.0, ~1 GB of weights**: a few seconds per 6-h step on an Apple M5 Pro; ~10 min for 48 h on a $0.40/h T4 GPU; CPU works but is 10–100× slower |
| **Compare models and verify a season** | A research group and an HPC allocation | **A laptop container:** 30–60 min for the full season, ~3 min for one storm |
| **Serve it to decision makers** | A data centre | A Route on OpenShift, or MicroShift at the edge |

The laptop doesn't replace the supercomputer. It removes the queue between a new forecast and a decision.

<!-- _footer: "Sources: Hugging Face blog “ECMWF's AI forecasting model is open source” (Jul 2026) and AIFS-single-2.0-on-all-GPUs README; Anemoi Inference optimisation docs; weather-ai README. Community patch: not affiliated with ECMWF, not for operational use." -->

---

## Run your own AI weather model on a laptop, with Red Hat tools

**You need:** RHEL 9 (free Red Hat Developer subscription) or macOS/Windows with **Podman Desktop** · 16 GB RAM · a **UBI 9** base image · optional **OpenShift Local** for the cluster step

```bash
# 1 · Replay a storm and score the models (no GPU)
git clone https://github.com/nommsweyMX/weather-ai && cd weather-ai
podman build -t wx-demo -f Containerfile .
podman run --rm -v wx-cache:/cache:Z wx-demo \
  python3 pipeline/build_season.py --cache /cache --storms 21E --out /tmp/out

# 2 · Run ECMWF's AIFS yourself (UBI 9 + Hugging Face patch, CPU or any GPU)
podman build -t aifs-laptop -f Containerfile.aifs .
podman run --rm -v hf-cache:/opt/app-root/src/.cache/huggingface:Z \
  aifs-laptop --lead-time 48 --fields 2t msl z_500

# 3 · Same container on OpenShift Local (4 cores, 10.5 GB free RAM, 35 GB disk)
crc config set preset openshift && crc setup && crc start
oc new-project wx-demo && oc apply -k deploy/openshift && oc start-build wx-demo --follow
```

`Containerfile.aifs` is in `assets/`. NVIDIA on RHEL: add `--device nvidia.com/gpu=all`. Apple silicon: run natively in a Python 3.12 venv to use the GPU.

<!-- _footer: "Commands: weather-ai README; huggingface/AIFS-single-2.0-on-all-GPUs README; Red Hat OpenShift Local 2.44 docs. The weather-ai demo branch must be merged to main before the OpenShift build." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/index.html#laptop" target="_blank" rel="noopener">Laptop demo ↗</a></div>

---

## Mock session recording

![w:980 center](assets/laptop-session.gif)

Mock recording: commands are real; output is shortened and illustrative. The Trudy numbers are the demo's real verification. Also in `assets/laptop-session.cast` (asciinema) and `.mp4`.

> **What it is:** a forecast-and-verify workflow that fits in a backpack, built on RHEL, Podman, UBI and OpenShift Local. **Why it matters:** an analyst, a state emergency office or a ship can rerun the comparison without waiting for an HPC allocation. **How an SA shows the value:** run steps 1 and 3 live in the meeting, on your own laptop, for the customer's region; the same container then moves to their cluster unchanged.

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/index.html#laptop" target="_blank" rel="noopener">Laptop demo ↗</a></div>

---

## Laptop to edge: OpenShift Local and MicroShift

| Preset | Minimum | Use it for |
|---|---|---|
| `crc config set preset openshift` | 4 physical cores, 10.5 GB free memory, 35 GB disk | The full demo: BuildConfig, CronJob, Route |
| `crc config set preset microshift` | 2 physical cores, 4 GB free memory, 35 GB disk | Rehearse an edge site: serve the last forecast and alerts |

Both run on AMD64, Intel 64 and Apple silicon. Needs a free Red Hat Developer account and a pull secret from console.redhat.com. Podman Desktop has an OpenShift Local extension; run `crc setup` once from the shell first.

<!-- _footer: "Red Hat OpenShift Local 2.44 Getting Started Guide; Red Hat Developer, “How to run MicroShift with OpenShift Local and Podman Desktop” (Mar 2025)." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/index.html#openshift" target="_blank" rel="noopener">OpenShift demo ↗</a></div>

---

<!-- _class: lead -->

# Part 5 · The platform

## Forecast skill is becoming a software delivery problem

The edge now goes to whoever can retrain, correct, ensemble and ship models fastest, not only to whoever owns the biggest supercomputer.

---

<!-- _class: hero -->

![w:1200](assets/hero-system.svg)

<!--
The whole system on one picture. Seven steps from satellite to decision; in step 4, AI and physics run side by side and get scored on the same storms. Under every step, the same Red Hat platform. Along the bottom, the five bites, and which part of the system each one proves. (About 45 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a><a href="https://nommsweymx.github.io/weather-ai/landing.html#bites" target="_blank" rel="noopener">Bite by bite ↗</a></div>

---

## Reference architecture: an AI forecasting pipeline, end to end

| 1 · Data | 2 · Train and adapt | 3 · Serve | 4 · Act |
|---|---|---|---|
| ERA5 reanalysis, petabytes | Start from open foundation models | GPU inference in minutes | APIs and alerts |
| Live satellites and observations | Fine-tune on regional data | 50 to 1,000 ensemble members on demand | City hazard dashboards |
| Open ECMWF and NOAA output | Add intensity correctors | Physics HPC runs alongside | Edge sites: ports, utilities, civil protection |
| Storm history (IBTrACS) | Downscale to km scale | | Insurers and energy traders |

**Across it all:** MLOps and verification against observations · model provenance and licences · data sovereignty · burst capacity in storm season · vendor concentration risk

> **What it is:** the four layers every AI forecasting customer ends up building. **Why it matters:** the model is the smallest part; data, verification and delivery are most of the work. **How an SA shows the value:** draw these four boxes on the whiteboard and have the customer mark what they own, what they rent and what is missing.

---

## One HTTP call pulls AI and physics models side by side

```bash
curl "https://api.open-meteo.com/v1/forecast?latitude=20.62&longitude=-105.23&\
hourly=precipitation,wind_gusts_10m&\
models=gfs_graphcast025,ecmwf_aifs025_single,ncep_aigfs025,ecmwf_ifs,gfs_global"
```

- **15+ models:** GraphCast, AIFS and AIGFS beside ECMWF, GFS, ICON and more
- **10,000 calls a day** free for non-commercial use; paid plans add a commercial licence
- **AGPLv3 server:** run it yourself, on your own cluster, near your data

<!-- _footer: "Open-Meteo pricing and licence pages. Data CC BY 4.0. The project's Simon pages pull 13 models and 212 ensemble members this way." -->

---

## Ingest and edge: the network fails exactly when you need it

| Ingest | Process | Edge |
|---|---|---|
| **Streams, not files.** Satellite scans every 1–10 min, model runs 4×/day, local sensors. Land them in Kafka so every consumer replays the same truth | **Compute next to the data.** Reanalysis is petabytes. Fine-tune and run GPU inference where the data lives; burst when a storm forms | **Keep working offline.** At a port or civil-protection office, a small node keeps the last forecast, downscales it and raises alerts when the link drops |
| Streams for Apache Kafka · Camel | OpenShift AI · GPUs | Device Edge · MicroShift |

> **What it is:** the data path from satellite to siren. **Why it matters:** landfall is when backhaul fails. **How an SA shows the value:** ask "what still works at your port office when the fibre is cut?" and show MicroShift serving the last forecast offline.

---

## Where Red Hat fits: making forecast models operable

| The need | Red Hat building block |
|---|---|
| Run physics HPC and AI GPU work on one platform, on premises or in any cloud | Red Hat OpenShift on Red Hat Enterprise Linux |
| Fine-tune, version, verify and serve forecast models | Red Hat OpenShift AI: pipelines, distributed training, KServe model serving |
| Keep alerts running where the storm is when links fail | Red Hat Device Edge with MicroShift |
| Add burst capacity the moment an advisory is issued | Ansible Automation Platform with Event-Driven Ansible |
| Develop and test on a laptop, ship the same container | RHEL, Podman Desktop, UBI, OpenShift Local |
| Use open models and frameworks without lock-in | ECMWF Anemoi, NVIDIA Earth-2 and the rest run as containers |

It doesn't build the model. It gives you **one open hybrid platform** from the laptop to the supercomputer to the civil-protection office.

---

## What it costs: upstream is free to download, operations are not

| Layer | Upstream | Commercial or Red Hat |
|---|---|---|
| AI models | GraphCast code Apache 2.0, weights non-commercial. AIFS CC BY 4.0. FourCastNet 3 Apache 2.0 | $0 to use AIFS or FourCastNet 3 commercially |
| Data API | Open-Meteo free tier, non-commercial. Self-host AGPLv3 for $0 | Paid plans from about $29 a month |
| Platform | Kubernetes or OKD: $0, you support it | ROSA: $0.171 per 4 vCPU-hour, or $667 a year on a 3-year term, plus control plane and EC2 |
| MLOps | Kubeflow, KServe, Ray, vLLM: $0 | OpenShift AI: quoted |
| Edge and automation | MicroShift, Ansible: $0 | Device Edge, Ansible Automation Platform: quoted |

The subscription buys security patches, a supported lifecycle, certified GPU drivers, 24x7 support and IP indemnity.

<!-- _footer: "Sources: AWS ROSA pricing (Nov 2026); Red Hat AI subscription guide (Jul 2026); Open-Meteo; Hugging Face model cards. Check current quotes." -->

---

<!-- _class: hero -->

![w:1200](assets/hero-demo.svg)

<!--
The demo on one picture. Open data in, every model through the same tracker, scored against NHC fixes, and the same container on a laptop, OpenShift Local and a cluster. Then switch to the live demo. (About 30 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html" target="_blank" rel="noopener">Season simulation ↗</a></div>

---

## Live demo: physics vs AI on all 12 hurricanes of 2026

![bg right:48% fit](assets/demo-replay.png)

222 forecasts from GFS, AIGFS, IFS and AIFS, each run through the same tracker and scored against NHC's fixes. **AIFS 89 km** 72-h track error (IFS 114, GFS 143).

1. **Storm replay** opens on Simon, 9 Oct 00Z
2. **Peak wind:** Simon hits 134 kt; AIFS 42 kt, HAFS-A 112 kt
3. **Auto tour,** or pick Trudy 14 Oct 00Z and Vance 24 Oct 12Z
4. **Wind fields:** AI keeps the storm in place but smears the core
5. **Season scorecard:** AI lower on track error, further below zero on intensity
6. **How it runs:** the same container on a laptop and on OpenShift

<!-- _footer: "Repo: github.com/nommsweyMX/weather-ai. Results 20 Jul–28 Oct 2026, 145 homogeneous cases. Not an official forecast." -->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Live demo ↗</a><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html" target="_blank" rel="noopener">Season simulation ↗</a><a href="https://nommsweymx.github.io/weather-ai/presentation/media/ai-weather-demo-walkthrough.mp4" target="_blank" rel="noopener">Walkthrough video ↗</a></div>

---

## OpenShift demo: from Git repo to a live URL in six commands

```bash
oc login https://api.<cluster>:6443                       # 0 · any OpenShift 4.x cluster
oc new-project wx-demo                                    # 1 · project and all objects
oc apply -k deploy/openshift
oc start-build wx-demo --follow                           # 2 · build the image in the cluster
oc rollout status deploy/wx-web && oc get route wx-web    # 3 · wait, get the URL
oc create job refresh-now --from=cronjob/wx-refresh       # 4 · optional: refresh from live open data
```

| Object | What it does | Resources |
|---|---|---|
| ImageStream, BuildConfig | Builds the Containerfile from GitHub on UBI 9 Python 3.12 | Build pod only while building |
| Deployment wx-web | Serves the demo on port 8080, non-root | 50m CPU, 64 MiB, limit 256 MiB |
| CronJob wx-refresh | 06:00 UTC daily: pulls, tracks, re-verifies | 1 CPU, 1 GiB, limit 3 GiB |
| PVC wx-data | Shared data and download cache | 10 GiB |
| Service, Route | HTTPS URL with edge TLS | None |

About 5 minutes to build and roll out; 30 to 60 minutes for a first full refresh (about 20 GB). The BuildConfig builds `main`: merge the demo branch first.

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/index.html#openshift" target="_blank" rel="noopener">OpenShift demo ↗</a></div>

---

## Beyond the US: why it matters in Mexico and at remote sites

| | |
|---|---|
| **Sovereignty** | Government and utility data often must stay in Mexico: on premises, AWS Mexico Central (Jan 2025), Azure and Google in Querétaro |
| **Independence** | US agency feeds and budgets can change. Mirror the open data and keep a model you can run yourself, such as AIFS |
| **Disconnected** | Install from a local mirror with oc-mirror. Single-node OpenShift or MicroShift keeps serving at a port, a dam or a municipal office |
| **Local scale** | Global models see 25 km. Puerto Vallarta's flood risk lives in the Pitillal, Cuale and Ameca basins |
| **Cost** | AI forecasts run on one GPU, so a state or a municipality can afford its own |
| **Skills** | The same OpenShift from Mexico City to the coast, run by a small team with Ansible |

<!-- _footer: "Official warnings in Mexico: SMN-CONAGUA and Protección Civil." -->

---

## Hardware: from a laptop to a GPU node

| Tier | Runs | Minimum | Recommended |
|---|---|---|---|
| 1 · Laptop | Demo page offline, Podman container, AIFS on CPU or GPU | 16 GB RAM; OpenShift Local needs 4 cores and 10.5 GB free | 32 GB RAM, Apple silicon or an NVIDIA GPU |
| 2 · Single-node OpenShift | Full OpenShift demo | 4 vCPU, 16 GB, 120 GB | 8–16 cores, 32–64 GB, 500 GB NVMe |
| 3 · Edge site | MicroShift, last forecast, local alerts | 2 cores, 2 GB, 10 GB | Fanless box, 4 cores, 8 GB, UPS, LTE or satellite |
| 4 · AI model node | AIFS ensemble with OpenShift AI | 24 GB GPU (chunked) | 48 GB L40S or 80 GB A100/H100 |

The demo itself needs no GPU.

<!-- _footer: "Sources: Red Hat SNO docs (minimum profile); MicroShift docs; ECMWF aifs-ens-1.0 card; OpenShift Local 2.44 docs." -->

---

<!-- _class: lead -->

# Part 6 · Beyond NOAA: the same pattern across federal accounts

> Every agency that moves people, money, ships or inventory ahead of a storm is a forecast consumer. The pitch is the same: **earlier certainty about where, on a platform they already run.** These are discovery ideas to test with each account, not claims about what agencies do today.

---

<!-- _class: hero -->

![w:1200](assets/hero-accounts.svg)

<!--
Beyond NOAA. One forecast service, three pods: Fed Civ stages the response, LEJ moves people in custody, Financials gets relief and staffing ready. Each has a lead use case, a first bite and a cost of doing nothing. Discovery ideas, not claims. (About 45 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/landing.html#fedciv" target="_blank" rel="noopener">Pod use cases ↗</a><a href="https://nommsweymx.github.io/weather-ai/index.html#federal" target="_blank" rel="noopener">Federal value ↗</a></div>

---

## The federal map: who acts on a forecast, and what earlier certainty buys

| Agency | The decision 3–5 days out | What a better track changes | Red Hat angle |
|---|---|---|---|
| **NOAA / NWS / NHC** | Watches, warnings, cones | Faster, cheaper guidance; more ensemble members | OpenShift AI for model serving next to HPC |
| **DHS · FEMA** | Pre-position supplies, teams and generators | Stage to the right states, fewer double moves | Hybrid cloud; edge kits for incident sites |
| **DHS · US Coast Guard** | Set port conditions, move cutters and aircraft | Close the right ports, keep others open | Disconnected OpenShift and MicroShift on cutters and stations |
| **DHS · CBP** | Ports of entry, air and marine assets | Protect assets and keep trade moving | Edge, Ansible for site failover |
| **DHS · CISA** | Warn critical infrastructure owners | Targeted, earlier sector notices | Streaming data, shared risk dashboards |
| **Treasury · IRS** | Disaster filing relief, contact-centre and campus continuity | Plan staffing and relief notices before landfall | Same platform for forecasting demand and the tax AI they already run |
| **DoD** | Sortie ships and aircraft from threatened bases | Fewer unnecessary sorties | Air-gapped and tactical edge OpenShift |
| **USDA, DOE, HHS, VA, USACE** | Crops, grid, hospitals, dams and levees | Earlier, more local action | One model-serving pattern reused across missions |

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/index.html#federal" target="_blank" rel="noopener">Federal value ↗</a><a href="https://nommsweymx.github.io/weather-ai/landing.html#fedciv" target="_blank" rel="noopener">Pod use cases ↗</a></div>

---

<!-- _class: small -->

## DHS: the clearest second customer after NOAA

- **FEMA:** pre-positioning is a multi-day logistics bet. A track that is 400 km better at 96 hours, as with Trudy, decides which state gets the trucks.
- **US Coast Guard:** hurricane port conditions are set days ahead and close ports to traffic. Better tracks mean the right ports close, and the rest keep moving.
- **CBP and CISA:** protect ports of entry and air and marine assets, and give critical-infrastructure owners earlier, narrower warnings.
- **Platform fit:** the same pattern as the laptop demo, but disconnected. A cutter or an incident site runs MicroShift with the last forecast; a regional OpenShift cluster runs the AI ensemble; Ansible scales both when an advisory drops.

> **What it is:** AI forecasts feeding DHS logistics and port decisions. **Why it matters:** DHS spends its money moving assets before landfall; every unnecessary move is cost and readiness lost. **How an SA shows the value:** replay Trudy and Vance against the account's own staging plan: "on 14 October, which ports and depots would you have activated, and which would AIGFS have told you to hold?"

---

<!-- _class: small -->

## IRS: a forecast consumer that doesn't know it yet

- **Disaster relief:** the IRS routinely postpones filing and payment deadlines for taxpayers in FEMA-declared disaster areas. Earlier track certainty lets relief notices, systems changes and call-centre scripts be ready on day one.
- **Contact-centre demand:** storms drive spikes in calls about relief, lost records and refunds. A forecast-driven staffing model shifts capacity before the surge.
- **Campus and data-centre continuity:** processing sites and staff in storm-prone regions need continuity plans that trigger on a forecast, not on landfall.
- **Platform fit:** the same OpenShift AI platform the IRS would use for tax AI (case selection, document understanding, demand forecasting) also serves a weather-driven demand model. One MLOps practice, many models.

> **What it is:** weather as an input to tax operations. **Why it matters:** disaster periods are when service, fraud risk and public trust peak together. **How an SA shows the value:** pair this with the account's existing AI roadmap (see the Intelligent Tax Administration artifact) and propose one forecast-driven staffing pilot for next hurricane season.

<!-- _footer: "IRS disaster relief postponements follow FEMA declarations (irs.gov, “Tax relief in disaster situations”). Staffing and continuity points are discovery ideas, not described IRS programmes." -->

---

<!-- _class: hero -->

![w:1200](assets/hero-bites.svg)

<!--
Bite by bite. Five steps from a one-hour replay to a forecast service; each leaves proof, has an exit and lands value. No procurement until bite four. (About 45 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/landing.html#bites" target="_blank" rel="noopener">Bite by bite ↗</a></div>

---

## The account SA playbook

| Step | What you do | Proof you leave behind |
|---|---|---|
| **1 · Discover** | Ask: which decisions do you make 3–5 days before a storm, and what did last season's cost? | A list of 3 decisions with an owner and a cost per day |
| **2 · Show** | Replay Simon, Trudy and Vance, then the customer's own region, from your laptop | The scored comparison table for their storms |
| **3 · Prove** | Run the same container on OpenShift Local, then on their cluster | A working Route inside their network |
| **4 · Value** | Cost one day of one decision × days of head start | A one-page business case, ranges not points |
| **5 · Expand** | Add OpenShift AI for AIFS serving, MicroShift at the edge, Ansible for burst | A roadmap across NOAA, DHS, Treasury and DoD accounts |

> **What it is:** the motion that turns a weather demo into an account plan. **Why it matters:** every federal agency in the map has a storm-season decision and a platform team. **How an SA shows the value:** leave each meeting with a cost per day of delay, signed off by the person who owns the decision.

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/landing.html#bites" target="_blank" rel="noopener">Bite by bite ↗</a><a href="https://nommsweymx.github.io/weather-ai/showcase.html" target="_blank" rel="noopener">Solution Showcase ↗</a></div>

---

## Recorded walkthrough: two minutes, backup for the live demo

<video src="media/ai-weather-demo-walkthrough.mp4" controls muted playsinline width="720"></video>

Silent walkthrough ([media/ai-weather-demo-walkthrough.mp4](media/ai-weather-demo-walkthrough.mp4)). It covers GraphCast's internals, Weather Lab, the Open-Meteo call, the 2026 storm replay, Rachel, track skill, Simon, the architecture, ingest and edge, Red Hat building blocks and pricing.

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/media/ai-weather-demo-walkthrough.mp4" target="_blank" rel="noopener">Walkthrough video ↗</a></div>

---

<!-- _class: lead -->

<!-- _class: hero -->

![w:1200](assets/hero-showcase.svg)

<!--
The Solution Showcase: fifteen takeaways in three columns, the evidence, the platform and the motion, each with the line to say. Leave it up for questions. (About 30 seconds.)
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/showcase.html" target="_blank" rel="noopener">Solution Showcase ↗</a></div>

---

## Three things to remember

1. **AI won the track, and track is what pays for advance planning.** For Simon, Trudy and Vance the AI models placed the storm better 1.5 to 4 days out, while the official and physics tracks pointed at the coast. Physics still owns intensity; hybrids win both.
2. **It runs on a laptop now.** What took a supercomputer queue now runs in a UBI container on RHEL or Podman Desktop, and moves unchanged to OpenShift.
3. **The bottleneck is the platform, and it's every agency's problem.** NOAA, DHS, IRS and DoD all act days before landfall. That's where account SAs and Red Hat come in.

# Questions?

<!--
Close with three points. If asked about risk: name the concentration risk of relying on one vendor's model, AI's weakness on intensity and record extremes, and that these are research comparisons, not official verification.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/showcase.html" target="_blank" rel="noopener">Solution Showcase ↗</a></div>
