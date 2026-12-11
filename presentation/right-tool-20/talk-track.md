# Right tool, right time: talk track

The 20-minute talk, slide by slide. 19:45 with 15 seconds spare. [Slides](slides.html) · [PowerPoint](right-tool-20.pptx) · [Ask the season](chat.html)

## Open and stop 1: two kinds of AI

### Title (0:00, 0:15) · Slides

![Slide 1](img/slides/s01.jpg)

**Say:** Today I'll show you two very different things we both call AI in weather. I'll show each one working. Then I'll show why picking the right one, at the right size, is the job of the people in this room. And point at the stamp: it's certified, not made by AI. AI helped with some of the graphics, thanks Robert, but the right tool at the right time today is mostly me.

**Bridge:** This sets the promise: two AIs, demos and a job for SAs. The next slide is the map.

**Light touch:** Twenty minutes, two kinds of AI, zero slides of org charts. I checked.

### Social contract (0:15, 0:30) · Slides

![Slide 2](img/slides/s02.jpg)

**Say:** Five ground rules before we start. One: say I. Tell us what you built and what your customer said, not what they say. Two: stop yelling 'it's AI' every time something is good, and stop treating using AI as cheating. Yes, AI experts, I'm looking at you. Three: no classholes allowed; professional courtesy for every colleague and every question. Four: if you want to play 'isn't SSH a protocol', we can take it offline and outside. Five: be a conversation, not an audience seeker; a collaborator, not an attention hog; a supporter, not a contrarian. If your first line is 'this won't work for my customer', try 'what would it take for my customer?'

**Bridge:** With the rules set, the next slide shows how every demo connects.

**Light touch:** Break a rule and the next coffee is on you. I've budgeted for at least three of mine.

### How it all connects (0:45, 0:30) · Slides

![Slide 3](img/slides/s03.jpg)

**Say:** Here's how it all hangs together. One use case on top: the 2026 eastern Pacific hurricane season, and Hurricane Simon off Puerto Vallarta. Under it, one scored data file: 222 forecasts from five models, checked against where the storms actually went, built once by one pipeline in one container. Every pink box reads that same file. The season replay shows how the forecasts performed. The chatbot examples show three ways a chat assistant can answer. Ask the season puts the chat assistant on top of the data. Small form factor runs it all on a laptop. Then the grey band: the same platform from the edge to the data centre to the cloud. Then other territories, and the takeaways.

**Bridge:** Next, the route: the same stops with the clock on them.

**Light touch:** If you lose track in the next twenty minutes, this is the slide to photograph.

### The route (1:15, 0:15) · Slides

![Slide 4](img/slides/s04.jpg)

**Say:** Eight stops, and four of them are live or simulated demos, the pink ones. One question carries the whole thing: will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision?

**Bridge:** That question comes back in stop 4, when the chat assistant politely declines to answer it.

### Two ways to forecast (1:30, 0:45) · Slides

![Slide 5](img/slides/s05.jpg) ![Slide 6](img/slides/s06.jpg)

**Say:** Forecasting kind first. Physics models solve the equations, and that takes hours on a supercomputer. The AI forecast models, Google DeepMind's GraphCast, ECMWF's AIFS and NOAA's AIGFS, learned the six-hour jump from 40-plus years of past weather. They do the same job in minutes on one GPU. Both start from the same observations. And along the bottom: a graph neural network is not a chatbot.

**Bridge:** This is the forecasting AI. The next slide puts it side by side with the chat kind.

**Light touch:** Training took about a week on 64 GPUs. Running it takes minutes on one. It's the only thing in IT that gets faster after the project ends.

### Forecast model vs chat assistant (2:15, 1:15) · Slides

![Slide 7](img/slides/s07.jpg)

**Say:** Read only three rows of the table: predicts, scored, fails by. "The forecast model gets a report card every day against what actually happened. The chat assistant does not. When the forecast model is wrong, you can measure it. When the chat assistant is wrong, it sounds great. Predictive gives a number. Generative gives language."

**Bridge:** "Let me show you each one," and go to the season replay.

**Light touch:** One of them is measurably wrong. The other is fluently wrong. I've managed both kinds of engineer.

## Stops 2 to 4: the demos

### Live: replay Hurricane Simon (3:30, 2:00) · Live, in the slide

