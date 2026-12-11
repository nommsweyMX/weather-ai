---
marp: true
title: Right tool, right time
description: Two kinds of AI in weather forecasting, a demo of each, a chat assistant with the data loaded, the laptop, scale, other territories and takeaways. 20 minutes.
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
  section.lead h3 { color: #fff; }
  footer { font-size: 13px; color: #6A6E73; }
  img[alt~="center"] { display: block; margin: 0 auto; }
  section.hero{padding:30px 40px;display:flex;align-items:center;justify-content:center}
  section.hero img{max-width:100%;max-height:100%}
  .launch { position: absolute; top: 10px; right: 40px; display: flex; gap: 8px; z-index: 5; }
  .launch a { font: 700 13px "Red Hat Text", Helvetica, Arial, sans-serif; background: #EE0000; color: #fff !important; text-decoration: none; padding: 4px 12px; border-radius: 999px; }
  section.lead .launch a { background: #fff; color: #151515 !important; }
  section.hero .launch { top: 4px; }
  section.small { font-size: 18px; } section.small h2 { font-size: 30px; } section.small ul { margin: 6px 0; }
  section.embed { padding: 40px 40px 16px; } section.embed h2 { font-size: 26px; margin: 0 0 8px; padding-bottom: 4px; }
  section.embed iframe, section.embed video { display: block; width: 100%; height: 590px; border: 1px solid #d2d2d2; border-radius: 4px; background: #fff; }
  .pptxonly { display: none; }
  section.demo h2 { border-color: #5e40be; }
  .clock { position: absolute; top: 14px; left: 64px; font: 700 13px "Red Hat Mono", monospace; color: #6A6E73; }
  section.lead .clock { color: #c7c7c7; }
  .tag { display: inline-block; font: 700 12px "Red Hat Text", sans-serif; padding: 2px 8px; border-radius: 999px; border: 1px solid #3d7317; color: #3d7317; margin-right: 6px; }
  .tag.sim { border-color: #c46100; color: #c46100; }
  .tag.rec { border-color: #6A6E73; color: #6A6E73; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Right tool, right time

### Two kinds of AI in weather forecasting, a demo of each, a chat assistant with the data loaded, and what it means for the systems we sell

[Presenter name] · Solution Architecture · December 2026 · 20 minutes

> Every section ends with **What it is**, **Why it matters** and **How an account SA shows the value**. Demo slides carry a red pill at the top right that opens the demo; the tags say what is **live**, **simulated** or **recorded**.

<div class="clock">0:00 · 0:15</div>

<!--
0:00 to 0:15. One sentence: "Today I'll show you that there are two very different things we call AI in weather, show you each one working, and then show you why picking the right one, at the right size, is the job of the people in this room."
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-route20.svg)

<div class="clock">0:15 · 0:15</div>

<!--
0:15 to 0:30. The route on one page. Eight stops, four of them demos (pink). Read the black bar aloud: "Will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision?" That question carries the whole talk.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank" rel="noopener">Ask the season ↗</a><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Season replay ↗</a></div>

---

<!-- _class: lead -->

# 1 · Two kinds of AI

## One predicts the atmosphere. One predicts the next word.

<div class="clock">0:30 · stop 1 of 8</div>

---

<!-- _class: hero -->

![w:1200](../assets/hero-two-ai.svg)

<div class="clock">0:30 · 1:00</div>

<!--
0:30 to 1:30. The forecast kind first. Physics models solve the equations, hours on a supercomputer. The AI forecast models (Google DeepMind's GraphCast and WeatherNext, ECMWF's AIFS, NOAA's AIGFS built on GraphCast) learned the six-hour jump from 40-plus years of past weather and recall it in minutes on one GPU. Both start from the same observations. Bottom row: a graph neural network is not a chatbot. Same idea, predict the next step, very different step.
-->

---

<!-- _class: small -->

## Forecast model vs chat assistant: different jobs, different failures

![bg right:48% fit](../two-kinds-of-ai/graphics/twoengines.svg)

- **Forecast model** (AIFS, GraphCast, AIGFS): gridded state in, gridded state out. Trained on reanalysis (ERA5, 1979 to 2022 for AIFS). Scored every day against what happened. **A 10-day forecast in about 2.5 minutes on one A100.**
- **Chat assistant** (any LLM): text in, text out. Trained to predict the next token. It has no today, so it has no tomorrow of its own.
- **They fail differently:** the forecast model is measurably wrong; the assistant is fluently wrong.

> **What it is:** predictive AI gives a number, generative AI gives language. **Why it matters:** customers buy "AI" as one line item; the governance, hardware and risk are different. **How an SA shows the value:** ask "which of the two are you buying, and who checks its answer?"

<!-- _footer: "Sources: ECMWF AIFS Single model card (Hugging Face, ecmwf/aifs-single-1.0); OpenAI GPT-4 technical report (arXiv 2303.08774); NOAA SCN 25-89 (AIGFS)." -->

<div class="clock">1:30 · 1:30</div>

<!--
1:30 to 3:00. Walk the table on the right, top to bottom, but only read three rows aloud: predicts, scored, fails by. The forecast model gets a report card every day; the chat assistant does not. Land the one-liner: predictive gives a number, generative gives language. Then: "Let me show you each one."
-->

---

<!-- _class: lead -->

# 2 · Demo: the forecast AI

## Twelve hurricanes, five models, every forecast scored

<div class="clock">3:00 · stop 2 of 8</div>

---

<!-- _class: demo -->

## Live: replay Hurricane Simon, then the whole season

<span class="tag">live</span> open data from NOAA and ECMWF, scored against the observed storm fixes

1. **Storm replay** opens on Simon, forecast made **9 Oct 00Z**. White line: where Simon went. Coloured lines: five models.
2. Watch the 72-hour column: **AIFS 34 km off, IFS 119, GFS 206, HAFS-A 259.**
3. Click **Peak wind**: Simon reached **134 kt**; AIFS forecast **27 kt** at 72 h. Right place, wrong strength.
4. Open **Season scorecard**: track error down for AI, intensity bias further below zero.

| 2026 EPAC, 72 h, same 145 cases | AIFS (AI) | IFS | AIGFS (AI) | GFS |
|---|---|---|---|---|
| Mean track error, km | **89** | 114 | 121 | 143 |

<!-- _footer: "weather-ai demo/data/season.js (222 forecasts, 20 Jul to 28 Oct 2026), verified against NHC/JTWC TCVitals fixes, not yet the NHC best track: treat as preliminary. Backup: recorded walkthrough in the appendix." -->

<div class="clock">3:00 · 0:20</div>

<!--
3:00 to 3:20. Switch to the browser (pill: Season replay). Let the Simon replay play; point at the white line and the AIFS line staying with it. Say the four numbers in step 2. Click Peak wind and pause on the gap: 134 kt observed, AI around 27 to 42 kt. Then the scorecard tab for ten seconds. If the network fails, use the recorded walkthrough in the appendix.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Season replay ↗</a></div>

---

<!-- _class: embed -->

## In the slide: the season replay

<span class="tag">live</span> runs inside the slide · click into it to use it · the pill opens it full screen

<iframe src="../../demo/index.html" loading="lazy" title="In the slide: the season replay"></iframe>

<div class="clock">3:20 · 1:40</div>

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Season replay ↗</a></div>

<span data-pptx-link="https://nommsweymx.github.io/weather-ai/demo/index.html" data-pptx-label="Season replay" data-pptx-img="img/demo-replay.png"></span>

---

## What the forecast AI showed: AI for where, physics for how strong

![bg right:46% fit](../assets/demo-scorecard.png)

- **Track:** each AI model beat the physics model it was built from at every lead from 12 h on. AIFS had the best 72-hour track for 10 of 12 hurricanes.
- **Intensity:** at 48 h the AI models were **30 to 41 kt too weak**, physics about 20, the 2 km hurricane model HAFS-A **5**.
- **So:** hybrid, not replacement.

> **What it is:** a learned forecast engine, run on open weights and open data. **Why it matters:** where a storm goes decides staging three to five days out. **How an SA shows the value:** replay *their* storm on *their* coast, and show the scorecard, not the headline.

<!-- _footer: "weather-ai season.js: 48 h peak-wind bias AIFS −41, AIGFS −30, IFS −21, GFS −19, HAFS-A −5 kt." -->

<div class="clock">5:00 · 0:30</div>

<!--
5:00 to 5:30. Back to slides. One breath: AI won where, physics won how strong. Hold on "hybrid, not replacement". This is the first appearance of right tool, right time.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-eyewall.svg)

<div class="clock">5:30 · 0:45</div>

<!--
5:30 to 6:15. Why AI sees where but not how strong. Left: an idealized hurricane with Simon's 134 kt peak; the red square is the smallest feature a grid can really resolve, about seven grid lengths. Middle: what the grid sees. It steps from the 28 km AI grid (AIFS, GraphCast, AIGFS) to GFS, IFS and the 2 km HAFS nest. At 28 km the window is wider than the whole eye and eyewall, so the peak is averaged away; at 2 km the eyewall appears. Say clearly: this is an illustration, not model output; the real season numbers are bottom right of the chart. Right tool, right time.
-->

---

<!-- _class: lead -->

# 3 · Demo: the chat assistant

## Same question, three ways to answer it

<div class="clock">6:15 · stop 3 of 8</div>

---

## "Will it rain tomorrow?" Three paths, only one is a forecast

![w:720 center](../two-kinds-of-ai/graphics/askbot.svg)

Measured: in 117 frozen cases built from NWS alerts, an assistant **with no alert feed** gave implicit false reassurance in **37.7%** (26 of 69) of alert cases. Real alerts fixed it; a disclaimer did not.

<!-- _footer: "Sources: OpenAI cookbook and Anthropic tool-use docs (weather lookup examples); arXiv 2611.05290 (alerts replay)." -->

<div class="clock">6:15 · 0:45</div>

<!--
6:15 to 7:00. Path one: the model alone, a continuation of weather text. Path two: search, it relays someone else's forecast. Path three: a tool call, the number is the tool's. Read the 37.7% line slowly: the fix was wiring, not prompting.
-->

---

<!-- _class: demo -->

## Simulated: a chat assistant answers Simon three ways

<span class="tag sim">simulated</span> scripted assistant turns; the tool result in path three is the real output of `tools/ask.py`

| Scene | What the audience sees | Open |
|---|---|---|
| Path one: model alone | An honest refusal, or the danger: a confident guess | <a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=6&autoplay=0" target="_blank">Scene 6 ↗</a> |
| Path two: search | It points at the NHC and SMN advisories; skill belongs to the page | <a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=7&autoplay=0" target="_blank">Scene 7 ↗</a> |
| Path three: tool | `get_forecast_guidance(20E, 9 Oct 00Z, 72 h, Puerto Vallarta)` and the real table | <a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=8&autoplay=0" target="_blank">Scene 8 ↗</a> |

> **What it is:** a language model in front of the forecast, not instead of it. **Why it matters:** the same fluent sentence can come from a model, a web page or nothing at all. **How an SA shows the value:** ask the customer's chatbot owner "which path does yours take, and can you show me the trace?"

<div class="clock">7:00 · 0:15</div>

<!--
7:00 to 7:15. Open scene 6 (pill). Press space to play each scene; about 20 seconds each. Say plainly: the words are scripted to show the three documented paths; in scene 8 the table is real tool output. Close on "path three is the only one with numbers. Now let's load the data and make it live."
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=6&autoplay=0" target="_blank" rel="noopener">Season simulation ↗</a></div>

---

<!-- _class: embed -->

## In the slide: the season simulation, scenes 6 to 8

<span class="tag sim">simulated</span> runs inside the slide · click into it to use it · the pill opens it full screen

<iframe src="../two-kinds-of-ai/demo.html?scene=6&autoplay=0" loading="lazy" title="In the slide: the season simulation, scenes 6 to 8"></iframe>

<div class="clock">7:15 · 1:00</div>

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=6&autoplay=0" target="_blank" rel="noopener">Season simulation ↗</a></div>

<span data-pptx-link="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=6&autoplay=0" data-pptx-label="Season simulation" data-pptx-img="img/demo-simulation.png"></span>

---

<!-- _class: lead -->

# 4 · Demo: the chat assistant with the data loaded

## Ask the season: the language does the talking, the tools supply every number

<div class="clock">8:15 · stop 4 of 8</div>

---

<!-- _class: demo -->

## Live: Ask the season

<span class="tag">live</span> runs in the browser over the 2026 archive · <span class="tag rec">offline answerer by default</span> · real language model optional

Click the suggested questions in this order, and keep the **Tool trace** pane in view:

1. *Which model had the best track at 72 hours this season?* → `season_scorecard` → AIFS 89 km.
2. *What did each model forecast for Simon 72 hours out from 9 Oct 00Z?* → `forecast_guidance` → AIFS 34 km, 90 km from Puerto Vallarta.
3. *How strong did the models think Simon would be at 72 h?* → same tool, every model too weak.
4. *Will it rain tomorrow in Puerto Vallarta?* → **it declines**: the data is an archive, not a live forecast. Right tool, right time.
5. Untick **Data tools on** and ask about Simon again: path one, no data.

<!-- _footer: "Built-in mode: a keyword router and fixed templates, no language model, works offline. Connect a model: any OpenAI-compatible endpoint with tool calling (Ollama or RamaLama on a laptop, vLLM behind Models-as-a-Service on OpenShift AI). Rehearse your model first." -->

<div class="clock">8:15 · 0:20</div>

<!--
8:15 to 8:35. Open the pill. Say what mode it is in: "This first run has no language model at all; it routes the question to a tool and fills a template, so it can't invent a number." Ask 1, 2, 3, then 4 and pause on the refusal. If you rehearsed a model, click Connect a model, preset Ollama or RamaLama, and ask question 2 again: same tool call in the trace, the model's own sentences. Then untick data tools and ask once more to show path one live.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank" rel="noopener">Ask the season ↗</a></div>

---

<!-- _class: embed -->

## In the slide: Ask the season

<span class="tag">live</span> runs inside the slide · click into it to use it · the pill opens it full screen

<iframe src="chat.html" loading="lazy" title="In the slide: Ask the season"></iframe>

<div class="clock">8:35 · 1:40</div>

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank" rel="noopener">Ask the season ↗</a></div>

<span data-pptx-link="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" data-pptx-label="Ask the season" data-pptx-img="img/demo-ask.png"></span>

---

## How the chat assistant is wired: five tools, one archive, any model

```text
question ──► language model ──► tool call: forecast_guidance({storm:"Simon", lead_h:72, place:"Puerto Vallarta"})
                  ▲                         │  runs over demo/data/season.js (open NOAA + ECMWF output, scored)
                  └──── tool result (JSON) ◄┘
answer   ◄── sentences written by the model, numbers copied from the result, trace shown beside it
```

| Tool | Answers |
|---|---|
| `season_scorecard` | Which model was best on track, and how biased on strength, at a lead time |
| `forecast_guidance` | What each model said for one storm and cycle, its error, distance to a place |
| `closest_approach` · `storm_scorecard` · `list_storms` | How close, per-storm skill, what is in the archive |

> **What it is:** retrieval by tool call: the forecast model's output, relayed with a trace. **Why it matters:** the assistant becomes auditable; every number points at a result. **How an SA shows the value:** swap `season.js` for the customer's own data (cases, claims, tickets) and the pattern holds.

<div class="clock">10:15 · 0:30</div>

<!--
10:15 to 10:45. The diagram in one sentence: the model picks the tool and writes the words, the tool supplies the numbers. Same five tools whether the model is on this laptop or behind the MaaS gateway on OpenShift AI.
-->

---

<!-- _class: lead -->

# 5 · Small form factor

## The same thing on a laptop, a desk-side node and an edge box

<div class="clock">10:45 · stop 5 of 8</div>

---

## What runs where, honestly

| Job | Used to need | Now |
|---|---|---|
| **Make the starting state** (data assimilation) | Supercomputer | Still a supercomputer, at ECMWF and NOAA. Open data publishes the result |
| **Run a 10-day global AI forecast** | Hours on an HPC cluster | **AIFS, ~1 GB of weights**: about 2.5 min on one A100; runs on a laptop GPU, slowly on CPU |
| **Compare models and verify a season** | A research group | **A laptop container:** 30 to 60 min for the season, ~3 min for one storm |
| **Ask questions of it in plain language** | A hosted chatbot | **A small model on the laptop** (RamaLama or Podman AI Lab) calling the same five tools |
| **Serve it to decision makers** | A data centre | A Route on OpenShift, or MicroShift at the edge |

The laptop doesn't replace the supercomputer. It removes the queue between a new forecast and a decision.

<!-- _footer: "Sources: ECMWF AIFS model card; Hugging Face AIFS-single-2.0-on-all-GPUs README; weather-ai README; Red Hat blog “Run containerized AI models locally with RamaLama”; Podman AI Lab product page." -->

<div class="clock">10:45 · 0:45</div>

<!--
10:45 to 11:30. One row at a time, but fast. The new row is the fourth: the chat assistant you just saw can run with a small local model, no cloud account. Data assimilation stays on the supercomputer: say that, it keeps you honest.
-->

---

## On a laptop: replay, forecast and chat with Red Hat tools

![bg right:50% fit](../assets/laptop-session.gif)

```bash
# 1 · Replay and score a storm (no GPU)
podman build -t wx-demo -f Containerfile .
podman run --rm -p 8080:8080 wx-demo
# 2 · The query tool the chat calls
python3 tools/ask.py --scorecard
# 3 · A local language model, OpenAI-compatible API
ramalama serve <a tool-calling model>
#    then: Ask the season → Connect a model
#    → preset RamaLama (localhost:8080/v1)
```

<span class="tag rec">recording</span> mock session: commands are real, output shortened; the verification numbers are the demo's own.

<span data-pptx-video="../assets/laptop-session.mp4" data-pptx-poster="img/poster-laptop.png" data-pptx-box="right"></span>

<!-- _footer: "weather-ai README and tools/ask.py; RamaLama (github.com/containers/ramalama). Pick and rehearse a model that supports tool calling before the talk." -->

<div class="clock">11:30 · 1:00</div>

<!--
11:30 to 12:30. Let the recording loop on the right. Read the three steps. If you have the laptop on the network-free table: run step 2 live in a terminal, it prints the scorecard in a second. The point is not the commands; it is that nothing here needed a cluster or a cloud account.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/index.html#laptop" target="_blank" rel="noopener">Laptop demo ↗</a></div>

---

<!-- _class: small -->

## From a laptop to an edge box: the hardware, in four tiers

| Tier | Runs | Minimum | Recommended |
|---|---|---|---|
| 1 · Laptop | Demo page offline, Podman container, AIFS on CPU or GPU, a small chat model | 16 GB RAM; OpenShift Local needs 4 cores and 10.5 GB free | 32 GB RAM, Apple silicon or an NVIDIA GPU |
| 2 · Single-node OpenShift | Full OpenShift demo | 4 vCPU, 16 GB, 120 GB | 8–16 cores, 32–64 GB, 500 GB NVMe |
| 3 · Edge site | MicroShift, last forecast, local alerts | 2 cores, 2 GB, 10 GB | Fanless box, 4 cores, 8 GB, UPS, LTE or satellite |
| 4 · AI model node | AIFS ensemble with OpenShift AI | 24 GB GPU (chunked) | 48 GB L40S or 80 GB A100/H100 |

The demos in this talk need no GPU.

> **What it is:** the same container image from a backpack to a cluster to a site with no link. **Why it matters:** the network fails exactly when the storm arrives; the forecast has to be where the decision is. **How an SA shows the value:** run tier 1 in the meeting, then map tiers 2 to 4 onto the customer's estate.

<!-- _footer: "Sources: Red Hat single-node OpenShift docs (minimum profile); MicroShift docs; ECMWF aifs-ens-1.0 card; OpenShift Local 2.44 docs." -->

<div class="clock">12:30 · 0:45</div>

<!--
12:30 to 13:15. Point at tier 3: two cores and two gigabytes. That is a forecast cache at a port or a clinic. Then the SA line.
-->

---

<!-- _class: lead -->

# 6 · Scale is true for systems too

## Right tool, right time, right size

<div class="clock">13:15 · stop 6 of 8</div>

---

<!-- _class: hero -->

![w:1200](../assets/hero-zoomout.svg)

<div class="clock">13:15 · 1:00</div>

<!--
13:15 to 14:15. The hinge of the talk. The animation starts on the two kinds of AI you just saw, the forecast model and the chat assistant calling it, side by side on OpenShift AI. Then it zooms out: that pair sits in a data centre, fed by open data and burst capacity in the cloud, pushing forecasts to laptops, ports and ships at the edge. One platform under both halves: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible, ACM. "Everything so far was the first half. Now the systems."
-->

---

## In the atmosphere, the scale of the question picks the tool

![w:820 center](../two-kinds-of-ai/graphics/wxscales.svg)

<!-- _footer: "Season figures: weather-ai season.js. Scales and tools: ECMWF Newsletter 187; NOAA HAFS (SCN 23-60); NWS tornado guidance. Full list in the Two kinds of AI companion note." -->

<div class="clock">14:15 · 0:30</div>

<!--
14:15 to 14:45. A grid only resolves what is many times wider than its spacing. Steering flow: thousands of kilometres, any global grid, AI wins. Inner core: tens of kilometres, a 2 km nest, physics wins. Tornado: hundreds of metres, radar and a forecaster. Three scales, three tools, one person deciding.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-scale.svg)

<div class="clock">14:45 · 1:00</div>

<!--
14:45 to 15:45. The turn of the talk. The same rule holds for systems and solutions. One storm and one analyst: a laptop. Their storm and their sites: a desk-side node. Every cycle for many users: a cluster with OpenShift AI, the forecast model on KServe, the language model on vLLM behind Models-as-a-Service with quotas and showback. The site where the link fails: MicroShift. Read the black bar. That is right tool, right time, right size.
-->

---

<!-- _class: small -->

## The right tool at the right time: four rungs, one platform

![bg right:48% fit](../two-kinds-of-ai/graphics/wxladder.svg)

- **Data:** observations. Without the analysis there is no AI forecast either.
- **Information:** the forecast model, physics or learned, scored daily.
- **Knowledge:** the language model, grounded on the forecast, explaining and routing.
- **Judgement:** the forecaster. NHC on whether AI replaces them: "a resounding 'no'".

The failure mode: letting the knowledge rung invent the information rung.

> **What it is:** a chain, forecast model to language model to person, never the reverse. **Why it matters:** each rung has its own scale, hardware and governance. **How an SA shows the value:** draw the four rungs on the customer's whiteboard and ask which ones they own today.

<!-- _footer: "Source: NWS, “AI in hurricane forecasting” (2 Nov 2026); arXiv 2608.24954 (LLMs on NWS forecast discussions)." -->

<div class="clock">15:45 · 0:30</div>

<!--
15:45 to 16:15. Four rungs. The chat assistant is a great knowledge rung and a terrible information rung. The platform's job is to keep each one in its lane and log who called what.
-->

---

<!-- _class: lead -->

# 7 · Other territories

## Every account that acts before landfall, and every mission with its own weather

> These are **discovery ideas** to test with each account, not claims about what agencies do today.

<div class="clock">16:15 · stop 7 of 8</div>

---

<!-- _class: hero -->

![w:1200](../assets/hero-accounts.svg)

<div class="clock">16:15 · 1:00</div>

<!--
16:15 to 17:15. Beyond NOAA. Fed Civ: FEMA staging, Trudy at 96 hours, AI 20 km off, physics about 460. LEJ: Bureau of Prisons evacuations, USCG port conditions. Financials: IRS relief and contact-centre surge after declarations. Each has a first bite. Say "discovery idea" out loud at least once.
-->

---

<!-- _class: small -->

## Every mission has a steering current and a tornado

![bg right:50% fit](../two-kinds-of-ai/graphics/wxaccounts.svg)

- **Steering current:** the slow, broad signal a predictive model can forecast: filing-season load, claims volume, demand by place and season.
- **Tornado:** the fast, rare event that needs a detector and a person on duty: one incident, one network moving money, one tip.
- **Same platform rules:** both kinds of model on one cluster, the detector's output as guidance, the decision logged with what it rested on.

> **What it is:** the weather pattern, applied to returns, claims, cases and logs. **Why it matters:** the account already has both scales and usually one tool for both. **How an SA shows the value:** ask "what is your steering current, and what is your tornado?", then show which footprint and which AI fits each.

<!-- _footer: "Discovery ideas, not agency practice. Provenance and monitoring language: NOAA NAO 216-128 (AI in NOAA). Tax examples: Red Hat AI for Intelligent Tax Administration kit." -->

<div class="clock">17:15 · 1:00</div>

<!--
17:15 to 18:15. Bring it home for the non-weather accounts. Every mission has a steering current and a tornado. Two questions for the customer, and you have a discovery conversation, not a weather lecture.
-->

---

<!-- _class: lead -->

# 8 · Takeaways

1. **There are two kinds of AI.** Forecast models predict the world and get scored daily; chat assistants predict words and need a forecast behind them.
2. **AI won where, physics won how strong.** 2026 Pacific, 72 h: AIFS 89 km vs IFS 114. Hybrid, not replacement.
3. **A chat assistant is only as good as the tool it calls.** Load the data, show the trace, let it decline what it cannot know.
4. **It fits on a laptop.** Replay, forecast and chat run in Red Hat containers, then move unchanged to OpenShift and the edge.
5. **Scale picks the tool and the platform.** Right tool, right time, right size, for every account with its own weather.

<div class="clock">18:15 · 1:30</div>

<!--
18:15 to 19:45. Read the five bold phrases only. Then: "Tomorrow, open the Ask the season page with a customer and ask it three questions. That is the whole demo." Leave 15 seconds for one question.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank" rel="noopener">Ask the season ↗</a><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/takeaways.html" target="_blank" rel="noopener">Takeaways card ↗</a></div>

---

<!-- _class: small -->

## Leave-behind: every demo in this talk

| Stop | Demo | Kind | Open |
|---|---|---|---|
| 2 | Physics vs AI, all 12 hurricanes of 2026 | Live | <a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank">Season replay ↗</a> |
| 3 | A chat assistant three ways | Simulated | <a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=6&autoplay=0" target="_blank">Season simulation ↗</a> |
| 4 | Ask the season: a chat assistant with the data loaded | Live | <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank">Ask the season ↗</a> |
| 5 | Laptop session and commands | Recording | <a href="https://nommsweymx.github.io/weather-ai/index.html#laptop" target="_blank">Laptop ↗</a> |
| 5 | OpenShift in six commands | Live or recording | <a href="https://nommsweymx.github.io/weather-ai/index.html#openshift" target="_blank">OpenShift ↗</a> |
| 6 | Two kinds of AI: companion note, every source | Read | <a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/companion.html" target="_blank">Companion ↗</a> |
| 7 | Accounts: bites, pod use cases, cost of doing nothing | Read | <a href="https://nommsweymx.github.io/weather-ai/landing.html#bites" target="_blank">Landing ↗</a> |
| All | This deck as PowerPoint · the twelve hero graphics alone | Download | <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/right-tool-20.pptx">Deck .pptx ↗</a> · <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/hero-graphics.pptx">Heroes .pptx ↗</a> |
| Backup | Two-minute recorded walkthrough if the network fails | Recording | <a href="https://nommsweymx.github.io/weather-ai/presentation/media/ai-weather-demo-walkthrough.mp4" target="_blank">Video ↗</a> |

# Questions?

<div class="clock">19:45 · 0:15 spare</div>

---

<!-- _class: lead -->

# Appendix · backup

---

<!-- _class: lead -->

# Appendix · the hero graphics

## Twelve full-slide graphics, one per slide, for reuse in any deck

> Download this deck as PowerPoint: <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/right-tool-20.pptx">right-tool-20.pptx</a> · the hero graphics alone: <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/hero-graphics.pptx">hero-graphics.pptx</a>

---

<!-- _class: hero -->

![w:1200](../assets/hero-route20.svg)

<!--
Hero 1 of 12 · hero-route20.svg · This talk on one page: eight stops, the clock, the demos.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-two-ai.svg)

<!--
Hero 2 of 12 · hero-two-ai.svg · Two ways to forecast: physics solves the equations, AI recalls a learned jump.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-scale.svg)

<!--
Hero 3 of 12 · hero-scale.svg · Scale picks the tool, in the sky and in the data centre.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-eyewall.svg)

<!--
Hero 4 of 12 · hero-eyewall.svg · The grid window: why AI sees where, but not how strong (animated).
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-zoomout.svg)

<!--
Hero 5 of 12 · hero-zoomout.svg · Zoom out: one platform from the edge to the cloud (animated).
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-accounts.svg)

<!--
Hero 6 of 12 · hero-accounts.svg · One forecast service, every account that acts before landfall (discovery ideas).
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-talk.svg)

<!--
Hero 7 of 12 · hero-talk.svg · The long talk, Forecasting the storm, on one page.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-value.svg)

<!--
Hero 8 of 12 · hero-value.svg · Land it: what a better track is worth.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-system.svg)

<!--
Hero 9 of 12 · hero-system.svg · One forecast service, from satellite to decision, with the Red Hat platform under it.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-demo.svg)

