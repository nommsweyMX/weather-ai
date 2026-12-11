# Right tool, right time: talk track

The 20-minute talk, slide by slide. 19:45 with 15 seconds spare. [Slides](slides.html) · [PowerPoint](right-tool-20.pptx) · [Ask the season](chat.html)

## Open and stop 1: two kinds of AI

### Title (0:00, 0:15) · Slides

![Slide 1](img/slides/s01.jpg)

**Say:** Today I'll show you two very different things we both call AI in weather. I'll show each one working. Then I'll show why picking the right one, at the right size, is the job of the people in this room.

**Bridge:** This sets the promise: two AIs, demos and a job for SAs. The next slide is the map.

**Light touch:** Twenty minutes, two kinds of AI, zero slides of org charts. I checked.

### The route (0:15, 0:15) · Slides

![Slide 2](img/slides/s02.jpg)

**Say:** Eight stops, and four of them are live or simulated demos, the pink ones. One question carries the whole thing: will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision?

**Bridge:** That question comes back in stop 4, when the chat assistant politely declines to answer it.

### Two ways to forecast (0:30, 1:00) · Slides

![Slide 3](img/slides/s03.jpg) ![Slide 4](img/slides/s04.jpg)

**Say:** Forecasting kind first. Physics models solve the equations, and that takes hours on a supercomputer. The AI forecast models, Google DeepMind's GraphCast, ECMWF's AIFS and NOAA's AIGFS, learned the six-hour jump from 40-plus years of past weather. They do the same job in minutes on one GPU. Both start from the same observations. And along the bottom: a graph neural network is not a chatbot.

**Bridge:** This is the forecasting AI. The next slide puts it side by side with the chat kind.

**Light touch:** Training took about a week on 64 GPUs. Running it takes minutes on one. It's the only thing in IT that gets faster after the project ends.

### Forecast model vs chat assistant (1:30, 1:30) · Slides

![Slide 5](img/slides/s05.jpg)

**Say:** Read only three rows of the table: predicts, scored, fails by. "The forecast model gets a report card every day against what actually happened. The chat assistant does not. When the forecast model is wrong, you can measure it. When the chat assistant is wrong, it sounds great. Predictive gives a number. Generative gives language."

**Bridge:** "Let me show you each one," and go to the season replay.

**Light touch:** One of them is measurably wrong. The other is fluently wrong. I've managed both kinds of engineer.

## Stops 2 to 4: the demos

### Live: replay Hurricane Simon (3:00, 2:00) · Live, in the slide

![Slide 6](img/slides/s06.jpg) ![Slide 7](img/slides/s07.jpg) ![Slide 8](img/slides/s08.jpg)

**Say:** Here are all twelve hurricanes of the 2026 eastern Pacific season. Five models forecast each one, and every forecast is scored against where the storm actually went. This is Simon, forecast made on 9 October. The white line is reality. At 72 hours AIFS was 34 kilometres off. The European physics model was 119 and GFS 206. Now click Peak wind. Simon hit 134 knots, and AIFS said 27. It got the place right and the strength wrong.

**Bridge:** This is the first of the two AIs from the last slide, running. The next slide explains why it is good at where and weak on strength.

**Light touch:** 34 kilometres after three days. My GPS has done worse in a parking garage.

### What the forecast AI showed (5:00, 0:30) · Slides

![Slide 9](img/slides/s09.jpg)

**Say:** Across the season the AI models won on track. AIFS averaged 89 km at 72 hours against 114 for the physics model it was built beside. On intensity they lost: 30 to 41 knots too weak at 48 hours. So it's hybrid, not replacement.

**Bridge:** This states the pattern. The grid window shows the reason behind it.

### The grid window (animated) (5:30, 0:45) · Slides

![Slide 10](img/slides/s10.jpg)

**Say:** Here's why. A model can only see features several grid boxes wide; the red square is that window. On the 28-kilometre AI grid, the window is wider than the whole eyewall, so the peak gets averaged away. Watch it step down to 2 kilometres, the hurricane model's nest, and the eyewall appears. This storm is idealized, an illustration, not model output. The real season numbers are on the right.

**Bridge:** This is the first time scale shows up. It comes back in stop 6, where it applies to systems too.

**Light touch:** Through a 28-kilometre box, a Category 4 eyewall looks like a stiff breeze. It's the weather version of a 240p video call.