![Slide 8](img/slides/s08.jpg) ![Slide 9](img/slides/s09.jpg) ![Slide 10](img/slides/s10.jpg)

**Say:** Here are all twelve hurricanes of the 2026 eastern Pacific season. Five models forecast each one, and every forecast is scored against where the storm actually went. This is Simon, forecast made on 9 October. The white line is reality. At 72 hours AIFS was 34 kilometres off. The European physics model was 119 and GFS 206. Now click Peak wind. Simon hit 134 knots, and AIFS said 27. It got the place right and the strength wrong.

**Bridge:** This is the first of the two AIs from the last slide, running. The next slide explains why it is good at where and weak on strength.

**Light touch:** 34 kilometres after three days. My GPS has done worse in a parking garage.

### What the forecast AI showed (5:30, 0:30) · Slides

![Slide 11](img/slides/s11.jpg)

**Say:** Across the season the AI models won on track. AIFS averaged 89 km at 72 hours against 114 for the physics model it was built beside. On intensity they lost: 30 to 41 knots too weak at 48 hours. So it's hybrid, not replacement.

**Bridge:** This states the pattern. The next three slides give the reasons: the eyewall grid window, steering, and both side by side.

### The grid window (animated) (6:00, 0:45) · Slides

![Slide 12](img/slides/s12.jpg)

**Say:** Here's why. A model can only see features several grid boxes wide; the red square is that window. On the 28-kilometre AI grid, the window is wider than the whole eyewall, so the peak gets averaged away. Watch it step down to 2 kilometres, the hurricane model's nest, and the eyewall appears. This storm is idealized, an illustration, not model output. The real season numbers are on the right.

**Bridge:** This is the first time scale shows up. It comes back in stop 6, where it applies to systems too.

**Light touch:** Through a 28-kilometre box, a Category 4 eyewall looks like a stiff breeze. It's the weather version of a 240p video call.

### Steering is big enough for every grid (animated) (6:45, 0:30) · Slides

![Slide 13](img/slides/s13.jpg)

**Say:** Now the other half of the scale story. A hurricane doesn't steer itself; it's carried by the flow around a ridge thousands of kilometres wide. Watch the storm ride it. The purple box is the AI grid's window, about 200 km. The ridge is some fifteen windows wide, so every global model, AI or physics, sees the steering. The eyewall fits inside one window, which is why only the 2 km nest gets the strength.

**Bridge:** If every grid sees the steering, the grid cannot explain why AI won the track. The next slide tests that with the season.

**Light touch:** The hurricane is basically a cork in a river. The AI didn't need a better microscope; it needed a better map of the river.

### Both comparisons: steering and eyewall (7:15, 0:45) · Slides

![Slide 14](img/slides/s14.jpg)

**Say:** Two columns, two answers. Steering: AIFS and IFS start from the same analysis; AIFS was 89 km at 72 hours and IFS 114, on a grid three times coarser. AIGFS against GFS, 121 against 143. The 2 km nest wasn't the best on track either. So the track win is what the network learned: four decades of how big patterns move. Now the eyewall column: here the grid wins. The strength bias shrinks from about minus 40 knots on the AI grids to minus 20 for physics and minus 5 at 2 km. Simon near its peak: HAFS-A said 110 knots, AIFS said 40, for an observed 130. One season, our own tracker: say that out loud.

**Bridge:** So the grid buys the eyewall and the learning buys the steering. The next slide shows what that learning cost, and when it was paid.

**Light touch:** A bigger supercomputer buys you a sharper eyewall. It does not buy you a better sense of direction. I've met people like that.

### The cost was paid once, up front (8:00, 0:30) · Slides

![Slide 15](img/slides/s15.jpg)

**Say:** One line per row. Physics: knowledge built by people over decades, and you pay for it again on every run, on a supercomputer. AI: about a week of training on 64 GPUs, paid once by ECMWF, then about two and a half minutes a forecast on one GPU. Be honest on the last row: both still start from the same analysis, so the observing system matters as much as ever.

**Bridge:** Cheap forecasts change the question from 'can we afford to run it?' to 'where should it run?', which is the second half of the talk. First, the other AI.

**Light touch:** It's like a gym membership that actually works: all the pain up front, and then it's just showing up for two and a half minutes.

### Three paths, only one is a forecast (8:30, 0:45) · Slides

![Slide 16](img/slides/s16.jpg) ![Slide 17](img/slides/s17.jpg)

