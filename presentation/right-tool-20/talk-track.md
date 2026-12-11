# Will it rain tomorrow? Forecasting the Storm: talk track

The 20-minute talk, slide by slide. 19:45 with 15 seconds spare. [Slides](slides.html) · [PowerPoint](right-tool-20.pptx) · [Ask the season](chat.html)

> **Thesis.** There are two kinds of AI in weather: one predicts the atmosphere, one predicts the next word. Right tool, right time, right size means putting each on the right data, on the right box, for the right decision, with a person making the call. That is a platform job, and it is our job.

## The five takeaways

1. **There are two kinds of AI.** Forecast models predict the world and get a report card every day; chat assistants predict words and need a forecast behind them.
2. **AI won where, physics won how strong.** 2026 eastern Pacific, 72 h: AIFS 89 km vs IFS 114. Strength: AI 30 to 41 kt too weak. Hybrid, not replacement.
3. **A chat assistant is only as good as the tool it calls.** Load the data, show the trace, let it decline what it cannot know.
4. **It fits on a laptop.** Replay, forecast and chat run in Red Hat containers, then move unchanged to OpenShift and the edge.
5. **Scale picks the tool and the platform.** Right tool, right time, right size, for every account that has its own weather.

## Highlights: lean on these slides

| Slide | Why |
| --- | --- |
| 3 | The map. If the room only remembers one picture, make it this one. |
| 7 | The line people quote back: measurably wrong vs fluently wrong. |
| 8 | The proof. Real forecasts, scored against reality, AI beating physics on track. |
| 14 | The "it's not just the grid" argument. Steering and eyewall, both columns. |
| 20 | The money shot: the chat assistant with data, and the refusal. |
| 32 | The thesis, out loud: scale picks the tool, in the sky and in the data centre. |
| 37 | The takeaways. Slow down here; this is what they repeat to customers. |

## Demos: open it, let it play, or just point

OPEN = click into it live. PLAY = it runs inside the slide while you talk. POINT = point at it and move on.

| Slide | Call | Why |
| --- | --- | --- |
| 4 | **POINT** | The launch buttons are for later. Opening a tab now costs 20 seconds and the room's attention. |
| 8 | **OPEN** | Use the copy embedded in slide 10. It is static files on Pages, so the risk is low, and it is the proof everything else leans on. If it will not load, jump to the backup recording. |
| 12 | **PLAY** | Animated graphic, not a demo. Let it loop once while you talk; do not wait for it. |
| 13 | **PLAY** | Animated graphic. One loop is enough. |
| 18 | **PLAY** | Scripted simulation in slide 19. Play scene 6 to 8 (about 20 seconds each). Behind schedule? Skip to scene 8 and point at the real tool table. |
| 20 | **OPEN** | Use the copy in slide 22, built-in (offline) mode. No network or model needed, and it is the moment the talk turns on. Only connect a real model if you rehearsed it on this exact Wi-Fi. |
| 27 | **PLAY** | Recording, not live typing. A live terminal at minute 14 is how talks run long. Only run the scorecard query live if you are ahead. |
| 29 | **PLAY** | Animated zoom-out. Talk over it; it is the bridge to the second half. |
| 38 | **POINT** | Point at the links and say "it's all on Pages". Opening one now eats your 15 seconds of spare. |

## Slide by slide

## Open and stop 1: two kinds of AI

### Title (0:00, 0:15) · Slides

![Slide 1](img/slides/s01.jpg)

**Say:** Hi everyone, I'm Benedittu, and today is about two very different things we both call AI, shown working, on one real hurricane season. And yes, read the stamp: certified not made by AI. AI helped with the graphics, thanks Robert. The rest of the bad decisions are all mine.

**Bridge:** The promise: two AIs, real demos, a job for SAs. First, the house rules.

**Light touch:** Twenty minutes, two kinds of AI and zero org charts. I checked twice.

### Social contract (0:15, 0:30) · Slides

![Slide 2](img/slides/s02.jpg)

**Say:** Five house rules. One: say I. What you built, what your customer said. Two: stop yelling 'it's AI' at anything good, and stop calling using AI cheating. Yes, AI experts, I'm looking at you. Three: no classholes. Four: if you want to play 'isn't SSH a protocol', we'll take it outside. Five: be a conversation, not an audience seeker; a collaborator, not an attention hog; a supporter, not a contrarian. If your first line is 'this won't work for my customer', make it 'what would it take for my customer?'