### Three paths, only one is a forecast (6:15, 0:45) · Slides

![Slide 11](img/slides/s11.jpg) ![Slide 12](img/slides/s12.jpg)

**Say:** Now the other AI. Ask a chat assistant 'will it rain tomorrow?' and it can answer three ways. On its own, it continues weather-shaped text. With search, it relays someone else's forecast. With a tool, the numbers come from the tool. One study replayed 117 cases built from real weather-service alerts. With no alert feed, the assistant gave false reassurance in 37.7 percent of the alert cases. Real data fixed that; a disclaimer did not.

**Bridge:** This sets up the simulation, which plays all three paths on Simon.

**Light touch:** Path one is my uncle at Thanksgiving: confident, fluent, and he has never looked at a radar.

### Simulated: three answers on Simon (7:00, 1:15) · Simulated, in the slide

![Slide 13](img/slides/s13.jpg) ![Slide 14](img/slides/s14.jpg)

**Say:** Play scenes 6, 7 and 8, about 20 seconds each. "The assistant's words are scripted to show the three documented paths. In scene 8 the table is real tool output. Only path three has numbers you could act on."

**Bridge:** "So let's load the data and make it live."

### Live: Ask the season (8:15, 2:00) · Live, in the slide

![Slide 15](img/slides/s15.jpg) ![Slide 16](img/slides/s16.jpg) ![Slide 17](img/slides/s17.jpg)

**Say:** "This assistant has the season loaded. In this mode there's no language model at all. It picks a tool and fills a template, so it can't invent a number. Watch the trace on the right." Ask questions 1 to 3, then question 4, Will it rain tomorrow in Puerto Vallarta?, and let it decline. If you rehearsed a model, connect it and ask question 2 again. Finally, untick Data tools and ask once more to show path one live.

**Bridge:** The refusal is right tool, right time in miniature: the assistant knows which question isn't its job.

**Light touch:** On the refusal: "It is the only AI I know that says 'I don't know' on the first try. I'm told that's a feature."

### How the chat assistant is wired (10:15, 0:30) · Slides

![Slide 18](img/slides/s18.jpg)

**Say:** Five tools and one data file. The model picks the tool and writes the words; the tool supplies every number. Swap the season file for an account's cases, claims or tickets and the pattern holds.

**Bridge:** Next question: how small can this get?

## Stops 5 and 6: small boxes, big picture

### What runs where, honestly (10:45, 0:45) · Slides

![Slide 19](img/slides/s19.jpg) ![Slide 20](img/slides/s20.jpg)

**Say:** Be honest about what moved. The starting state still comes from a supercomputer at ECMWF and NOAA. But a 10-day AI forecast is about 1 GB of weights and roughly two and a half minutes on one A100. Comparing a whole season fits in a laptop container. And the chat assistant you just saw can run on a small local model.

**Bridge:** That's the claim. The next slide shows it on a laptop.

**Light touch:** The laptop does not replace the supercomputer. It just removes the queue, and the queue was most of the forecast.

### On a laptop (11:30, 1:00) · Recording

![Slide 21](img/slides/s21.jpg)

**Say:** Let the recording play. "Three commands. Replay and score a storm in a container, no GPU. Run the same query tool the chat calls. Serve a small model locally with RamaLama, and point Ask the season at it. The recording is a mock: the commands are real and the output is shortened." If you have a terminal, run python3 tools/ask.py --scorecard live. It takes about a second.

**Bridge:** From one laptop to the next slide's four tiers.

**Light touch:** This is the only hurricane model that has flown economy class.

### Hardware in four tiers (12:30, 0:45) · Slides

![Slide 22](img/slides/s22.jpg)

**Say:** Point at tier 3. "Two cores and two gigabytes. That's a forecast cache at a port, a clinic or a ship, and it keeps working when the link fails at landfall."

**Bridge:** Close the first half here. Everything so far has been about the two AIs. Now zoom out.

### Zoom out (animated) (13:15, 1:00) · Slides

![Slide 23](img/slides/s23.jpg) ![Slide 24](img/slides/s24.jpg)

**Say:** Let the animation run. "It starts on the two AIs we just saw, the forecast model and the chat assistant calling it, side by side on OpenShift AI. Pull back and that pair sits in a data centre. It's fed by open data and burst capacity in the cloud, and it pushes forecasts out to laptops, ports and ships at the edge. Underneath all of it is one platform: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible and ACM."

