---
marp: true
title: "Will it rain tomorrow? Forecasting the Storm"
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
  .stamp { position: absolute; right: 70px; bottom: 70px; width: 560px; transform: rotate(-9deg); border: 6px double #ff3b3b; border-radius: 14px; padding: 14px 20px; color: #ff4d4d; font: 600 17px/1.35 'Red Hat Text', sans-serif; text-align: center; background: rgba(21,21,21,.55); box-shadow: 0 0 0 3px rgba(255,59,59,.35); opacity: .93; }
  .stamp b { display: block; font: 900 30px/1.1 'Red Hat Display', sans-serif; letter-spacing: .06em; text-transform: uppercase; margin-bottom: 6px; }
  .chain { display: flex; gap: 10px; margin: 10px 0 14px; } .chain div { flex: 1; border: 2px solid #151515; border-radius: 6px; padding: 10px 12px; font-size: 16px; line-height: 1.3; }
  .chain b { display: block; font: 700 19px 'Red Hat Display', sans-serif; margin-bottom: 4px; } .chain div.end { background: #EE0000; border-color: #EE0000; color: #fff; } .chain div.end b { color: #fff; }
  section.demo h2 { border-color: #5e40be; }
  .clock { display: none; }
  section.lead .clock { color: #c7c7c7; }
  .stopbox { position: absolute; right: 64px; top: 50%; transform: translateY(-50%); width: 250px; z-index: 4; }
  .stopbox img { width: 100%; display: block; }
  section.lead:has(.stopbox) { padding-right: 360px; }
  .tag { display: inline-block; font: 700 12px "Red Hat Text", sans-serif; padding: 2px 8px; border-radius: 999px; border: 1px solid #3d7317; color: #3d7317; margin-right: 6px; }
  .tag.sim { border-color: #c46100; color: #c46100; }
  .tag.rec { border-color: #6A6E73; color: #6A6E73; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Will it rain tomorrow?

## Forecasting the Storm

### Two kinds of AI in weather forecasting, a demo of each, a chat assistant with the data loaded, and what it means for the systems we sell

**Brad Michael Scalio** · Solution Architecture · December 2026 · 20 minutes

> Every section ends with **What it is**, **Why it matters** and **How an account SA shows the value**. Demo slides carry a red pill at the top right that opens the demo; the tags say what is **live**, **simulated** or **recorded**.

<div class="stamp"><b>This presentation is certified - not made by AI -</b>while it's about AI, and AI assisted in graphic generation (thanks Robert), it uses the right tool at the right time and sometimes the biggest tools are us.</div>

<div class="clock">0:00 · 0:15</div>

<!--
0:00 to 0:15. One sentence: "Today I'll show you that there are two very different things we call AI in weather, show you each one working, and then show you why picking the right one, at the right size, is the job of the people in this room."
-->

<!--
TALK TRACK · THESIS: Two kinds of AI. Right tool, right time, right size. A human makes the call.

Say: Hi everyone, I'm Brad Michael Scalio, and today is about two very different things we both call AI, shown working, on one real hurricane season. And yes, read the stamp: certified not made by AI. AI helped with the graphics, thanks Robert. The rest of the bad decisions are all mine.

Bridge: The promise: two AIs, real demos, a job for SAs. Next, the route: eight stops and a clock.

Light touch: Twenty minutes, two kinds of AI and zero org charts. I checked twice.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-route20.svg)

<div class="clock">0:15 · 0:15</div>

<!--
0:15 to 0:30. The route on one page. Eight stops, four of them demos (pink). Read the black bar aloud: "Will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision?" That question carries the whole talk.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank" rel="noopener">Ask the season ↗</a><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Season replay ↗</a></div>

<!--
TALK TRACK · DEMO: POINT. The launch buttons are for later. Opening a tab now costs 20 seconds and the room's attention.

Say: Eight stops, four demos. One question carries all of it: will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision? Hold on to that question. And watch for these boxes: each one comes back on its section title, so you always know where we are.

Bridge: That question comes back in stop 4, when the chat assistant politely refuses to answer it. Next, how the stops connect.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-connect.svg)

<div class="clock">0:30 · 0:30</div>

<!--
0:30 to 1:00. How it all connects. Top: the use case, the 2026 eastern Pacific season and Hurricane Simon. Middle: one scored data file, 222 forecasts from 5 models, built once. Pink: the four demos all read that same file (season replay, chatbot examples, Ask the season, small form factor). Grey band: the same platform from edge to cloud. Then other territories and takeaways.
-->

<!--
TALK TRACK · ★ HIGHLIGHT: The map. If the room only remembers one picture, make it this one.

Say: Here's the whole talk on one page. Top: one use case, the 2026 eastern Pacific hurricane season and Hurricane Simon off Puerto Vallarta. Under it: one scored data file, 222 forecasts from five models, checked against where the storms actually went. Every pink box is a demo, and every demo reads that same file: the season replay, the chatbot examples, Ask the season, and the laptop. The grey band is the same platform from edge to data centre to cloud. Thesis: two kinds of AI, right tool, right time, right size, and a human makes the call.

Bridge: Now, stop 1. Watch for the stop box on each section title: it is the same box as on the route.

Light touch: If you only photograph one slide today, make it this one. Phones up, I'll wait two seconds.
-->

---

<!-- _class: lead -->

# 1 · Two kinds of AI

## One predicts the atmosphere. One predicts the next word.

<div class="stopbox"><img src="../assets/stop-1.svg" alt="Stop 1 of 8, as on the route slide"></div>

<div class="clock">1:00 · stop 1 of 8</div>

<!--
TALK TRACK · Say: Quick show of hands: who has used a chatbot this week? Keep it up if you've used an AI weather model. Right, that gap is the talk. Physics models solve the equations, hours on a supercomputer. AI forecast models, GraphCast, AIFS, AIGFS, learned the six-hour jump from 40-plus years of past weather and do it in minutes on one GPU. Same observations in. And along the bottom: a graph neural network is not a chatbot.

Bridge: That is the forecasting AI. Next, side by side with the chat kind.

Light touch: Training took a week on 64 GPUs; running it takes minutes on one. The only thing in IT that gets faster after the project ends.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-two-ai.svg)

<div class="clock">1:00 · 1:00</div>

<!--
1:00 to 2:00. The forecast kind first. Physics models solve the equations, hours on a supercomputer. The AI forecast models (Google DeepMind's GraphCast and WeatherNext, ECMWF's AIFS, NOAA's AIGFS built on GraphCast) learned the six-hour jump from 40-plus years of past weather and recall it in minutes on one GPU. Both start from the same observations. Bottom row: a graph neural network is not a chatbot. Same idea, predict the next step, very different step.
-->

<!--
TALK TRACK · Continues "Two ways to forecast" from slide 4.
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

<div class="clock">2:00 · 1:15</div>

<!--
2:00 to 3:15. Walk the table on the right, top to bottom, but only read three rows aloud: predicts, scored, fails by. The forecast model gets a report card every day; the chat assistant does not. Land the one-liner: predictive gives a number, generative gives language. Then: "Let me show you each one."
-->

<!--
TALK TRACK · ★ HIGHLIGHT: The line people quote back: measurably wrong vs fluently wrong.

Say: Read three rows only: predicts, scored, fails by. "The forecast model gets a report card every single day against what actually happened. The chat assistant gets no report card. When the forecast is wrong, you can measure it. When the chat assistant is wrong, it sounds fantastic. Predictive gives you a number. Generative gives you language."

Bridge: "Let me show you each one working." Go to the season replay.

Light touch: One is measurably wrong. The other is fluently wrong. I've managed both kinds of engineer.
-->

---

<!-- _class: lead -->

# 2 · Demo: the forecast AI

## Twelve hurricanes, five models, every forecast scored

<div class="stopbox"><img src="../assets/stop-2.svg" alt="Stop 2 of 8, as on the route slide"></div>

<div class="clock">3:15 · stop 2 of 8</div>

<!--
TALK TRACK · ★ HIGHLIGHT: The proof. Real forecasts, scored against reality, AI beating physics on track.

DEMO: OPEN. Use the copy embedded in slide 9. It is static files on Pages, so the risk is low, and it is the proof everything else leans on. If it will not load, jump to the backup recording.

Say: All twelve hurricanes of the 2026 eastern Pacific. Five models forecast each one, and every forecast is scored against where the storm really went. This is Simon, forecast made 9 October. The white line is reality. At 72 hours: AIFS 34 kilometres off. The European physics model 119. GFS 206. Now click Peak wind. Simon hit 134 knots; AIFS said 27. Right place, wrong strength. Hold that thought.

Bridge: First AI, running. Next: why it nails where and misses strength.

Light touch: 34 kilometres after three days. My GPS has done worse in a parking garage.
-->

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

<div class="clock">3:15 · 0:20</div>

<!--
3:15 to 3:35. Switch to the browser (pill: Season replay). Let the Simon replay play; point at the white line and the AIFS line staying with it. Say the four numbers in step 2. Click Peak wind and pause on the gap: 134 kt observed, AI around 27 to 42 kt. Then the scorecard tab for ten seconds. If the network fails, use the recorded walkthrough in the appendix.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Season replay ↗</a></div>

<!--
TALK TRACK · Continues "Live: replay Hurricane Simon" from slide 7.
-->

---

<!-- _class: embed -->

## In the slide: the season replay

<span class="tag">live</span> runs inside the slide · click into it to use it · the pill opens it full screen

<iframe src="../../demo/index.html" loading="lazy" title="In the slide: the season replay"></iframe>

<div class="clock">3:35 · 1:40</div>

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/demo/index.html" target="_blank" rel="noopener">Season replay ↗</a></div>

<span data-pptx-link="https://nommsweymx.github.io/weather-ai/demo/index.html" data-pptx-label="Season replay" data-pptx-img="img/demo-replay.png"></span>

<!--
TALK TRACK · Continues "Live: replay Hurricane Simon" from slide 7.
-->

---

## What the forecast AI showed: AI for where, physics for how strong

![bg right:46% fit](../assets/demo-scorecard.png)

- **Track:** each AI model beat the physics model it was built from at every lead from 12 h on. AIFS had the best 72-hour track for 10 of 12 hurricanes.
- **Intensity:** at 48 h the AI models were **30 to 41 kt too weak**, physics about 20, the 2 km hurricane model HAFS-A **5**.
- **So:** hybrid, not replacement.

> **What it is:** a learned forecast engine, run on open weights and open data. **Why it matters:** where a storm goes decides staging three to five days out. **How an SA shows the value:** replay *their* storm on *their* coast, and show the scorecard, not the headline.

<!-- _footer: "weather-ai season.js: 48 h peak-wind bias AIFS −41, AIGFS −30, IFS −21, GFS −19, HAFS-A −5 kt." -->

<div class="clock">5:15 · 0:30</div>

<!--
5:15 to 5:45. Back to slides. One breath: AI won where, physics won how strong. Hold on "hybrid, not replacement". This is the first appearance of right tool, right time.
-->

<!--
TALK TRACK · Say: Whole season, same story. Track: AI wins; AIFS 89 kilometres at 72 hours against 114 for the physics model it was built beside. Strength: AI loses, 30 to 41 knots too weak at 48 hours. So it's hybrid, not replacement. Anyone who tells you AI replaced the forecaster this year didn't look at the intensity column.

Bridge: Now the why, in three slides: the eyewall, the steering, both side by side.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-eyewall.svg)

<span data-pptx-video="../media/hero-eyewall.mp4" data-pptx-poster="../media/hero-eyewall-poster.png" data-pptx-box="full"></span>

<div class="clock">5:45 · 0:45</div>

<!--
5:45 to 6:30. Why AI sees where but not how strong. Left: an idealized hurricane with Simon's 134 kt peak; the red square is the smallest feature a grid can really resolve, about seven grid lengths. Middle: what the grid sees. It steps from the 28 km AI grid (AIFS, GraphCast, AIGFS) to GFS, IFS and the 2 km HAFS nest. At 28 km the window is wider than the whole eye and eyewall, so the peak is averaged away; at 2 km the eyewall appears. Say clearly: this is an illustration, not model output; the real season numbers are bottom right of the chart. Right tool, right time.
-->

<!--
TALK TRACK · DEMO: PLAY. Animated graphic, not a demo. Let it loop once while you talk; do not wait for it.

Say: Why it misses strength. A model only sees features several grid boxes wide; the red square is that window. On the 28-kilometre AI grid, the window is wider than the whole eyewall, so the peak gets averaged away. Watch it step down to 2 kilometres, the hurricane model's nest, and the eyewall appears. Idealized storm, an illustration, not model output; the real numbers are on the right.

Bridge: Scale shows up here for the first time. It comes back in stop 6 for systems.

Light touch: Through a 28-kilometre box, a Category 4 eyewall looks like a stiff breeze. It's the weather version of a 240p video call.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-steering.svg)

<span data-pptx-video="../media/hero-steering.mp4" data-pptx-poster="../media/hero-steering-poster.png" data-pptx-box="full"></span>

<div class="clock">6:30 · 0:30</div>

<!--
6:30 to 7:00. The other half of the scale story. A hurricane is carried by the flow around a ridge thousands of kilometres wide; watch the storm ride it. The purple box is the 28 km AI grid window, about 200 km. The ridge is some fifteen windows wide, so every global grid, AI or physics, sees the steering. The eyewall, about 30 km, fits inside one window, which is why only the 2 km nest gets the strength. So the grid cannot be why AI won the track. Illustration, typical sizes, not Simon's analysis.
-->

<!--
TALK TRACK · DEMO: PLAY. Animated graphic. One loop is enough.

Say: Now why it nails the track. A hurricane doesn't steer itself; it's carried by a ridge thousands of kilometres wide. The purple box is the AI grid's window, about 200 kilometres. The ridge is some fifteen windows wide. Every global model, AI or physics, can see the river. Only the 2 kilometre nest can see the eyewall.

Bridge: If every grid sees the steering, the grid cannot explain why AI won. Next slide tests that.

Light touch: The hurricane is a cork in a river. The AI didn't need a better microscope; it needed a better map of the river.
-->

---

<!-- _class: small -->

## Grid spacing wins the eyewall, not the steering: both comparisons

| Model | Native grid | Same analysis as | STEERING: 72 h track error, season | EYEWALL: 48 h peak-wind bias, season | Simon 9 Oct 00Z + 48 h: track error · peak wind (observed 130 kt) |
|---|---|---|---|---|---|
| **AIFS** AI | ~31 km | IFS | **89 km** | −41 kt | 48 km · 40 kt |
| IFS physics | ~9 km | AIFS | 114 km | −21 kt | 79 km · 54 kt |
| **AIGFS** AI | 0.25° | GFS | **121 km** | −30 kt | 73 km · 55 kt |
| GFS physics | ~13 km | AIGFS | 143 km | −19 kt | 163 km · 80 kt |
| HAFS-A physics | 2 km nest | GFS | not in this sample | **−5 kt** | 95 km · **110 kt** |

- **Steering is not about the grid:** each AI model beat the physics model that starts from the same analysis, on a grid about three times coarser, and the 2 km nest was not the best on track. That win is the learning: 40-plus years of ERA5 on how ridges and troughs move.
- **The eyewall is about the grid:** strength bias shrinks as the grid shrinks, from −41 and −30 kt on the AI grids to about −20 for physics and −5 at 2 km. For Simon near its peak, HAFS-A said 110 kt and AIFS 40.
- **Caveats:** one season, one tracker, everything scored on 0.25° output.

> **What it is:** a like-for-like test of both questions: same starting data, different engine and grid. **Why it matters:** a bigger supercomputer buys the eyewall, not the track. **How an SA shows the value:** read the two upper-case columns side by side.

<!-- _footer: "weather-ai season.js via tools/ask.py. Grids: AIFS N320 (arXiv 2406.01465), AIGFS 0.25° (Unidata), GFS ~13 km, IFS ~9 km. Finer grid vs track: GFDL T-SHiELD (2023)." -->

<div class="clock">7:00 · 0:45</div>

<!--
7:00 to 7:45. Two columns, two answers. Steering: AIFS 89 against IFS 114, AIGFS 121 against GFS 143, same starting data, coarser AI grid, so the track win is the learning, not the spacing. Eyewall: the bias shrinks with the grid, about −41 and −30 kt for AI, −20 for physics, −5 for the 2 km nest; Simon near its peak, HAFS-A 110 kt against AIFS 40 for an observed 130. GFDL found going to 3 km can even hurt the track when convection runs wild. Caveats out loud: one season, our own tracker.
-->

<!--
TALK TRACK · ★ HIGHLIGHT: The "it's not just the grid" argument. Steering and eyewall, both columns.

Say: Two columns, two answers. Steering: AIFS and IFS start from the same analysis. AIFS 89 kilometres, IFS 114, on a grid three times coarser. AIGFS against GFS, 121 against 143. The 2 kilometre nest wasn't best on track either. So the track win is learning: four decades of how big patterns move. Eyewall: here the grid wins. Strength bias about minus 40 knots on AI grids, minus 20 for physics, minus 5 at 2 kilometres. Simon near peak: HAFS-A 110 knots, AIFS 40, observed 130. One season, our own tracker, say that out loud.

Bridge: The grid buys the eyewall; the learning buys the steering. Next: what that learning cost.

Light touch: A bigger supercomputer buys you a sharper eyewall. It doesn't buy you a better sense of direction. I've met people like that.
-->

---

## Not just the grid: the cost was paid once, up front

| | Physics forecast model (IFS, GFS) | AI forecast model (AIFS) |
|---|---|---|
| **How it learns the atmosphere** | Equations and tuning, built up by people over decades | About **one week on 64 A100 GPUs**, from 40-plus years of ERA5 reanalysis |
| **Each 10-day forecast** | Hours on a supercomputer, on the order of 1,000 CPUs | About **2.5 minutes on one A100**, input and output included |
| **Where it can run** | A national centre | One GPU: OpenShift AI, a desk-side node, a laptop GPU, slowly on CPU |
| **What it still needs** | An analysis from data assimilation | **The same analysis**: the AI does not replace the observing system |

- The training bill is paid once, by ECMWF and NOAA. Every forecast after that is minutes, so you can run more of them, re-run them, verify them every day and move them closer to the decision.
- That is the bridge to the rest of the talk: once the forecast is cheap, the question is which tool, at what size, where.

> **What it is:** a model whose cost is front-loaded into training. **Why it matters:** cheap inference makes AI forecasts deployable anywhere a GPU or container runs. **How an SA shows the value:** ask "how many forecasts would you run if each one took two minutes?"

<!-- _footer: "AIFS: training ~1 week on 64 A100 (40 GB), 10-day forecast ~2 min 30 s on one A100 (Lang et al., arXiv 2406.01465). Physics cost: O(1000) CPUs, same paper's introduction." -->

<div class="clock">7:45 · 0:30</div>

<!--
7:45 to 8:15. One line per row. Physics: knowledge built by people over decades, paid for again on every run. AI: about a week of training on 64 GPUs, then two and a half minutes per forecast on one. The bill is paid up front. And be honest on the last row: both still start from the same analysis, so the observing system and data assimilation matter as much as ever.
-->

<!--
TALK TRACK · Say: Physics: knowledge built by people over decades, and you pay again on every run, on a supercomputer. AI: about a week on 64 GPUs, paid once by ECMWF, then about two and a half minutes a forecast on one GPU. And the honest row: both still start from the same analysis, so the observing system matters as much as ever.

Bridge: Cheap forecasts turn 'can we afford to run it?' into 'where should it run?'. That's the second half. First, the other AI.

Light touch: It's a gym membership that actually works: all the pain up front, then you just show up for two and a half minutes.
-->

---

<!-- _class: lead -->

# 3 · Demo: the chat assistant

## Same question, three ways to answer it

<div class="stopbox"><img src="../assets/stop-3.svg" alt="Stop 3 of 8, as on the route slide"></div>

<div class="clock">8:15 · stop 3 of 8</div>

<!--
TALK TRACK · Say: The other AI. Ask a chat assistant 'will it rain tomorrow?' and it has three ways to answer. Alone, it writes weather-shaped text. With search, it relays someone else's forecast. With a tool, the numbers come from the tool. One study replayed 117 cases built from real weather alerts: with no alert feed, the assistant gave false reassurance in 37.7 percent of the alert cases. Real data fixed it. A disclaimer did not.

Bridge: Next: all three paths, played on Simon.

Light touch: Path one is my uncle at Thanksgiving: confident, fluent, and has never once looked at a radar.
-->

---

## "Will it rain tomorrow?" Three paths, only one is a forecast

![w:720 center](../two-kinds-of-ai/graphics/askbot.svg)

Measured: in 117 frozen cases built from NWS alerts, an assistant **with no alert feed** gave implicit false reassurance in **37.7%** (26 of 69) of alert cases. Real alerts fixed it; a disclaimer did not.

<!-- _footer: "Sources: OpenAI cookbook and Anthropic tool-use docs (weather lookup examples); arXiv 2611.05290 (alerts replay)." -->

<div class="clock">8:15 · 0:45</div>

<!--
8:15 to 9:00. Path one: the model alone, a continuation of weather text. Path two: search, it relays someone else's forecast. Path three: a tool call, the number is the tool's. Read the 37.7% line slowly: the fix was wiring, not prompting.
-->

<!--
TALK TRACK · Continues "Three paths, only one is a forecast" from slide 15.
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

<div class="clock">9:00 · 0:15</div>

<!--
9:00 to 9:15. Open scene 6 (pill). Press space to play each scene; about 20 seconds each. Say plainly: the words are scripted to show the three documented paths; in scene 8 the table is real tool output. Close on "path three is the only one with numbers. Now let's load the data and make it live."
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=6&autoplay=0" target="_blank" rel="noopener">Season simulation ↗</a></div>

<!--
TALK TRACK · DEMO: PLAY. Scripted simulation in slide 18. Play scene 6 to 8 (about 20 seconds each). Behind schedule? Skip to scene 8 and point at the real tool table.

Say: Play scenes 6, 7 and 8. "The words are scripted to show the three documented paths. In scene 8 the table is real tool output. Only path three gives you numbers you could send a truck on."

Bridge: "So let's load the data for real."

Light touch: If someone asks "is this scripted?": "Yes, and it says so on the screen. Unlike most demos."
-->

---

<!-- _class: embed -->

## In the slide: the season simulation, scenes 6 to 8

<span class="tag sim">simulated</span> runs inside the slide · click into it to use it · the pill opens it full screen

<iframe src="../two-kinds-of-ai/demo.html?scene=6&autoplay=0" loading="lazy" title="In the slide: the season simulation, scenes 6 to 8"></iframe>

<div class="clock">9:15 · 1:00</div>

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=6&autoplay=0" target="_blank" rel="noopener">Season simulation ↗</a></div>

<span data-pptx-link="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/demo.html?scene=6&autoplay=0" data-pptx-label="Season simulation" data-pptx-img="img/demo-simulation.png"></span>

<!--
TALK TRACK · Continues "Simulated: three answers on Simon" from slide 17.
-->

---

<!-- _class: lead -->

# 4 · Demo: the chat assistant with the data loaded

## Ask the season: the language does the talking, the tools supply every number

<div class="stopbox"><img src="../assets/stop-4.svg" alt="Stop 4 of 8, as on the route slide"></div>

<div class="clock">10:15 · stop 4 of 8</div>

<!--
TALK TRACK · ★ HIGHLIGHT: The money shot: the chat assistant with data, and the refusal.

DEMO: OPEN. Use the copy in slide 21, built-in (offline) mode. No network or model needed, and it is the moment the talk turns on. Only connect a real model if you rehearsed it on this exact Wi-Fi.

Say: "This assistant has the whole season loaded, and in this mode there is no language model at all. It picks a tool and fills a template, so it cannot invent a number. Watch the trace on the right." Ask questions 1 to 3. Then, slowly, question 4: will it rain tomorrow in Puerto Vallarta? Let it decline. Pause. If you rehearsed a model, connect it and ask question 2 again. Last, untick Data tools and ask once more: that is path one, live.

Bridge: That refusal is right tool, right time in miniature: the assistant knows which question isn't its job.

Light touch: "The only AI I know that says 'I don't know' on the first try. I'm told it's a feature. My manager calls it a growth area."
-->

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

<div class="clock">10:15 · 0:20</div>

<!--
10:15 to 10:35. Open the pill. Say what mode it is in: "This first run has no language model at all; it routes the question to a tool and fills a template, so it can't invent a number." Ask 1, 2, 3, then 4 and pause on the refusal. If you rehearsed a model, click Connect a model, preset Ollama or RamaLama, and ask question 2 again: same tool call in the trace, the model's own sentences. Then untick data tools and ask once more to show path one live.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank" rel="noopener">Ask the season ↗</a></div>

<!--
TALK TRACK · Continues "Live: Ask the season" from slide 19.
-->

---

<!-- _class: embed -->

## In the slide: Ask the season

<span class="tag">live</span> runs inside the slide · click into it to use it · the pill opens it full screen

<iframe src="chat.html" loading="lazy" title="In the slide: Ask the season"></iframe>

<div class="clock">10:35 · 1:40</div>

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank" rel="noopener">Ask the season ↗</a></div>

<span data-pptx-link="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" data-pptx-label="Ask the season" data-pptx-img="img/demo-ask.png"></span>

<!--
TALK TRACK · Continues "Live: Ask the season" from slide 19.
-->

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

<div class="clock">12:15 · 0:15</div>

<!--
12:15 to 12:30. The diagram in one sentence: the model picks the tool and writes the words, the tool supplies the numbers. Same five tools whether the model is on this laptop or behind the MaaS gateway on OpenShift AI.
-->

<!--
TALK TRACK · Say: Five tools, one data file. The model picks the tool and writes the words; the tool supplies every number. Now swap the season file for your customer's cases, claims or tickets. Same pattern. That's the bit to steal.

Bridge: Next: the whole chain from open data to a person deciding.
-->

---

## Open data, verified the same day, in front of a person

<div class="chain"><div><b>Open data</b>NOAA on AWS (public domain), ECMWF open data (CC-BY-4.0)</div><div><b>One pipeline</b>the same container on a laptop, an edge box or OpenShift</div><div><b>Verified</b>every forecast scored against observed fixes, re-run daily</div><div><b>Knowledge</b>the chat assistant reads the verified numbers through tools, with a trace</div><div class="end"><b>Judgement</b>a forecaster, an emergency manager, a point of care or sale decides</div></div>

- **Democratized data:** nothing to license or negotiate, so any deployment size can connect to it, from one laptop to a cluster.
- **Immediate verification:** the forecast is checked against what happened as soon as it happens, so trust is earned every day, not assumed.
- **Knowledge leads judgement:** the assistant explains the verified numbers; the person makes the call.

> **What it is:** an open-data chain from bucket to decision. **Why it matters:** every site works from the same verified facts. **How an SA shows the value:** ask which link in this chain the customer is missing today.

<!-- _footer: "Data and licences: weather-ai README. Verification: pipeline/build_season.py against NHC/JTWC TCVitals; OpenShift CronJob reruns it daily at 06:00 UTC." -->

<div class="clock">12:30 · 0:30</div>

<!--
12:30 to 13:00. Walk the five boxes left to right. Open data anyone can reach; one pipeline in one container wherever you need it; verification the same day; a chat assistant that reads only verified numbers; and a person at the end. That is how open data scales to any deployment and still ends in human judgement.
-->

<!--
TALK TRACK · Say: Left to right. Open data anyone can reach, nothing to license. One pipeline in one container, wherever you need it. Every forecast verified against what happened, re-run daily. A chat assistant that only reads those verified numbers, with a trace. And a person at the end who makes the call. That is why it scales to any deployment and still ends in human judgement.

Bridge: Next question: how small can the box get?

Light touch: Open data: the only buffet where the food gets checked against reality every morning.
-->

---

<!-- _class: lead -->

# 5 · Small form factor

## The same thing on a laptop, a desk-side node and an edge box

<div class="stopbox"><img src="../assets/stop-5.svg" alt="Stop 5 of 8, as on the route slide"></div>

<div class="clock">13:00 · stop 5 of 8</div>

<!--
TALK TRACK · Say: Honest version. The starting state still comes from a supercomputer at ECMWF and NOAA. But a 10-day AI forecast is about 1 GB of weights and roughly two and a half minutes on one A100. A whole season's comparison fits in a laptop container. And the chat assistant runs on a small local model.

Bridge: That's the claim. Next, the laptop proves it.

Light touch: The laptop does not replace the supercomputer. It removes the queue, and the queue was most of the forecast.
-->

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

<div class="clock">13:00 · 0:30</div>

<!--
13:00 to 13:30. One row at a time, but fast. The new row is the fourth: the chat assistant you just saw can run with a small local model, no cloud account. Data assimilation stays on the supercomputer: say that, it keeps you honest.
-->

<!--
TALK TRACK · Continues "What runs where, honestly" from slide 24.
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

<div class="clock">13:30 · 1:00</div>

<!--
13:30 to 14:30. Let the recording loop on the right. Read the three steps. If you have the laptop on the network-free table: run step 2 live in a terminal, it prints the scorecard in a second. The point is not the commands; it is that nothing here needed a cluster or a cloud account.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/index.html#laptop" target="_blank" rel="noopener">Laptop demo ↗</a></div>

<!--
TALK TRACK · DEMO: PLAY. Recording, not live typing. A live terminal at minute 14 is how talks run long. Only run the scorecard query live if you are ahead.

Say: Let it play. "Three commands. Replay and score a storm in a container, no GPU. Run the same query tool the chat calls. Serve a small model locally with RamaLama and point Ask the season at it. The commands are real; the output is shortened."

Bridge: From one laptop to four tiers of hardware.

Light touch: The only hurricane model that has ever flown economy class.
-->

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

<div class="clock">14:30 · 0:30</div>

<!--
14:30 to 15:00. Point at tier 3: two cores and two gigabytes. That is a forecast cache at a port or a clinic. Then the SA line.
-->

<!--
TALK TRACK · Say: Point at tier 3 only. "Two cores and two gigabytes. That is a forecast cache at a port, a clinic or on a ship, and it keeps working when the link dies at landfall, which is exactly when links die."

Bridge: First half done: that was the two AIs. Now zoom out to systems.
-->

---

<!-- _class: lead -->

# 6 · Scale is true for systems too

## Right tool, right time, right size

<div class="stopbox"><img src="../assets/stop-6.svg" alt="Stop 6 of 8, as on the route slide"></div>

<div class="clock">15:00 · stop 6 of 8</div>

<!--
TALK TRACK · DEMO: PLAY. Animated zoom-out. Talk over it; it is the bridge to the second half.

Say: Let it run. "Start on the two AIs we just saw, side by side on OpenShift AI. Pull back: they sit in a data centre, fed by open data and burst capacity in the cloud, pushing forecasts to laptops, ports and ships at the edge. Underneath it all, one platform: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible and ACM."

Bridge: "That was the atmosphere. Now the same rule for systems."

Light touch: Every architecture slide eventually zooms out until it's a logo. I promise to stop just before that.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-zoomout.svg)

<span data-pptx-video="../media/hero-zoomout.mp4" data-pptx-poster="../media/hero-zoomout-poster.png" data-pptx-box="full"></span>

<div class="clock">15:00 · 1:00</div>

<!--
15:00 to 16:00. The hinge of the talk. The animation starts on the two kinds of AI you just saw, the forecast model and the chat assistant calling it, side by side on OpenShift AI. Then it zooms out: that pair sits in a data centre, fed by open data and burst capacity in the cloud, pushing forecasts to laptops, ports and ships at the edge. One platform under both halves: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible, ACM. "Everything so far was the first half. Now the systems."
-->

<!--
TALK TRACK · Continues "Zoom out (animated)" from slide 28.
-->

---

## In the atmosphere, the scale of the question picks the tool

![w:820 center](../two-kinds-of-ai/graphics/wxscales.svg)

<!-- _footer: "Season figures: weather-ai season.js. Scales and tools: ECMWF Newsletter 187; NOAA HAFS (SCN 23-60); NWS tornado guidance. Full list in the Two kinds of AI companion note." -->

<div class="clock">16:00 · 0:15</div>

<!--
16:00 to 16:15. A grid only resolves what is many times wider than its spacing. Steering flow: thousands of kilometres, any global grid, AI wins. Inner core: tens of kilometres, a 2 km nest, physics wins. Tornado: hundreds of metres, radar and a forecaster. Three scales, three tools, one person deciding.
-->

<!--
TALK TRACK · Say: Three scales. Steering flow, thousands of kilometres: any global grid sees it, AI wins. Inner core, tens of kilometres: needs a 2 km nest, physics wins. Tornado, hundreds of metres: radar and a forecaster on duty.

Bridge: Same rule, next slide, for data centres.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-scale.svg)

<div class="clock">16:15 · 1:00</div>

<!--
16:15 to 17:15. The turn of the talk. The same rule holds for systems and solutions. One storm and one analyst: a laptop. Their storm and their sites: a desk-side node. Every cycle for many users: a cluster with OpenShift AI, the forecast model on KServe, the language model on vLLM behind Models-as-a-Service with quotas and showback. The site where the link fails: MicroShift. Read the black bar. That is right tool, right time, right size.
-->

<!--
TALK TRACK · ★ HIGHLIGHT: The thesis, out loud: scale picks the tool, in the sky and in the data centre.

Say: Here's the thesis, out loud. One storm, one analyst: a laptop. Their storm, their sites: a desk-side node. Every cycle, many users: a cluster with OpenShift AI, the forecast model on KServe, the language model behind Models-as-a-Service with quotas. A site where the link fails: MicroShift. Right tool, right time, right size. Same images all the way down.

Bridge: Next: who owns which rung.

Light touch: Nobody buys a cluster to answer one question about one storm. Well, nobody who has seen the invoice.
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

<div class="clock">17:15 · 0:30</div>

<!--
17:15 to 17:45. Four rungs. The chat assistant is a great knowledge rung and a terrible information rung. The platform's job is to keep each one in its lane and log who called what.
-->

<!--
TALK TRACK · Say: Data, information, knowledge, judgement. The chat assistant is a great knowledge rung and a terrible information rung. And the forecaster still decides: asked whether AI replaces them, NHC said 'a resounding no.'

Bridge: Behind schedule? Cut this one. Next: beyond NOAA.
-->

---

<!-- _class: lead -->

# 7 · Other territories

## Every account that acts before landfall, and every mission with its own weather

> These are **discovery ideas** to test with each account, not claims about what agencies do today.

<div class="stopbox"><img src="../assets/stop-7.svg" alt="Stop 7 of 8, as on the route slide"></div>

<div class="clock">17:45 · stop 7 of 8</div>

<!--
TALK TRACK · Say: Beyond NOAA, and these are discovery ideas, not claims about what agencies do today. Fed Civ: FEMA staging. For Trudy at 96 hours the AI was 20 kilometres off and physics about 460, and that decides which state gets the trucks. LEJ: Bureau of Prisons evacuations, Coast Guard port conditions. Financials: IRS relief and the contact-centre surge after a declaration. Whose account is on this slide? Good, come find me after.

Bridge: That's weather. Next, any mission.

Light touch: Four hundred and sixty kilometres is the difference between staging supplies in the right state and sending them on a very scenic road trip.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-accounts.svg)

<div class="clock">17:45 · 0:45</div>

<!--
17:45 to 18:30. Beyond NOAA. Fed Civ: FEMA staging, Trudy at 96 hours, AI 20 km off, physics about 460. LEJ: Bureau of Prisons evacuations, USCG port conditions. Financials: IRS relief and contact-centre surge after declarations. Each has a first bite. Say "discovery idea" out loud at least once.
-->

<!--
TALK TRACK · Continues "One forecast service, every account" from slide 33.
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

<div class="clock">18:30 · 0:30</div>

<!--
18:30 to 19:00. Bring it home for the non-weather accounts. Every mission has a steering current and a tornado. Two questions for the customer, and you have a discovery conversation, not a weather lecture.
-->

<!--
TALK TRACK · Say: Every account has a steering current, the slow signal a model can forecast, and a tornado, the fast, rare event that needs a detector and a person on duty. Two discovery questions for your next meeting: what's your steering current, and what's your tornado?

Bridge: Those two questions lead straight into the takeaways.

Light touch: If your customer says they have no tornadoes, ask about the last change freeze.
-->

---

<!-- _class: lead -->

# 8 · Takeaways

1. **There are two kinds of AI.** Forecast models predict the world and get scored daily; chat assistants predict words and need a forecast behind them.
2. **AI won where, physics won how strong.** 2026 Pacific, 72 h: AIFS 89 km vs IFS 114. Hybrid, not replacement.
3. **A chat assistant is only as good as the tool it calls.** Load the data, show the trace, let it decline what it cannot know.
4. **It fits on a laptop.** Replay, forecast and chat run in Red Hat containers, then move unchanged to OpenShift and the edge.
5. **Scale picks the tool and the platform.** Right tool, right time, right size, for every account with its own weather.

<div class="stopbox"><img src="../assets/stop-8.svg" alt="Stop 8 of 8, as on the route slide"></div>

<div class="clock">19:00 · 0:45</div>

<!--
19:00 to 19:45. Read the five bold phrases only. Then: "Tomorrow, open the Ask the season page with a customer and ask it three questions. That is the whole demo." Leave 15 seconds for one question.
-->

<div class="launch"><a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/chat.html" target="_blank" rel="noopener">Ask the season ↗</a><a href="https://nommsweymx.github.io/weather-ai/presentation/two-kinds-of-ai/takeaways.html" target="_blank" rel="noopener">Takeaways card ↗</a></div>

<!--
TALK TRACK · ★ HIGHLIGHT: The takeaways. Slow down here; this is what they repeat to customers.

Say: Slow down. Read only the five bold phrases. One: there are two kinds of AI. Two: AI won where, physics won how strong. Three: a chat assistant is only as good as the tool it calls. Four: it fits on a laptop. Five: scale picks the tool and the platform. Then: "Tomorrow, open Ask the season with a customer and ask it three questions. That is the whole demo."

Bridge: Close the loop: "So, will it rain tomorrow? Ask the forecast. Then ask the assistant to explain it."

Light touch: And if anyone asks the chatbot about tomorrow, it'll say it doesn't know. Which makes it the most honest forecaster in the building.
-->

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
| All | This deck as PowerPoint · the fourteen hero graphics alone | Download | <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/right-tool-20.pptx">Deck .pptx ↗</a> · <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/hero-graphics.pptx">Heroes .pptx ↗</a> |
| Backup | Two-minute recorded walkthrough if the network fails | Recording | <a href="https://nommsweymx.github.io/weather-ai/presentation/media/ai-weather-demo-walkthrough.mp4" target="_blank">Video ↗</a> |

# Questions?

Brad Michael Scalio · Solution Architecture

<div class="clock">19:45 · 0:15 spare</div>

<!--
TALK TRACK · DEMO: POINT. Point at the links and say "it's all on Pages". Opening one now eats your 15 seconds of spare.

Say: "Every demo is linked here; the deck is on Pages as slides and PowerPoint. Thank you." Take one question.

Light touch: If there's an awkward silence: "No questions means it was either perfect or very confusing. I'll take either."
-->

---

<!-- _class: lead -->

# Appendix · backup

---

<!-- _class: lead -->

# Q&A backup

## The questions this talk gets: finer AI grids, ERA5, how the models are trained, the 6-hour step, and how the demos were made and hosted

<!--
Q&A backup. Not timed. Jump here when someone asks; each slide answers one question in under a minute.
-->

---

<!-- _class: small -->

## Q: Could an AI forecast model just use a finer grid?

**Short answer: yes in principle. The mesh is not the ceiling; the training data is.**

| What holds it at ~0.25° | Why |
|---|---|
| **The teacher is 0.25°** | ERA5, the only long, consistent global record, is on a ~31 km grid. Storms in it are too weak: "TC intensity is still strongly underestimated in ERA5" (Dulac et al., 2024). A model cannot learn an eyewall its teacher never saw. |
| **The loss is a global average** | Training scores the error over the whole globe, weighted by area and pressure level. A 30 km eyewall is a tiny share of that, so blurring it costs the model almost nothing. |
| **Compute grows fast** | Halving the grid spacing means four times the grid points, more memory per training step and per 6-hour step of every 10-day rollout. |

- **Moves toward finer:** Microsoft's Aurora was fine-tuned at 0.1° on ECMWF IFS HRES analyses (2016 to 2022). NVIDIA's CorrDiff learns 25 km → 2 km over Taiwan; for Typhoon Haikui it lifted peak wind from 22 to 33 m/s, against 45 m/s in the 2 km physics model. AIFS is fine-tuned on IFS operational analyses, but on its own ~31 km grid.
- **So:** finer AI needs finer training data, and that data comes from physics models. Hybrid again.

<!-- _footer: "Dulac et al. (2024) Clim. Dyn. 62, 223-238; Lam et al. GraphCast (arXiv 2212.12794); Bodnar et al. Aurora (arXiv 2405.13063); Mardani et al. CorrDiff (arXiv 2309.15214); Lang et al. AIFS (arXiv 2406.01465)." -->

<!--
If asked whether AI can go finer. The graph mesh can be refined; what stops it is what it learns from. ERA5 is 0.25 degrees and under-reports hurricane winds, the loss is a global average that barely notices a 30 km ring, and compute grows four times for every halving of the spacing. People are pushing: Aurora at 0.1 degree, CorrDiff at 2 km over Taiwan. Notice where the fine data comes from: physics models. That is the hybrid point again.
-->

<!--
TALK TRACK · Say: Yes in principle; the graph mesh can be refined. What holds it at about a quarter degree is what it learns from. ERA5 is a 31 km record, and hurricanes in it are too weak, so the network never sees a sharp eyewall. Training scores a global average error, so a 30 km ring barely registers. And halving the spacing means four times the points. People are pushing finer: Aurora at 0.1 degree, CorrDiff down to 2 km over Taiwan. But notice where the fine data comes from: physics models. Hybrid again.

Light touch: You can't learn to draw eyelashes from a passport photo.
-->

---

<!-- _class: small -->

## Q: What is ERA5?

**ECMWF's reanalysis for the Copernicus Climate Change Service: the atmosphere's past, rebuilt one consistent way.**

- **How it is made:** one fixed version of ECMWF's IFS forecast model is re-run over the historical observations with data assimilation. Every 12 hours a short forecast is blended with the observations available then to give a new best estimate. Because the model never changes, a 1950 day and a 2020 day are made the same way.
- **What you get:** 1940 to the present, **hourly**, on a **0.25°** grid, with a 10-member ensemble that samples the uncertainty every three hours. Free to use.
- **Why the AI models learn from it:** 80-plus years, global, consistent and open: the only record long enough to teach a network how weather moves.
- **Why it is not the truth:** it is a model's best estimate, not observations. Where observations are sparse (the early decades, the open ocean) it leans on the model, and it smooths small, sharp things such as hurricane eyewalls.

> **The one-liner:** ERA5 is the textbook every AI weather model studied. It is a very good textbook, with blurry photos of hurricanes.

<!-- _footer: "Copernicus Climate Data Store: ERA5 hourly data on single levels from 1940 to present; Dulac et al. (2024) on tropical cyclones in ERA5." -->

<!--
If asked what ERA5 is. A reanalysis: take one frozen forecast model, replay every observation since 1940 through data assimilation, and you get a consistent hourly map of the atmosphere. It is what all the AI forecast models train on. It is not ground truth; it is the best model-plus-observation estimate, and it is soft on hurricanes, which is why the AI inherits soft hurricanes.
-->

<!--
TALK TRACK · Say: ECMWF's reanalysis. Take one frozen version of the forecast model, replay every observation since 1940 through data assimilation, and you get a consistent hourly picture of the whole atmosphere on a quarter-degree grid. It's free and it's what every AI weather model trained on. It isn't ground truth: it's the best model-plus-observation estimate, and it's soft on hurricanes.

Light touch: ERA5 is the textbook every AI weather model studied. Great textbook. Blurry photos of hurricanes.
-->

---

<!-- _class: small -->

## Q: How is an AI forecast model trained?

1. **Make pairs from ERA5.** Take the state of the atmosphere now and 6 hours later, for decades of history. GraphCast used 1979 to 2017 and kept 2018 for testing.
2. **Learn the 6-hour change.** The network sees the current state (GraphCast also the one 6 hours before) and predicts the next one. The error against ERA5, weighted by area and pressure level, is what training reduces.
3. **Practise on its own output.** Training then feeds its predictions back in for several steps (GraphCast went from 2 to 12), so it learns not to drift over a long forecast.
4. **Fine-tune on today's analyses.** The model is finished on recent operational analyses, the same kind of starting data it will get every day (AIFS: IFS operational; Aurora: IFS HRES).
5. **Pay once, run cheaply.**

| | Training (once) | One 10-day forecast (every day) |
|---|---|---|
| GraphCast | About 3 weeks on 32 Cloud TPU v4 | Under 60 seconds on one TPU v4 |
| AIFS | About 1 week on 64 A100 GPUs | About 2.5 minutes on one A100 |

<!-- _footer: "Lam et al., GraphCast (arXiv 2212.12794); Lang et al., AIFS (arXiv 2406.01465); Bodnar et al., Aurora (arXiv 2405.13063)." -->

<!--
If asked how the AI is trained. Decades of ERA5 cut into 6-hour pairs; the network learns the jump; then it practises on its own predictions so it does not drift; then it is fine-tuned on the operational analyses it will start from. Weeks of training once, then a minute or two per forecast. That front-loaded cost is the point of slide 14.
-->

<!--
TALK TRACK · Say: Cut decades of ERA5 into 6-hour pairs. The network learns to turn one state into the next, and the error against ERA5 is what training reduces. Then it practises on its own predictions for several steps so it doesn't drift, and it's fine-tuned on today's operational analyses. GraphCast took about three weeks on 32 TPUs, AIFS about a week on 64 GPUs. After that, a 10-day forecast is a minute or two.

Light touch: Three weeks of training, then it works for minutes a day. Honestly, I'd like that contract.
-->

---

<!-- _class: small -->

## Q: What does "the 6-hour step" mean?

**The model learned exactly one move: from now to 6 hours from now. Everything else is that move, repeated.**

- **To reach day 10** it takes its own 6-hour answer as the next starting point, 40 times. That is called an autoregressive rollout.
- **Why 6 hours:** that is the cadence of the analyses it learned from and starts from (00, 06, 12 and 18 UTC). It is long enough for the weather to change meaningfully and short enough for one step to be learned well.
- **What it costs:** small errors in each step are carried into the next, so they compound. That is why training practises multi-step rollouts, and why long-range AI forecasts tend to look smoother than reality.
- **In our demo:** every forecast in the season replay is scored every 6 hours, from 0 to 120 hours. That is 20 of the model's steps.

> **The one-liner:** a forecaster who can only look 6 hours ahead, but is allowed to ask themselves 40 times in a row.

<!-- _footer: "Rollout: Lam et al., GraphCast (10 days = 40 steps); verification steps: weather-ai season.js (0 to 120 h every 6 h)." -->

<!--
If asked about the 6-hour step. One learned jump of 6 hours, applied 40 times to reach 10 days, each time feeding its own output back. It matches the 00/06/12/18 UTC analysis cycle. The catch is that errors compound, which is why the training practises several steps in a row and why far-out AI forecasts get smoother.
-->

<!--
TALK TRACK · Say: The model learned one move: now to 6 hours from now. To reach day 10, it feeds its own answer back in, 40 times. Six hours matches the 00, 06, 12 and 18 UTC analyses it learned from. The catch is that small errors compound step to step, which is why training practises several steps in a row and why far-out AI forecasts look smoother.

Light touch: A forecaster who can only see 6 hours ahead, but is allowed to ask themselves 40 times in a row.
-->

---

<!-- _class: small -->

## Q: How were the demos made?

**One pipeline builds one scored data file; every demo reads that file. No backend, no hidden numbers.**

| Demo | Built with | Data |
|---|---|---|
| Season replay | `pipeline/build_season.py` (Python, in one UBI 9 container) fetches, tracks and scores the forecasts; the page is static HTML and JavaScript | GFS, AIGFS and HAFS-A from NOAA open buckets on AWS; IFS and AIFS from ECMWF open data on Google Cloud; observed positions from TCVitals |
| Chatbot examples | `tools/build-season-demo.py` runs `tools/ask.py` over the data and labels every line real or derived | `demo/data/season.js` |
| Ask the season | `chat.html`: five tools run in the browser; built-in offline answerer by default, or any OpenAI-style model with tool calling: Ollama or RamaLama on a laptop, Models-as-a-Service on OpenShift AI | the same `season.js` |
| The slides | Marp Markdown (`deck.md`) to web slides and PowerPoint; hero graphics are SVG written by Python scripts in `tools/`; talk track and clocks by script | this repository |

> **Build sequence:** pull open data → score it into `season.js` → build the pages → publish. The README lists every command.

<!-- _footer: "Source: github.com/nommsweyMX/weather-ai (README, pipeline/, tools/, Containerfile)." -->

<!--
If asked how the demos were made. One Python pipeline pulls the open NOAA and ECMWF forecasts, tracks the storms and scores every forecast against TCVitals, and writes one file, season.js. The replay, the simulation and Ask the season all read that same file. The chat runs offline with templates, or with a real model via Ollama, RamaLama or OpenShift AI. The slides are Markdown built with Marp.
-->

<!--
TALK TRACK · Say: One pipeline, one file, three demos. A Python pipeline in one container pulls the open forecasts from NOAA on AWS and ECMWF on Google Cloud, finds the storms, and scores every forecast against where the storm really went. That makes one file, season.js. The replay draws it, the simulation quotes it, and Ask the season answers from it, offline by default or with a real model through Ollama, RamaLama or OpenShift AI. Even the slides are Markdown, built with Marp.

Light touch: The most expensive piece of infrastructure in this talk is the coffee.
-->

---

<!-- _class: small -->

## Q: Where does it run, and where are the docs?

| Where | What runs there | How |
|---|---|---|
| GitHub Pages | Slides, season replay, simulation, Ask the season, PowerPoint downloads | Static files from the public repository; nothing to log in to, no server |
| OpenShift | The same demo, refreshed every day | One UBI 9 image, two jobs: serve on port 8080, or run the pipeline. `deploy/openshift`: BuildConfig (builds `main`), Deployment, Route, PVC, CronJob at 06:00 |
| A laptop | All of it, offline | `podman run -p 8080:8080` the same image, or open the pages from disk |

**Documentation online:**

- Repository and README (build steps, every script): <a href="https://github.com/nommsweyMX/weather-ai">github.com/nommsweyMX/weather-ai</a>
- Everything published, with an index: <a href="https://nommsweymx.github.io/weather-ai/">nommsweymx.github.io/weather-ai</a> · <a href="https://nommsweymx.github.io/weather-ai/script.html">script and page index</a>
- This talk: <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/slides.html">slides</a> · <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/talk-track.html">talk track</a>

<!-- _footer: "Source: weather-ai Containerfile and deploy/openshift (buildconfig.yaml, cronjob.yaml)." -->

<!--
If asked where it is hosted. GitHub Pages for everything you saw, static, from the public repo. The same image runs on OpenShift with a daily refresh job, and on a laptop with Podman. The README on GitHub has the build steps.
-->

<!--
TALK TRACK · Say: Everything you saw today is static files on GitHub Pages, from a public repository. The same container image runs on OpenShift, where a CronJob refreshes the data every morning, and on a laptop with Podman, no network needed. The README on GitHub has every build step, and the links are on this slide.

Light touch: Same image on the laptop, the cluster and the edge. If that sounds familiar, you've been listening.
-->

---

<!-- _class: lead -->

# Appendix · the hero graphics

## Fourteen full-slide graphics, one per slide, for reuse in any deck

> Download this deck as PowerPoint: <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/right-tool-20.pptx">right-tool-20.pptx</a> · the hero graphics alone: <a href="https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/hero-graphics.pptx">hero-graphics.pptx</a>

---

<!-- _class: hero -->

![w:1200](../assets/hero-route20.svg)

<!--
Hero 1 of 14 · hero-route20.svg · This talk on one page: eight stops, their minutes, the demos.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-two-ai.svg)

<!--
Hero 2 of 14 · hero-two-ai.svg · Two ways to forecast: physics solves the equations, AI recalls a learned jump.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-scale.svg)

<!--
Hero 3 of 14 · hero-scale.svg · Scale picks the tool, in the sky and in the data centre.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-eyewall.svg)