**Bridge:** Rules set. Here is everything we will see, on one page.

**Light touch:** Break a rule and you're buying the coffee. I've already budgeted for three of mine.

### How it all connects (0:45, 0:30) · Slides · ★ highlight

![Slide 3](img/slides/s03.jpg)

**Why lean on it:** The map. If the room only remembers one picture, make it this one.

**Say:** Here's the whole talk on one page. Top: one use case, the 2026 eastern Pacific hurricane season and Hurricane Simon off Puerto Vallarta. Under it: one scored data file, 222 forecasts from five models, checked against where the storms actually went. Every pink box is a demo, and every demo reads that same file: the season replay, the chatbot examples, Ask the season, and the laptop. The grey band is the same platform from edge to data centre to cloud. Thesis: two kinds of AI, right tool, right time, right size, and a human makes the call.

**Bridge:** Same stops, now with a clock on them.

**Light touch:** If you only photograph one slide today, make it this one. Phones up, I'll wait two seconds.

### The route (1:15, 0:15) · Slides

![Slide 4](img/slides/s04.jpg)

**Demo: POINT.** The launch buttons are for later. Opening a tab now costs 20 seconds and the room's attention.

**Say:** Eight stops, four demos. One question carries all of it: will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision? Hold on to that question.

**Bridge:** It comes back in stop 4, when the chat assistant politely refuses to answer it.

### Two ways to forecast (1:30, 0:45) · Slides

![Slide 5](img/slides/s05.jpg) ![Slide 6](img/slides/s06.jpg)

**Say:** Quick show of hands: who has used a chatbot this week? Keep it up if you've used an AI weather model. Right, that gap is the talk. Physics models solve the equations, hours on a supercomputer. AI forecast models, GraphCast, AIFS, AIGFS, learned the six-hour jump from 40-plus years of past weather and do it in minutes on one GPU. Same observations in. And along the bottom: a graph neural network is not a chatbot.

**Bridge:** That is the forecasting AI. Next, side by side with the chat kind.

**Light touch:** Training took a week on 64 GPUs; running it takes minutes on one. The only thing in IT that gets faster after the project ends.

### Forecast model vs chat assistant (2:15, 1:15) · Slides · ★ highlight

![Slide 7](img/slides/s07.jpg)

**Why lean on it:** The line people quote back: measurably wrong vs fluently wrong.

**Say:** Read three rows only: predicts, scored, fails by. "The forecast model gets a report card every single day against what actually happened. The chat assistant gets no report card. When the forecast is wrong, you can measure it. When the chat assistant is wrong, it sounds fantastic. Predictive gives you a number. Generative gives you language."

**Bridge:** "Let me show you each one working." Go to the season replay.

**Light touch:** One is measurably wrong. The other is fluently wrong. I've managed both kinds of engineer.

## Stops 2 to 4: the demos

### Live: replay Hurricane Simon (3:30, 2:00) · Live, in the slide · ★ highlight

![Slide 8](img/slides/s08.jpg) ![Slide 9](img/slides/s09.jpg) ![Slide 10](img/slides/s10.jpg)

**Why lean on it:** The proof. Real forecasts, scored against reality, AI beating physics on track.

**Demo: OPEN.** Use the copy embedded in slide 10. It is static files on Pages, so the risk is low, and it is the proof everything else leans on. If it will not load, jump to the backup recording.

**Say:** All twelve hurricanes of the 2026 eastern Pacific. Five models forecast each one, and every forecast is scored against where the storm really went. This is Simon, forecast made 9 October. The white line is reality. At 72 hours: AIFS 34 kilometres off. The European physics model 119. GFS 206. Now click Peak wind. Simon hit 134 knots; AIFS said 27. Right place, wrong strength. Hold that thought.

**Bridge:** First AI, running. Next: why it nails where and misses strength.

**Light touch:** 34 kilometres after three days. My GPS has done worse in a parking garage.

### What the forecast AI showed (5:30, 0:30) · Slides

![Slide 11](img/slides/s11.jpg)