<!--
Hero 10 of 12 · hero-demo.svg · The demo, on one page.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-bites.svg)

<!--
Hero 11 of 12 · hero-bites.svg · Bite by bite: the five-step adoption path.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-showcase.svg)

<!--
Hero 12 of 12 · hero-showcase.svg · Solution Showcase: 15 takeaways.
-->

---

## Backup: the recorded walkthrough

<video src="../media/ai-weather-demo-walkthrough.mp4" controls width="820" style="display:block;margin:0 auto"></video>

<span data-pptx-video="../media/ai-weather-demo-walkthrough.mp4" data-pptx-poster="img/poster-walkthrough.png" data-pptx-box="center"></span>

<span class="tag rec">recording</span> two minutes, silent. Use it if the season replay will not load.

---

## Backup: Simon, Trudy and Vance in one table

| Storm, forecast made | Lead | Best AI | Physics | Outcome |
|---|---|---|---|---|
| Simon, 9 Oct 00Z | 72 h | AIFS **34 km** | IFS 119, GFS 206, HAFS-A 259 | AI held it off Cabo Corrientes |
| Trudy, 14 Oct 00Z | 96 h | AIGFS **20 km** | IFS 457, GFS 478, HAFS-A 465 | AI saw it slide past |
| Vance, 24 Oct 12Z | 96 h | AIFS **189 km** | IFS 369, GFS 582 | everyone too far east; AI least wrong |

One forecast cycle per storm, verified against NHC/JTWC TCVitals fixes. Preliminary until the NHC Tropical Cyclone Reports are out. Each row is reproducible in **Ask the season**.

<!-- _footer: "weather-ai demo/data/season.js via tools/ask.py and the Ask the season page." -->