<!--
Hero 4 of 14 · hero-eyewall.svg · The grid window: why AI sees where, but not how strong (animated).
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-steering.svg)

<!--
Hero 5 of 14 · hero-steering.svg · Steering is big enough for every grid; the eyewall is not (animated).
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-zoomout.svg)

<!--
Hero 6 of 14 · hero-zoomout.svg · Zoom out: one platform from the edge to the cloud (animated).
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-accounts.svg)

<!--
Hero 7 of 14 · hero-accounts.svg · One forecast service, every account that acts before landfall (discovery ideas).
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-talk.svg)

<!--
Hero 8 of 14 · hero-talk.svg · The long talk, Forecasting the storm, on one page.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-value.svg)

<!--
Hero 9 of 14 · hero-value.svg · Land it: what a better track is worth.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-system.svg)

<!--
Hero 10 of 14 · hero-system.svg · One forecast service, from satellite to decision, with the Red Hat platform under it.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-demo.svg)

<!--
Hero 11 of 14 · hero-demo.svg · The demo, on one page.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-bites.svg)

<!--
Hero 12 of 14 · hero-bites.svg · Bite by bite: the five-step adoption path.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-showcase.svg)

<!--
Hero 13 of 14 · hero-showcase.svg · Solution Showcase: 15 takeaways.
-->

---

<!-- _class: hero -->

![w:1200](../assets/hero-connect.svg)

<!--
Hero 14 of 14 · hero-connect.svg · How it all connects: one hurricane season, four demos, one platform.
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