**Say:** Whole season, same story. Track: AI wins; AIFS 89 kilometres at 72 hours against 114 for the physics model it was built beside. Strength: AI loses, 30 to 41 knots too weak at 48 hours. So it's hybrid, not replacement. Anyone who tells you AI replaced the forecaster this year didn't look at the intensity column.

**Bridge:** Now the why, in three slides: the eyewall, the steering, both side by side.

### The grid window (animated) (6:00, 0:45) · Slides

![Slide 12](img/slides/s12.jpg)

**Demo: PLAY.** Animated graphic, not a demo. Let it loop once while you talk; do not wait for it.

**Say:** Why it misses strength. A model only sees features several grid boxes wide; the red square is that window. On the 28-kilometre AI grid, the window is wider than the whole eyewall, so the peak gets averaged away. Watch it step down to 2 kilometres, the hurricane model's nest, and the eyewall appears. Idealized storm, an illustration, not model output; the real numbers are on the right.

**Bridge:** Scale shows up here for the first time. It comes back in stop 6 for systems.

**Light touch:** Through a 28-kilometre box, a Category 4 eyewall looks like a stiff breeze. It's the weather version of a 240p video call.

### Steering is big enough for every grid (animated) (6:45, 0:30) · Slides

![Slide 13](img/slides/s13.jpg)

**Demo: PLAY.** Animated graphic. One loop is enough.

**Say:** Now why it nails the track. A hurricane doesn't steer itself; it's carried by a ridge thousands of kilometres wide. The purple box is the AI grid's window, about 200 kilometres. The ridge is some fifteen windows wide. Every global model, AI or physics, can see the river. Only the 2 kilometre nest can see the eyewall.

**Bridge:** If every grid sees the steering, the grid cannot explain why AI won. Next slide tests that.

**Light touch:** The hurricane is a cork in a river. The AI didn't need a better microscope; it needed a better map of the river.

### Both comparisons: steering and eyewall (7:15, 0:45) · Slides · ★ highlight

![Slide 14](img/slides/s14.jpg)

**Why lean on it:** The "it's not just the grid" argument. Steering and eyewall, both columns.

**Say:** Two columns, two answers. Steering: AIFS and IFS start from the same analysis. AIFS 89 kilometres, IFS 114, on a grid three times coarser. AIGFS against GFS, 121 against 143. The 2 kilometre nest wasn't best on track either. So the track win is learning: four decades of how big patterns move. Eyewall: here the grid wins. Strength bias about minus 40 knots on AI grids, minus 20 for physics, minus 5 at 2 kilometres. Simon near peak: HAFS-A 110 knots, AIFS 40, observed 130. One season, our own tracker, say that out loud.

**Bridge:** The grid buys the eyewall; the learning buys the steering. Next: what that learning cost.

**Light touch:** A bigger supercomputer buys you a sharper eyewall. It doesn't buy you a better sense of direction. I've met people like that.

### The cost was paid once, up front (8:00, 0:30) · Slides

![Slide 15](img/slides/s15.jpg)

**Say:** Physics: knowledge built by people over decades, and you pay again on every run, on a supercomputer. AI: about a week on 64 GPUs, paid once by ECMWF, then about two and a half minutes a forecast on one GPU. And the honest row: both still start from the same analysis, so the observing system matters as much as ever.

**Bridge:** Cheap forecasts turn 'can we afford to run it?' into 'where should it run?'. That's the second half. First, the other AI.

**Light touch:** It's a gym membership that actually works: all the pain up front, then you just show up for two and a half minutes.

### Three paths, only one is a forecast (8:30, 0:45) · Slides

![Slide 16](img/slides/s16.jpg) ![Slide 17](img/slides/s17.jpg)

**Say:** The other AI. Ask a chat assistant 'will it rain tomorrow?' and it has three ways to answer. Alone, it writes weather-shaped text. With search, it relays someone else's forecast. With a tool, the numbers come from the tool. One study replayed 117 cases built from real weather alerts: with no alert feed, the assistant gave false reassurance in 37.7 percent of the alert cases. Real data fixed it. A disclaimer did not.

**Bridge:** Next: all three paths, played on Simon.

**Light touch:** Path one is my uncle at Thanksgiving: confident, fluent, and has never once looked at a radar.

### Simulated: three answers on Simon (9:15, 1:15) · Simulated, in the slide

![Slide 18](img/slides/s18.jpg) ![Slide 19](img/slides/s19.jpg)