**Say:** Now the other AI. Ask a chat assistant 'will it rain tomorrow?' and it can answer three ways. On its own, it continues weather-shaped text. With search, it relays someone else's forecast. With a tool, the numbers come from the tool. One study replayed 117 cases built from real weather-service alerts. With no alert feed, the assistant gave false reassurance in 37.7 percent of the alert cases. Real data fixed that; a disclaimer did not.

**Bridge:** This sets up the simulation, which plays all three paths on Simon.

**Light touch:** Path one is my uncle at Thanksgiving: confident, fluent, and he has never looked at a radar.

### Simulated: three answers on Simon (9:15, 1:15) · Simulated, in the slide

![Slide 18](img/slides/s18.jpg) ![Slide 19](img/slides/s19.jpg)

**Say:** Play scenes 6, 7 and 8, about 20 seconds each. "The assistant's words are scripted to show the three documented paths. In scene 8 the table is real tool output. Only path three has numbers you could act on."

**Bridge:** "So let's load the data and make it live."

### Live: Ask the season (10:30, 2:00) · Live, in the slide

![Slide 20](img/slides/s20.jpg) ![Slide 21](img/slides/s21.jpg) ![Slide 22](img/slides/s22.jpg)

**Say:** "This assistant has the season loaded. In this mode there's no language model at all. It picks a tool and fills a template, so it can't invent a number. Watch the trace on the right." Ask questions 1 to 3, then question 4, Will it rain tomorrow in Puerto Vallarta?, and let it decline. If you rehearsed a model, connect it and ask question 2 again. Finally, untick Data tools and ask once more to show path one live.

**Bridge:** The refusal is right tool, right time in miniature: the assistant knows which question isn't its job.

**Light touch:** On the refusal: "It is the only AI I know that says 'I don't know' on the first try. I'm told that's a feature."

### How the chat assistant is wired (12:30, 0:15) · Slides

![Slide 23](img/slides/s23.jpg)

**Say:** Five tools and one data file. The model picks the tool and writes the words; the tool supplies every number. Swap the season file for an account's cases, claims or tickets and the pattern holds.

**Bridge:** The wiring is the knowledge rung. The next slide shows the whole chain from open data to a decision.

### Open data, verified the same day, in front of a person (12:45, 0:30) · Slides

![Slide 24](img/slides/s24.jpg)

**Say:** Walk the five boxes left to right. Open data anyone can reach, with nothing to license. One pipeline in one container, wherever you need it. Every forecast verified against what happened, re-run daily. A chat assistant that reads only those verified numbers, with a trace. And a person at the end who makes the call. That is why it scales to any deployment and still ends in human judgement.

**Bridge:** Next question: how small can the box get?

**Light touch:** Open data is the only buffet where the food gets checked against reality every morning.

## Stops 5 and 6: small boxes, big picture

### What runs where, honestly (13:15, 0:30) · Slides

![Slide 25](img/slides/s25.jpg) ![Slide 26](img/slides/s26.jpg)

**Say:** Be honest about what moved. The starting state still comes from a supercomputer at ECMWF and NOAA. But a 10-day AI forecast is about 1 GB of weights and roughly two and a half minutes on one A100. Comparing a whole season fits in a laptop container. And the chat assistant you just saw can run on a small local model.

**Bridge:** That's the claim. The next slide shows it on a laptop.

**Light touch:** The laptop does not replace the supercomputer. It just removes the queue, and the queue was most of the forecast.

### On a laptop (13:45, 1:00) · Recording

![Slide 27](img/slides/s27.jpg)

**Say:** Let the recording play. "Three commands. Replay and score a storm in a container, no GPU. Run the same query tool the chat calls. Serve a small model locally with RamaLama, and point Ask the season at it. The recording is a mock: the commands are real and the output is shortened." If you have a terminal, run the scorecard query from tools/ask.py live. It takes about a second.

**Bridge:** From one laptop to the next slide's four tiers.

**Light touch:** This is the only hurricane model that has flown economy class.

### Hardware in four tiers (14:45, 0:15) · Slides

![Slide 28](img/slides/s28.jpg)

**Say:** Point at tier 3. "Two cores and two gigabytes. That's a forecast cache at a port, a clinic or a ship, and it keeps working when the link fails at landfall."