**Bridge:** "That was the first half. Now the systems."

**Light touch:** Every good architecture slide eventually zooms out until it's a logo. I promise to stop before that.

### In the atmosphere, scale picks the tool (14:15, 0:30) · Slides

![Slide 25](img/slides/s25.jpg)

**Say:** Three scales. The steering flow is thousands of kilometres, and any global grid sees it, so AI wins. The inner core is tens of kilometres and needs a 2 km nest, so physics wins. A tornado is hundreds of metres, so you need radar and a forecaster.

**Bridge:** This recalls the grid window from stop 2, ready for the turn on the next slide.

### Scale picks the tool, in the sky and in the data centre (14:45, 1:00) · Slides

![Slide 26](img/slides/s26.jpg)

**Say:** The same rule holds for systems. One storm and one analyst need a laptop. Their storm and their sites need a desk-side node. Every cycle for many users needs a cluster with OpenShift AI, with the forecast model on KServe and the language model behind Models-as-a-Service with quotas. A site where the link fails needs MicroShift. That's right tool, right time, right size.

**Bridge:** This is the thesis of the talk. The four rungs on the next slide say who owns what.

**Light touch:** Nobody buys a cluster to answer one question about one storm. Well, nobody who has seen the invoice.

### Four rungs, one platform (15:45, 0:30) · Slides

![Slide 27](img/slides/s27.jpg)

**Say:** Data, information, knowledge, judgement. The chat assistant is a great knowledge rung and a terrible information rung. The forecaster still decides; asked whether AI replaces them, NHC's answer was 'a resounding no.'

**Bridge:** If you're behind, this is the slide to cut. Next: beyond NOAA.

## Stops 7 and 8: other territories and takeaways

### One forecast service, every account (16:15, 1:00) · Slides

![Slide 28](img/slides/s28.jpg) ![Slide 29](img/slides/s29.jpg)

**Say:** Beyond NOAA, these are discovery ideas, not claims about what agencies do today. Fed Civ: FEMA staging. For Trudy at 96 hours the AI was 20 km off and physics about 460, and that decides which state gets the trucks. LEJ: Bureau of Prisons evacuations and Coast Guard port conditions. Financials: IRS relief and the contact-centre surge after a declaration.

**Bridge:** That's weather. The next slide makes it about any mission.

**Light touch:** Four hundred and sixty kilometres is the difference between staging supplies in the right state and giving them a very scenic road trip.

### Every mission has a steering current and a tornado (17:15, 1:00) · Slides

![Slide 30](img/slides/s30.jpg)

**Say:** Every account has a steering current, the slow signal a predictive model can forecast: filing-season load, claims volume, demand by place. Every account also has a tornado, the fast, rare event that needs a detector and a person on duty. Ask two questions: what's your steering current, and what's your tornado? Now you're in a discovery conversation, not a weather lecture.

**Bridge:** Those two questions lead into the takeaways.

**Light touch:** If your customer says they have no tornadoes, ask about the last change freeze.

### Takeaways (18:15, 1:30) · Slides

![Slide 31](img/slides/s31.jpg)

**Say:** Read only the five bold phrases: there are two kinds of AI; AI won where, physics won how strong; a chat assistant is only as good as the tool it calls; it fits on a laptop; scale picks the tool and the platform. Then: "Tomorrow, open Ask the season with a customer and ask it three questions. That's the whole demo."

**Bridge:** Callback to the opening question: "So, will it rain tomorrow? Ask the forecast. Then ask the assistant to explain it."

**Light touch:** And if anyone asks the chatbot about tomorrow, it will tell them it doesn't know. Which makes it the most honest forecaster in the building.

### Leave-behind and Questions (19:45, 0:15 spare) · Slides

![Slide 32](img/slides/s32.jpg)

**Say:** "Every demo is linked here, and the deck is on Pages as slides and as PowerPoint." Take one question.

## If something breaks

| What happened | What to do and say |
| --- | --- |
| Season replay won't load | Open the backup slide with the two-minute recorded walkthrough. "Here's one I made earlier." |
| The live model won't answer | Switch Ask the season to Built-in (offline). "The model is thinking. The tools never needed it." |
| No network at all | The PowerPoint has the walkthrough and laptop videos embedded, and the built-in chat runs from a downloaded copy of the repository. |
| Running long | Cut the four-rungs slide (0:30) and shorten stop 7 to the accounts graphic. |