**Demo: PLAY.** Scripted simulation in slide 19. Play scene 6 to 8 (about 20 seconds each). Behind schedule? Skip to scene 8 and point at the real tool table.

**Say:** Play scenes 6, 7 and 8. "The words are scripted to show the three documented paths. In scene 8 the table is real tool output. Only path three gives you numbers you could send a truck on."

**Bridge:** "So let's load the data for real."

**Light touch:** If someone asks "is this scripted?": "Yes, and it says so on the screen. Unlike most demos."

### Live: Ask the season (10:30, 2:00) · Live, in the slide · ★ highlight

![Slide 20](img/slides/s20.jpg) ![Slide 21](img/slides/s21.jpg) ![Slide 22](img/slides/s22.jpg)

**Why lean on it:** The money shot: the chat assistant with data, and the refusal.

**Demo: OPEN.** Use the copy in slide 22, built-in (offline) mode. No network or model needed, and it is the moment the talk turns on. Only connect a real model if you rehearsed it on this exact Wi-Fi.

**Say:** "This assistant has the whole season loaded, and in this mode there is no language model at all. It picks a tool and fills a template, so it cannot invent a number. Watch the trace on the right." Ask questions 1 to 3. Then, slowly, question 4: will it rain tomorrow in Puerto Vallarta? Let it decline. Pause. If you rehearsed a model, connect it and ask question 2 again. Last, untick Data tools and ask once more: that is path one, live.

**Bridge:** That refusal is right tool, right time in miniature: the assistant knows which question isn't its job.

**Light touch:** "The only AI I know that says 'I don't know' on the first try. I'm told it's a feature. My manager calls it a growth area."

### How the chat assistant is wired (12:30, 0:15) · Slides

![Slide 23](img/slides/s23.jpg)

**Say:** Five tools, one data file. The model picks the tool and writes the words; the tool supplies every number. Now swap the season file for your customer's cases, claims or tickets. Same pattern. That's the bit to steal.

**Bridge:** Next: the whole chain from open data to a person deciding.

### Open data, verified the same day, in front of a person (12:45, 0:30) · Slides

![Slide 24](img/slides/s24.jpg)

**Say:** Left to right. Open data anyone can reach, nothing to license. One pipeline in one container, wherever you need it. Every forecast verified against what happened, re-run daily. A chat assistant that only reads those verified numbers, with a trace. And a person at the end who makes the call. That is why it scales to any deployment and still ends in human judgement.

**Bridge:** Next question: how small can the box get?

**Light touch:** Open data: the only buffet where the food gets checked against reality every morning.

## Stops 5 and 6: small boxes, big picture

### What runs where, honestly (13:15, 0:30) · Slides

![Slide 25](img/slides/s25.jpg) ![Slide 26](img/slides/s26.jpg)

**Say:** Honest version. The starting state still comes from a supercomputer at ECMWF and NOAA. But a 10-day AI forecast is about 1 GB of weights and roughly two and a half minutes on one A100. A whole season's comparison fits in a laptop container. And the chat assistant runs on a small local model.

**Bridge:** That's the claim. Next, the laptop proves it.

**Light touch:** The laptop does not replace the supercomputer. It removes the queue, and the queue was most of the forecast.

### On a laptop (13:45, 1:00) · Recording

![Slide 27](img/slides/s27.jpg)

**Demo: PLAY.** Recording, not live typing. A live terminal at minute 14 is how talks run long. Only run the scorecard query live if you are ahead.

**Say:** Let it play. "Three commands. Replay and score a storm in a container, no GPU. Run the same query tool the chat calls. Serve a small model locally with RamaLama and point Ask the season at it. The commands are real; the output is shortened."

**Bridge:** From one laptop to four tiers of hardware.

**Light touch:** The only hurricane model that has ever flown economy class.

### Hardware in four tiers (14:45, 0:15) · Slides

![Slide 28](img/slides/s28.jpg)

**Say:** Point at tier 3 only. "Two cores and two gigabytes. That is a forecast cache at a port, a clinic or on a ship, and it keeps working when the link dies at landfall, which is exactly when links die."

**Bridge:** First half done: that was the two AIs. Now zoom out to systems.

### Zoom out (animated) (15:00, 1:00) · Slides

![Slide 29](img/slides/s29.jpg) ![Slide 30](img/slides/s30.jpg)