**Bridge:** Close the first half here. Everything so far has been about the two AIs. Now zoom out.

### Zoom out (animated) (15:00, 1:00) · Slides

![Slide 29](img/slides/s29.jpg) ![Slide 30](img/slides/s30.jpg)

**Say:** Let the animation run. "It starts on the two AIs we just saw, the forecast model and the chat assistant calling it, side by side on OpenShift AI. Pull back and that pair sits in a data centre. It's fed by open data and burst capacity in the cloud, and it pushes forecasts out to laptops, ports and ships at the edge. Underneath all of it is one platform: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible and ACM."

**Bridge:** "That was the first half. Now the systems."

**Light touch:** Every good architecture slide eventually zooms out until it's a logo. I promise to stop before that.

### In the atmosphere, scale picks the tool (16:00, 0:15) · Slides

![Slide 31](img/slides/s31.jpg)

**Say:** Three scales. The steering flow is thousands of kilometres, and any global grid sees it, so AI wins. The inner core is tens of kilometres and needs a 2 km nest, so physics wins. A tornado is hundreds of metres, so you need radar and a forecaster.

**Bridge:** This recalls the grid window from stop 2, ready for the turn on the next slide.

### Scale picks the tool, in the sky and in the data centre (16:15, 1:00) · Slides

![Slide 32](img/slides/s32.jpg)

**Say:** The same rule holds for systems. One storm and one analyst need a laptop. Their storm and their sites need a desk-side node. Every cycle for many users needs a cluster with OpenShift AI, with the forecast model on KServe and the language model behind Models-as-a-Service with quotas. A site where the link fails needs MicroShift. That's right tool, right time, right size.

**Bridge:** This is the thesis of the talk. The four rungs on the next slide say who owns what.

**Light touch:** Nobody buys a cluster to answer one question about one storm. Well, nobody who has seen the invoice.

### Four rungs, one platform (17:15, 0:30) · Slides

![Slide 33](img/slides/s33.jpg)

**Say:** Data, information, knowledge, judgement. The chat assistant is a great knowledge rung and a terrible information rung. The forecaster still decides; asked whether AI replaces them, NHC's answer was 'a resounding no.'

**Bridge:** If you're behind, this is the slide to cut. Next: beyond NOAA.

## Stops 7 and 8: other territories and takeaways

### One forecast service, every account (17:45, 0:45) · Slides

![Slide 34](img/slides/s34.jpg) ![Slide 35](img/slides/s35.jpg)

**Say:** Beyond NOAA, these are discovery ideas, not claims about what agencies do today. Fed Civ: FEMA staging. For Trudy at 96 hours the AI was 20 km off and physics about 460, and that decides which state gets the trucks. LEJ: Bureau of Prisons evacuations and Coast Guard port conditions. Financials: IRS relief and the contact-centre surge after a declaration.

**Bridge:** That's weather. The next slide makes it about any mission.

**Light touch:** Four hundred and sixty kilometres is the difference between staging supplies in the right state and giving them a very scenic road trip.

### Every mission has a steering current and a tornado (18:30, 0:30) · Slides

![Slide 36](img/slides/s36.jpg)

**Say:** Every account has a steering current, the slow signal a model can forecast, and a tornado, the fast, rare event that needs a detector and a person on duty. Ask two questions: what's your steering current, and what's your tornado?

**Bridge:** Those two questions lead into the takeaways.

**Light touch:** If your customer says they have no tornadoes, ask about the last change freeze.

### Takeaways (19:00, 0:45) · Slides

![Slide 37](img/slides/s37.jpg)

**Say:** Read only the five bold phrases: there are two kinds of AI; AI won where, physics won how strong; a chat assistant is only as good as the tool it calls; it fits on a laptop; scale picks the tool and the platform. Then: "Tomorrow, open Ask the season with a customer and ask it three questions. That's the whole demo."

**Bridge:** Callback to the opening question: "So, will it rain tomorrow? Ask the forecast. Then ask the assistant to explain it."

**Light touch:** And if anyone asks the chatbot about tomorrow, it will tell them it doesn't know. Which makes it the most honest forecaster in the building.

### Leave-behind and Questions (19:45, 0:15 spare) · Slides

![Slide 38](img/slides/s38.jpg)

**Say:** "Every demo is linked here, and the deck is on Pages as slides and as PowerPoint." Take one question.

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