**Demo: PLAY.** Animated zoom-out. Talk over it; it is the bridge to the second half.

**Say:** Let it run. "Start on the two AIs we just saw, side by side on OpenShift AI. Pull back: they sit in a data centre, fed by open data and burst capacity in the cloud, pushing forecasts to laptops, ports and ships at the edge. Underneath it all, one platform: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible and ACM."

**Bridge:** "That was the atmosphere. Now the same rule for systems."

**Light touch:** Every architecture slide eventually zooms out until it's a logo. I promise to stop just before that.

### In the atmosphere, scale picks the tool (16:00, 0:15) · Slides

![Slide 31](img/slides/s31.jpg)

**Say:** Three scales. Steering flow, thousands of kilometres: any global grid sees it, AI wins. Inner core, tens of kilometres: needs a 2 km nest, physics wins. Tornado, hundreds of metres: radar and a forecaster on duty.

**Bridge:** Same rule, next slide, for data centres.

### Scale picks the tool, in the sky and in the data centre (16:15, 1:00) · Slides · ★ highlight

![Slide 32](img/slides/s32.jpg)

**Why lean on it:** The thesis, out loud: scale picks the tool, in the sky and in the data centre.

**Say:** Here's the thesis, out loud. One storm, one analyst: a laptop. Their storm, their sites: a desk-side node. Every cycle, many users: a cluster with OpenShift AI, the forecast model on KServe, the language model behind Models-as-a-Service with quotas. A site where the link fails: MicroShift. Right tool, right time, right size. Same images all the way down.

**Bridge:** Next: who owns which rung.

**Light touch:** Nobody buys a cluster to answer one question about one storm. Well, nobody who has seen the invoice.

### Four rungs, one platform (17:15, 0:30) · Slides

![Slide 33](img/slides/s33.jpg)

**Say:** Data, information, knowledge, judgement. The chat assistant is a great knowledge rung and a terrible information rung. And the forecaster still decides: asked whether AI replaces them, NHC said 'a resounding no.'

**Bridge:** Behind schedule? Cut this one. Next: beyond NOAA.

## Stops 7 and 8: other territories and takeaways

### One forecast service, every account (17:45, 0:45) · Slides

![Slide 34](img/slides/s34.jpg) ![Slide 35](img/slides/s35.jpg)

**Say:** Beyond NOAA, and these are discovery ideas, not claims about what agencies do today. Fed Civ: FEMA staging. For Trudy at 96 hours the AI was 20 kilometres off and physics about 460, and that decides which state gets the trucks. LEJ: Bureau of Prisons evacuations, Coast Guard port conditions. Financials: IRS relief and the contact-centre surge after a declaration. Whose account is on this slide? Good, come find me after.

**Bridge:** That's weather. Next, any mission.

**Light touch:** Four hundred and sixty kilometres is the difference between staging supplies in the right state and sending them on a very scenic road trip.

### Every mission has a steering current and a tornado (18:30, 0:30) · Slides

![Slide 36](img/slides/s36.jpg)

**Say:** Every account has a steering current, the slow signal a model can forecast, and a tornado, the fast, rare event that needs a detector and a person on duty. Two discovery questions for your next meeting: what's your steering current, and what's your tornado?

**Bridge:** Those two questions lead straight into the takeaways.

**Light touch:** If your customer says they have no tornadoes, ask about the last change freeze.

### Takeaways (19:00, 0:45) · Slides · ★ highlight

![Slide 37](img/slides/s37.jpg)

**Why lean on it:** The takeaways. Slow down here; this is what they repeat to customers.

**Say:** Slow down. Read only the five bold phrases. One: there are two kinds of AI. Two: AI won where, physics won how strong. Three: a chat assistant is only as good as the tool it calls. Four: it fits on a laptop. Five: scale picks the tool and the platform. Then: "Tomorrow, open Ask the season with a customer and ask it three questions. That is the whole demo."

**Bridge:** Close the loop: "So, will it rain tomorrow? Ask the forecast. Then ask the assistant to explain it."

**Light touch:** And if anyone asks the chatbot about tomorrow, it'll say it doesn't know. Which makes it the most honest forecaster in the building.

### Leave-behind and Questions (19:45, 0:15 spare) · Slides

![Slide 38](img/slides/s38.jpg)

**Demo: POINT.** Point at the links and say "it's all on Pages". Opening one now eats your 15 seconds of spare.

**Say:** "Every demo is linked here; the deck is on Pages as slides and PowerPoint. Thank you." Take one question.

**Light touch:** If there's an awkward silence: "No questions means it was either perfect or very confusing. I'll take either."

## Q&A backup (after the appendix lead, not timed)

### Could an AI forecast model just use a finer grid? (slide 41)

![Slide 41](img/slides/s41.jpg)

**Say:** Yes in principle; the graph mesh can be refined. What holds it at about a quarter degree is what it learns from. ERA5 is a 31 km record, and hurricanes in it are too weak, so the network never sees a sharp eyewall. Training scores a global average error, so a 30 km ring barely registers. And halving the spacing means four times the points. People are pushing finer: Aurora at 0.1 degree, CorrDiff down to 2 km over Taiwan. But notice where the fine data comes from: physics models. Hybrid again.

**Light touch:** You can't learn to draw eyelashes from a passport photo.

### What is ERA5? (slide 42)

![Slide 42](img/slides/s42.jpg)

**Say:** ECMWF's reanalysis. Take one frozen version of the forecast model, replay every observation since 1940 through data assimilation, and you get a consistent hourly picture of the whole atmosphere on a quarter-degree grid. It's free and it's what every AI weather model trained on. It isn't ground truth: it's the best model-plus-observation estimate, and it's soft on hurricanes.

**Light touch:** ERA5 is the textbook every AI weather model studied. Great textbook. Blurry photos of hurricanes.

### How is an AI forecast model trained? (slide 43)

![Slide 43](img/slides/s43.jpg)

**Say:** Cut decades of ERA5 into 6-hour pairs. The network learns to turn one state into the next, and the error against ERA5 is what training reduces. Then it practises on its own predictions for several steps so it doesn't drift, and it's fine-tuned on today's operational analyses. GraphCast took about three weeks on 32 TPUs, AIFS about a week on 64 GPUs. After that, a 10-day forecast is a minute or two.

**Light touch:** Three weeks of training, then it works for minutes a day. Honestly, I'd like that contract.

### What does "the 6-hour step" mean? (slide 44)

![Slide 44](img/slides/s44.jpg)

**Say:** The model learned one move: now to 6 hours from now. To reach day 10, it feeds its own answer back in, 40 times. Six hours matches the 00, 06, 12 and 18 UTC analyses it learned from. The catch is that small errors compound step to step, which is why training practises several steps in a row and why far-out AI forecasts look smoother.

**Light touch:** A forecaster who can only see 6 hours ahead, but is allowed to ask themselves 40 times in a row.

### How were the demos made? (slide 45)

![Slide 45](img/slides/s45.jpg)

**Say:** One pipeline, one file, three demos. A Python pipeline in one container pulls the open forecasts from NOAA on AWS and ECMWF on Google Cloud, finds the storms, and scores every forecast against where the storm really went. That makes one file, season.js. The replay draws it, the simulation quotes it, and Ask the season answers from it, offline by default or with a real model through Ollama, RamaLama or OpenShift AI. Even the slides are Markdown, built with Marp.

**Light touch:** The most expensive piece of infrastructure in this talk is the coffee.

### Where does it run, and where are the docs? (slide 46)

![Slide 46](img/slides/s46.jpg)

**Say:** Everything you saw today is static files on GitHub Pages, from a public repository. The same container image runs on OpenShift, where a CronJob refreshes the data every morning, and on a laptop with Podman, no network needed. The README on GitHub has every build step, and the links are on this slide.

**Light touch:** Same image on the laptop, the cluster and the edge. If that sounds familiar, you've been listening.

## If something breaks

| What happened | What to do and say |
| --- | --- |
| Season replay won't load | Open the backup slide with the two-minute recorded walkthrough. "Here's one I made earlier." |
| The live model won't answer | Switch Ask the season to Built-in (offline). "The model is thinking. The tools never needed it." |
| No network at all | The PowerPoint has the walkthrough and laptop videos embedded, and the built-in chat runs from a downloaded copy of the repository. |
| Running long | Cut the four-rungs slide (0:30) or the up-front cost slide (0:30), and shorten stop 7 to the accounts graphic. |
