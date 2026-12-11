#!/usr/bin/env python3
"""Write the presenter talk track for the 20-minute talk, as a web page and as Markdown.

    python3 tools/build-talk-track.py

  presentation/right-tool-20/talk-track.html   presenter directions, then per slide: picture | Say / Bridge / Light touch | Background and Q&A
  presentation/right-tool-20/talk-track.md     the same in Markdown

Slide pictures are presentation/right-tool-20/img/slides/sNN.jpg (NN = slide number in deck.md).
The same text is kept in the Claude Doc "Will it rain tomorrow? Forecasting the Storm: talk track"; edit both together."""
from __future__ import annotations

import os
import re
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'presentation', 'right-tool-20')

THESIS = ("There are two kinds of AI in weather: one predicts the atmosphere, one predicts the next word. "
          "Right tool, right time, right size means putting each on the right data, on the right box, for the right decision, "
          "with a person making the call. That is a platform job, and it is our job.")
THESIS_SHORT = 'Two kinds of AI. Right tool, right time, right size. A human makes the call.'
TAKEAWAYS = [
    ('There are two kinds of AI.', 'Forecast models predict the world and get a report card every day; chat assistants predict words and need a forecast behind them.'),
    ('AI won where, physics won how strong.', '2026 eastern Pacific, 72 h: AIFS 89 km vs IFS 114. Strength: AI 30 to 41 kt too weak. Hybrid, not replacement.'),
    ('A chat assistant is only as good as the tool it calls.', 'Load the data, show the trace, let it decline what it cannot know.'),
    ('It fits on a laptop.', 'Replay, forecast and chat run in Red Hat containers, then move unchanged to OpenShift and the edge.'),
    ('Scale picks the tool and the platform.', 'Right tool, right time, right size, for every account that has its own weather.'),
]
# first slide of an entry -> why to lean on it
HIGHLIGHT = {
    3: 'The map. If the room only remembers one picture, make it this one.',
    6: 'The line people quote back: measurably wrong vs fluently wrong.',
    7: 'The proof. Real forecasts, scored against reality, AI beating physics on track.',
    13: 'The "it\'s not just the grid" argument. Steering and eyewall, both columns.',
    19: 'The money shot: the chat assistant with data, and the refusal.',
    31: 'The thesis, out loud: scale picks the tool, in the sky and in the data centre.',
    36: 'The takeaways. Slow down here; this is what they repeat to customers.',
}
# first slide of an entry -> (call, why). OPEN = click into it live; PLAY = it runs inside the slide; POINT = point and move on
DEMO = {
    2: ('POINT', 'The launch buttons are for later. Opening a tab now costs 20 seconds and the room\'s attention.'),
    7: ('OPEN', 'Use the copy embedded in slide 9. It is static files on Pages, so the risk is low, and it is the proof everything else leans on. If it will not load, jump to the backup recording.'),
    11: ('PLAY', 'Animated graphic, not a demo. Let it loop once while you talk; do not wait for it.'),
    12: ('PLAY', 'Animated graphic. One loop is enough.'),
    17: ('PLAY', 'Scripted simulation in slide 18. Play scene 6 to 8 (about 20 seconds each). Behind schedule? Skip to scene 8 and point at the real tool table.'),
    19: ('OPEN', 'Use the copy in slide 21, built-in (offline) mode. No network or model needed, and it is the moment the talk turns on. Only connect a real model if you rehearsed it on this exact Wi-Fi.'),
    26: ('PLAY', 'Recording, not live typing. A live terminal at minute 14 is how talks run long. Only run the scorecard query live if you are ahead.'),
    28: ('PLAY', 'Animated zoom-out. Talk over it; it is the bridge to the second half.'),
    37: ('POINT', 'Point at the links and say "it\'s all on Pages". Opening one now eats your 15 seconds of spare.'),
}
S = [  # (stop heading or None, slides, title, start, length, kind, say, bridge, light)
    ('Open and stop 1: two kinds of AI', [1], 'Title', '0:00', '0:15', 'Slides',
     "Hi everyone, I'm Brad Michael Scalio, and today is about two very different things we both call AI, shown working, on one real hurricane season. And yes, read the stamp: certified not made by AI. AI helped with the graphics, thanks Robert. The rest of the bad decisions are all mine.",
     'The promise: two AIs, real demos, a job for SAs. Next, the route: eight stops and a clock.',
     "Twenty minutes, two kinds of AI and zero org charts. I checked twice."),
    (None, [2], 'The route', '0:15', '0:15', 'Slides',
     "Eight stops, four demos. One question carries all of it: will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision? Hold on to that question. And watch for these boxes: each one comes back on its section title, so you always know where we are.",
     'That question comes back in stop 4, when the chat assistant politely refuses to answer it. Next, how the stops connect.', ''),
    (None, [3], 'How it all connects', '', '', 'Slides',
     "Here's the whole talk on one page. Top: one use case, the 2026 eastern Pacific hurricane season and Hurricane Simon off Puerto Vallarta. Under it: one scored data file, 222 forecasts from five models, checked against where the storms actually went. Every pink box is a demo, and every demo reads that same file: the season replay, the chatbot examples, Ask the season, and the laptop. The grey band is the same platform from edge to data centre to cloud. Thesis: two kinds of AI, right tool, right time, right size, and a human makes the call.",
     'Now, stop 1. Watch for the stop box on each section title: it is the same box as on the route.',
     "If you only photograph one slide today, make it this one. Phones up, I'll wait two seconds."),
    (None, [4, 5], 'Two ways to forecast', '0:30', '1:00', 'Slides',
     "Quick show of hands: who has used a chatbot this week? Keep it up if you've used an AI weather model. Right, that gap is the talk. Physics models solve the equations, hours on a supercomputer. AI forecast models, GraphCast, AIFS, AIGFS, learned the six-hour jump from 40-plus years of past weather and do it in minutes on one GPU. Same observations in. And along the bottom: a graph neural network is not a chatbot.",
     'That is the forecasting AI. Next, side by side with the chat kind.',
     "Training took a week on 64 GPUs; running it takes minutes on one. The only thing in IT that gets faster after the project ends."),
    (None, [6], 'Forecast model vs chat assistant', '1:30', '1:30', 'Slides',
     'Read three rows only: predicts, scored, fails by. "The forecast model gets a report card every single day against what actually happened. The chat assistant gets no report card. When the forecast is wrong, you can measure it. When the chat assistant is wrong, it sounds fantastic. Predictive gives you a number. Generative gives you language."',
     '"Let me show you each one working." Go to the season replay.',
     "One is measurably wrong. The other is fluently wrong. I've managed both kinds of engineer."),
    ('Stops 2 to 4: the demos', [7, 8, 9], 'Live: replay Hurricane Simon', '3:00', '2:00', 'Live, in the slide',
     'All twelve hurricanes of the 2026 eastern Pacific. Five models forecast each one, and every forecast is scored against where the storm really went. This is Simon, forecast made 9 October. The white line is reality. At 72 hours: AIFS 34 kilometres off. The European physics model 119. GFS 206. Now click Peak wind. Simon hit 134 knots; AIFS said 27. Right place, wrong strength. Hold that thought.',
     'First AI, running. Next: why it nails where and misses strength.',
     '34 kilometres after three days. My GPS has done worse in a parking garage.'),
    (None, [10], 'What the forecast AI showed', '5:00', '0:30', 'Slides',
     "Whole season, same story. Track: AI wins; AIFS 89 kilometres at 72 hours against 114 for the physics model it was built beside. Strength: AI loses, 30 to 41 knots too weak at 48 hours. So it's hybrid, not replacement. Anyone who tells you AI replaced the forecaster this year didn't look at the intensity column.",
     'Now the why, in three slides: the eyewall, the steering, both side by side.', ''),
    (None, [11], 'The grid window (animated)', '5:30', '0:45', 'Slides',
     "Why it misses strength. A model only sees features several grid boxes wide; the red square is that window. On the 28-kilometre AI grid, the window is wider than the whole eyewall, so the peak gets averaged away. Watch it step down to 2 kilometres, the hurricane model's nest, and the eyewall appears. Idealized storm, an illustration, not model output; the real numbers are on the right.",
     'Scale shows up here for the first time. It comes back in stop 6 for systems.',
     "Through a 28-kilometre box, a Category 4 eyewall looks like a stiff breeze. It's the weather version of a 240p video call."),
    (None, [12], 'Steering is big enough for every grid (animated)', '', '', 'Slides',
     "Now why it nails the track. A hurricane doesn't steer itself; it's carried by a ridge thousands of kilometres wide. The purple box is the AI grid's window, about 200 kilometres. The ridge is some fifteen windows wide. Every global model, AI or physics, can see the river. Only the 2 kilometre nest can see the eyewall.",
     'If every grid sees the steering, the grid cannot explain why AI won. Next slide tests that.',
     "The hurricane is a cork in a river. The AI didn't need a better microscope; it needed a better map of the river."),
    (None, [13], 'Both comparisons: steering and eyewall', '', '', 'Slides',
     "Two columns, two answers. Steering: AIFS and IFS start from the same analysis. AIFS 89 kilometres, IFS 114, on a grid three times coarser. AIGFS against GFS, 121 against 143. The 2 kilometre nest wasn't best on track either. So the track win is learning: four decades of how big patterns move. Eyewall: here the grid wins. Strength bias about minus 40 knots on AI grids, minus 20 for physics, minus 5 at 2 kilometres. Simon near peak: HAFS-A 110 knots, AIFS 40, observed 130. One season, our own tracker, say that out loud.",
     'The grid buys the eyewall; the learning buys the steering. Next: what that learning cost.',
     "A bigger supercomputer buys you a sharper eyewall. It doesn't buy you a better sense of direction. I've met people like that."),
    (None, [14], 'The cost was paid once, up front', '', '', 'Slides',
     'Physics: knowledge built by people over decades, and you pay again on every run, on a supercomputer. AI: about a week on 64 GPUs, paid once by ECMWF, then about two and a half minutes a forecast on one GPU. And the honest row: both still start from the same analysis, so the observing system matters as much as ever.',
     "Cheap forecasts turn 'can we afford to run it?' into 'where should it run?'. That's the second half. First, the other AI.",
     "It's a gym membership that actually works: all the pain up front, then you just show up for two and a half minutes."),
    (None, [15, 16], 'Three paths, only one is a forecast', '6:15', '0:45', 'Slides',
     "The other AI. Ask a chat assistant 'will it rain tomorrow?' and it has three ways to answer. Alone, it writes weather-shaped text. With search, it relays someone else's forecast. With a tool, the numbers come from the tool. One study replayed 117 cases built from real weather alerts: with no alert feed, the assistant gave false reassurance in 37.7 percent of the alert cases. Real data fixed it. A disclaimer did not.",
     'Next: all three paths, played on Simon.',
     'Path one is my uncle at Thanksgiving: confident, fluent, and has never once looked at a radar.'),
    (None, [17, 18], 'Simulated: three answers on Simon', '7:00', '1:15', 'Simulated, in the slide',
     'Play scenes 6, 7 and 8. "The words are scripted to show the three documented paths. In scene 8 the table is real tool output. Only path three gives you numbers you could send a truck on."',
     '"So let\'s load the data for real."', 'If someone asks "is this scripted?": "Yes, and it says so on the screen. Unlike most demos."'),
    (None, [19, 20, 21], 'Live: Ask the season', '8:15', '2:00', 'Live, in the slide',
     '"This assistant has the whole season loaded, and in this mode there is no language model at all. It picks a tool and fills a template, so it cannot invent a number. Watch the trace on the right." Ask questions 1 to 3. Then, slowly, question 4: will it rain tomorrow in Puerto Vallarta? Let it decline. Pause. If you rehearsed a model, connect it and ask question 2 again. Last, untick Data tools and ask once more: that is path one, live.',
     "That refusal is right tool, right time in miniature: the assistant knows which question isn't its job.",
     "\"The only AI I know that says 'I don't know' on the first try. I'm told it's a feature. My manager calls it a growth area.\""),
    (None, [22], 'How the chat assistant is wired', '10:15', '0:30', 'Slides',
     "Five tools, one data file. The model picks the tool and writes the words; the tool supplies every number. Now swap the season file for your customer's cases, claims or tickets. Same pattern. That's the bit to steal.",
     'Next: the whole chain from open data to a person deciding.', ''),
    (None, [23], 'Open data, verified the same day, in front of a person', '', '', 'Slides',
     'Left to right. Open data anyone can reach, nothing to license. One pipeline in one container, wherever you need it. Every forecast verified against what happened, re-run daily. A chat assistant that only reads those verified numbers, with a trace. And a person at the end who makes the call. That is why it scales to any deployment and still ends in human judgement.',
     'Next question: how small can the box get?',
     'Open data: the only buffet where the food gets checked against reality every morning.'),
    ('Stops 5 and 6: small boxes, big picture', [24, 25], 'What runs where, honestly', '10:45', '0:45', 'Slides',
     "Honest version. The starting state still comes from a supercomputer at ECMWF and NOAA. But a 10-day AI forecast is about 1 GB of weights and roughly two and a half minutes on one A100. A whole season's comparison fits in a laptop container. And the chat assistant runs on a small local model.",
     "That's the claim. Next, the laptop proves it.",
     'The laptop does not replace the supercomputer. It removes the queue, and the queue was most of the forecast.'),
    (None, [26], 'On a laptop', '11:30', '1:00', 'Recording',
     'Let it play. "Three commands. Replay and score a storm in a container, no GPU. Run the same query tool the chat calls. Serve a small model locally with RamaLama and point Ask the season at it. The commands are real; the output is shortened."',
     "From one laptop to four tiers of hardware.",
     'The only hurricane model that has ever flown economy class.'),
    (None, [27], 'Hardware in four tiers', '12:30', '0:45', 'Slides',
     'Point at tier 3 only. "Two cores and two gigabytes. That is a forecast cache at a port, a clinic or on a ship, and it keeps working when the link dies at landfall, which is exactly when links die."',
     'First half done: that was the two AIs. Now zoom out to systems.', ''),
    (None, [28, 29], 'Zoom out (animated)', '13:15', '1:00', 'Slides',
     "Let it run. \"Start on the two AIs we just saw, side by side on OpenShift AI. Pull back: they sit in a data centre, fed by open data and burst capacity in the cloud, pushing forecasts to laptops, ports and ships at the edge. Underneath it all, one platform: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible and ACM.\"",
     '"That was the atmosphere. Now the same rule for systems."',
     "Every architecture slide eventually zooms out until it's a logo. I promise to stop just before that."),
    (None, [30], 'In the atmosphere, scale picks the tool', '14:15', '0:30', 'Slides',
     'Three scales. Steering flow, thousands of kilometres: any global grid sees it, AI wins. Inner core, tens of kilometres: needs a 2 km nest, physics wins. Tornado, hundreds of metres: radar and a forecaster on duty.',
     'Same rule, next slide, for data centres.', ''),
    (None, [31], 'Scale picks the tool, in the sky and in the data centre', '14:45', '1:00', 'Slides',
     "Here's the thesis, out loud. One storm, one analyst: a laptop. Their storm, their sites: a desk-side node. Every cycle, many users: a cluster with OpenShift AI, the forecast model on KServe, the language model behind Models-as-a-Service with quotas. A site where the link fails: MicroShift. Right tool, right time, right size. Same images all the way down.",
     'Next: who owns which rung.',
     'Nobody buys a cluster to answer one question about one storm. Well, nobody who has seen the invoice.'),
    (None, [32], 'Four rungs, one platform', '15:45', '0:30', 'Slides',
     "Data, information, knowledge, judgement. The chat assistant is a great knowledge rung and a terrible information rung. And the forecaster still decides: asked whether AI replaces them, NHC said 'a resounding no.'",
     "Behind schedule? Cut this one. Next: beyond NOAA.", ''),
    ('Stops 7 and 8: other territories and takeaways', [33, 34], 'One forecast service, every account', '16:15', '1:00', 'Slides',
     'Beyond NOAA, and these are discovery ideas, not claims about what agencies do today. Fed Civ: FEMA staging. For Trudy at 96 hours the AI was 20 kilometres off and physics about 460, and that decides which state gets the trucks. LEJ: Bureau of Prisons evacuations, Coast Guard port conditions. Financials: IRS relief and the contact-centre surge after a declaration. Whose account is on this slide? Good, come find me after.',
     "That's weather. Next, any mission.",
     'Four hundred and sixty kilometres is the difference between staging supplies in the right state and sending them on a very scenic road trip.'),
    (None, [35], 'Every mission has a steering current and a tornado', '17:15', '1:00', 'Slides',
     "Every account has a steering current, the slow signal a model can forecast, and a tornado, the fast, rare event that needs a detector and a person on duty. Two discovery questions for your next meeting: what's your steering current, and what's your tornado?",
     'Those two questions lead straight into the takeaways.',
     'If your customer says they have no tornadoes, ask about the last change freeze.'),
    (None, [36], 'Takeaways', '18:15', '1:30', 'Slides',
     'Slow down. Read only the five bold phrases. One: there are two kinds of AI. Two: AI won where, physics won how strong. Three: a chat assistant is only as good as the tool it calls. Four: it fits on a laptop. Five: scale picks the tool and the platform. Then: "Tomorrow, open Ask the season with a customer and ask it three questions. That is the whole demo."',
     'Close the loop: "So, will it rain tomorrow? Ask the forecast. Then ask the assistant to explain it."',
     "And if anyone asks the chatbot about tomorrow, it'll say it doesn't know. Which makes it the most honest forecaster in the building."),
    (None, [37], 'Leave-behind and Questions', '19:45', '0:15 spare', 'Slides',
     '"Every demo is linked here; the deck is on Pages as slides and PowerPoint. Thank you." Take one question.', '',
     "If there's an awkward silence: \"No questions means it was either perfect or very confusing. I'll take either.\""),
]
QA = [  # (slides, question, say, light) - the untimed Q&A backup after the appendix lead
    ([40], 'Could an AI forecast model just use a finer grid?',
     "Yes in principle; the graph mesh can be refined. What holds it at about a quarter degree is what it learns from. ERA5 is a 31 km record, and hurricanes in it are too weak, so the network never sees a sharp eyewall. Training scores a global average error, so a 30 km ring barely registers. And halving the spacing means four times the points. People are pushing finer: Aurora at 0.1 degree, CorrDiff down to 2 km over Taiwan. But notice where the fine data comes from: physics models. Hybrid again.",
     "You can't learn to draw eyelashes from a passport photo."),
    ([41], 'What is ERA5?',
     "ECMWF's reanalysis. Take one frozen version of the forecast model, replay every observation since 1940 through data assimilation, and you get a consistent hourly picture of the whole atmosphere on a quarter-degree grid. It's free and it's what every AI weather model trained on. It isn't ground truth: it's the best model-plus-observation estimate, and it's soft on hurricanes.",
     "ERA5 is the textbook every AI weather model studied. Great textbook. Blurry photos of hurricanes."),
    ([42], 'How is an AI forecast model trained?',
     "Cut decades of ERA5 into 6-hour pairs. The network learns to turn one state into the next, and the error against ERA5 is what training reduces. Then it practises on its own predictions for several steps so it doesn't drift, and it's fine-tuned on today's operational analyses. GraphCast took about three weeks on 32 TPUs, AIFS about a week on 64 GPUs. After that, a 10-day forecast is a minute or two.",
     "Three weeks of training, then it works for minutes a day. Honestly, I'd like that contract."),
    ([43], 'What does "the 6-hour step" mean?',
     "The model learned one move: now to 6 hours from now. To reach day 10, it feeds its own answer back in, 40 times. Six hours matches the 00, 06, 12 and 18 UTC analyses it learned from. The catch is that small errors compound step to step, which is why training practises several steps in a row and why far-out AI forecasts look smoother.",
     "A forecaster who can only see 6 hours ahead, but is allowed to ask themselves 40 times in a row."),
    ([44], 'How were the demos made?',
     "One pipeline, one file, three demos. A Python pipeline in one container pulls the open forecasts from NOAA on AWS and ECMWF on Google Cloud, finds the storms, and scores every forecast against where the storm really went. That makes one file, season.js. The replay draws it, the simulation quotes it, and Ask the season answers from it, offline by default or with a real model through Ollama, RamaLama or OpenShift AI. Even the slides are Markdown, built with Marp.",
     "The most expensive piece of infrastructure in this talk is the coffee."),
    ([45], 'Where does it run, and where are the docs?',
     "Everything you saw today is static files on GitHub Pages, from a public repository. The same container image runs on OpenShift, where a CronJob refreshes the data every morning, and on a laptop with Podman, no network needed. The README on GitHub has every build step, and the links are on this slide.",
     "Same image on the laptop, the cluster and the edge. If that sounds familiar, you've been listening."),
]
BREAKS = [
    ("Season replay won't load", 'Open the backup slide with the two-minute recorded walkthrough. "Here\'s one I made earlier."'),
    ("The live model won't answer", 'Switch Ask the season to Built-in (offline). "The model is thinking. The tools never needed it."'),
    ('No network at all', 'The PowerPoint has the walkthrough and laptop videos embedded, and the built-in chat runs from a downloaded copy of the repository.'),
    ('Running long', 'Cut the four-rungs slide (0:30) or the up-front cost slide (0:30), and shorten stop 7 to the accounts graphic.'),
]

BACKGROUND = {  # first slide of an entry -> [(heading, text)]: depth to draw on if asked, not to read out
    1: [('The two kinds of AI in one line', 'Predictive AI maps measurements to a number you can check later (a forecast, a track, a risk score). Generative AI maps a prompt to likely next words. Both are neural networks; what they are trained on and how they are scored is what separates them.'),
        ('If someone asks "is this a sales pitch?"', 'The numbers come from open NOAA and ECMWF data, scored by the repo\'s own pipeline. Red Hat shows up as the place it runs, not as the source of the science.')],
    3: [('What each box is', 'Replay = the season scored against observed tracks (predictive AI). Simulation = three scripted answers to the same question. Ask the season = a chat assistant whose numbers come from tools over the same data file (generative AI with tools). Laptop = the same containers offline.')],
    4: [('Physics NWP (IFS, GFS, HAFS)', 'Solves the fluid-dynamics and thermodynamics equations of the atmosphere on a 3D grid, stepping forward in minutes. Data assimilation (for example 4D-Var at ECMWF) blends millions of observations with the last forecast to make the starting analysis. IFS runs at about 9 km; HAFS nests down to 2 km around a hurricane.'),
        ('Learned models (GraphCast, AIFS, AIGFS, Pangu, FourCastNet)', 'No equations at run time. A neural network learned from decades of ERA5 how the atmosphere changes in 6 hours, and repeats that step. It still needs the physics system\'s analysis to start from.'),
        ('Graph neural network, plainly', 'The globe becomes a graph: points are nodes, links between neighbours are edges. Each round of "message passing" every node collects messages from its neighbours and updates itself. GraphCast encodes the 0.25° grid onto an icosahedral multi-mesh (about 40,000 nodes, edges from short to thousands of km), runs 16 rounds of message passing, and decodes back to the grid. About 36.7 million parameters.'),
        ('AIFS architecture', 'ECMWF\'s model, operational since 2025: a graph encoder and decoder around a transformer processor (attention over the mesh), roughly 31 km grid. Pre-trained on ERA5, then fine-tuned on ECMWF operational analyses.'),
        ('Related Q&A', 'Slides 40 (finer grid), 41 (ERA5), 42 (training), 43 (6-hour step).')],
    6: [('Why "report card" matters', 'Every forecast verifies: 72 hours later the storm is somewhere, and the error in km is a fact. Language output has no such daily ground truth, so quality has to be checked with tests, traces and humans.'),
        ('Is a GNN a kind of LLM?', 'No. Both can use attention or transformer blocks, but a forecast model\'s inputs and outputs are physical fields on a grid, not text tokens, and it is trained to minimise error against the atmosphere, not to predict the next word.')],
    7: [('What the replay computes', 'For every advisory time in the 2026 eastern Pacific season it pulls each model\'s forecast track, finds the storm with the repo\'s tracker, and measures great-circle distance to the observed position at 24 to 120 hours. Data: season.js in demo/data.'),
        ('Where the data comes from', 'NOAA open data on AWS (GFS, AIGFS, HAFS-A), ECMWF open data on Google Cloud (IFS, AIFS), observed tracks from TCVitals. Preliminary until NHC\'s Tropical Cyclone Reports are final.')],
    10: [('Why AI is weak on strength', 'Training minimises average error over the whole globe; sharp peaks cost little and get smoothed. ERA5 itself under-represents hurricane peak winds. Result: tracks good, intensity biased low (here 30 to 41 kt too weak at 48 h).'),
         ('One season caveat', 'One basin, one season, our own tracker. NHC\'s 2025 verification (GDMI 87.3 nm at 120 h vs official 111.9) points the same way, but say "consistent with", not "proves".')],
    11: [('What the animation shows', 'An idealized storm, not model output. The red square is the smallest feature a grid can resolve (several grid boxes). At 28 km the eyewall fits inside one window and the peak averages away; at 13, 9 and finally 2 km it appears.'),
         ('Related Q&A', 'Slide 40: why not just run AI on a finer grid.')],
    12: [('Steering flow', 'Large-scale winds through the depth of the troposphere (a subtropical ridge, a trough) carry the storm. They are thousands of km wide, so every global grid resolves them; skill comes from how well the model predicts their evolution, which is what learning from 40-plus years of data is good at.')],
    13: [('Fair comparison', 'AIFS vs IFS is the cleanest pair: same centre, same starting analysis, different engine. AIGFS vs GFS is the NOAA pair. Grid alone does not explain the track result because AIFS is coarser than IFS and still wins.')],
    14: [('Training cost in numbers', 'AIFS: about a week on 64 A100 GPUs. GraphCast: about 3 weeks on 32 TPU v4. The weights file is about 1 GB. Inference: a 10-day forecast in a couple of minutes on one GPU, against about an hour on thousands of CPU cores for a physics run.'),
         ('What did not get cheaper', 'Observations and data assimilation. The analysis every model starts from still comes from the physics system.')],
    15: [('Three paths for a chat assistant', 'Alone: the model generates plausible weather text from training data, with no current information. Search: it relays a page it found, so quality is the page\'s. Tool: it calls a function that returns verified numbers and only writes the words around them.'),
         ('Why tools, not fine-tuning', 'Fine-tuning changes style and recall, not freshness. Tomorrow\'s forecast did not exist at training time; only a tool can fetch it.')],
    17: [('What the simulation is', 'A scripted replay, labelled simulated: the three answers are written to show the three paths, and the tool numbers are real values from season.js.')],
    19: [('How Ask the season works', 'Offline mode: a built-in answerer routes the question to one of five tools and fills a template, so there is no model at all. Live mode: an OpenAI-compatible model (Ollama, RamaLama or OpenShift AI) chooses the tool, the page runs it, and the model writes the answer. The trace shows each call.'),
         ('Why it declines "will it rain tomorrow?"', 'No tool holds tomorrow\'s forecast, so the honest answer is "I don\'t have that". That refusal is the feature.')],
    22: [('The pattern to reuse', 'Tool calling: the model emits a structured request (tool name plus arguments), the application runs it and returns JSON, the model answers from that. Swap season.js for claims, cases or tickets and nothing else changes.')],
    23: [('The open data chain', 'NOAA and ECMWF publish forecasts openly on AWS and Google Cloud. One container ingests, tracks and verifies daily. The chat assistant reads only verified numbers. A person makes the call. Every link can be inspected.')],
    24: [('What runs where', 'Analysis and physics runs: national supercomputers. AI forecast: one GPU (about 2.5 minutes for 10 days on an A100). Season comparison and chat: a laptop container. Small local language model: a laptop or edge box.')],
    27: [('Tier 3 detail', 'Two cores and 2 GB is enough to serve a cached forecast and the built-in chat; it does not run the AI model. That is the point for disconnected sites.')],
    28: [('Bridge into the platform half', 'Edge (MicroShift), data centre (OpenShift), cloud (OpenShift on any cloud): the same container images, so the laptop demo is the production shape.')],
    30: [('Three scales in the sky', 'Synoptic (thousands of km, days): AI strong. Mesoscale core (tens of km, hours): high-resolution physics. Convective and tornado scale (hundreds of m, minutes): radar, nowcasting and a forecaster.')],
    31: [('Platform words, plainly', 'OpenShift AI: model serving and pipelines on OpenShift. KServe: the component that serves the forecast model as an endpoint. Models-as-a-Service: a shared language-model endpoint with per-team quotas. MicroShift: a small OpenShift for edge devices that keeps running offline.')],
    32: [('Data, information, knowledge, judgement', 'Data: raw fields. Information: verified forecast numbers. Knowledge: explanation and context, where a chat assistant helps. Judgement: the forecaster or emergency manager. The assistant must never be the information rung.')],
    33: [('Discovery ideas, not claims', 'FEMA staging, Bureau of Prisons evacuations, Coast Guard port conditions, IRS disaster relief and contact-centre surge are questions to ask, not statements about what those agencies run.')],
    35: [('How to use the two questions', '"What is your steering current?" finds the slow, forecastable signal (demand, caseload, claims). "What is your tornado?" finds the rare fast event that needs detection and a human (fraud spike, outage, surge).')],
    40: [('Grid spacings in this talk', 'GraphCast 0.25° (about 28 km), AIFS about 31 km, IFS about 9 km, HAFS-A nest 2 km. Halving spacing means about 4 times the points and more training compute.')],
    41: [('ERA5 facts', '1940 to present, hourly, 0.25° grid, 137 levels, made with a fixed IFS version and 4D-Var. Free from the Copernicus Climate Data Store.')],
    42: [('What is minimised', 'A weighted squared error between predicted and ERA5 fields, weighted by grid-cell area and level. Later training stages roll several 6-hour steps forward so the model learns from its own errors.')],
    43: [('Other step choices', 'GenCast (Google DeepMind\'s ensemble model) uses 12-hour steps. Pangu-Weather chains separate 1, 3, 6 and 24-hour models to cut the number of steps.')],
    44: [('Where to point', 'Pipeline and data: demo/data/season.js. Chat: presentation/right-tool-20/chat.html. Slides: deck.md built with Marp. All in the public weather-ai repository.')],
    45: [('Hosting in one line', 'GitHub Pages for the static demos, the same container image on OpenShift with a daily CronJob, and Podman on a laptop for offline.')],
    36: [('If you only remember one thing', 'Two kinds of AI, each with a job. Measure the predictive one, tool the generative one, and run both where the decision is made.')],
}

DIRECTIONS = [
    ('Before you start (10 minutes before)', [
        'Open <a href="slides.html">slides.html</a> in Chrome or Edge. Press <b>P</b> for presenter view: it opens a window with the current slide, the next slide, the notes (Say, Bridge, joke) and a timer. Put that window on your laptop screen and the slides on the projector.',
        'Click through to slides 9, 18 and 21 once so the embedded demos load and cache.',
        'Set Ask the season (slide 21) to <b>Built-in (offline)</b> unless you rehearsed a live model on this Wi-Fi.',
        'Have <a href="right-tool-20.pptx">right-tool-20.pptx</a> on the desktop as the no-network fallback (it has the videos embedded).',
        'Keep this page open on a phone or second screen. The middle column is what to say; the right column is backup for questions.']),
    ('Keys in slides.html', [
        '<b>→ / Space / Page Down</b> next, <b>← / Page Up</b> back. A presentation clicker works.',
        '<b>F</b> fullscreen. <b>P</b> presenter view (notes and timer). <b>O</b> overview of all slides; click one to jump.',
        'Type a slide number in the address bar as <code>slides.html#21</code> to jump straight there.',
        'Inside an embedded demo, click into it to use it; click outside it (on the slide edge) before pressing the arrow keys again.']),
    ('Timing', [
        '19:45 with 15 seconds spare. Times are not on the slides; they are in each row below and in the presenter notes.',
        'Checkpoints: replay demo (slide 9) at 3:35, chat demo (slide 19) at 10:15, zoom-out (slide 28) at 15:00, takeaways (slide 36) at 19:00.',
        'Running long: cut the four-rungs slide or the up-front cost slide (30 seconds each), shorten stop 7 to the accounts graphic.']),
    ('Demos', [
        '<b>OPEN</b> = click into it live. <b>PLAY</b> = it runs by itself while you talk. <b>POINT</b> = point and move on. The full list is in the table below; each row also shows it.',
        'The three animations (slides 11, 12, 29) play by themselves in slides.html and in PowerPoint. In the Google Slides copy, click the red <b>Play animation</b> button on the slide.']),
    ('Questions', [
        'After slide 37, press <b>→</b> three times to reach the first Q&amp;A backup slide (40 to 45), or jump with <code>slides.html#40</code>. The right column below tells you which backup slide answers which question.']),
]


CLOCK = re.compile(r'<div class="clock">([0-9:]+) · ([^<]+)</div>')


def deck_times():
    """Start and length of every entry, read from the slide clocks in deck.md."""
    parts = open(os.path.join(DIR, 'deck.md')).read().split('\n---\n')[1:]
    clocks = {}
    for n, part in enumerate(parts, 1):
        m = CLOCK.search(part)
        if m:
            clocks[n] = (m.group(1), m.group(2).strip())
    out = []
    for e in S:
        timed = [clocks[n] for n in e[1] if n in clocks and re.match(r'\d+:\d\d( spare)?$', clocks[n][1])]
        start = timed[0][0]
        secs = sum(int(d.split()[0].split(':')[0]) * 60 + int(d.split()[0].split(':')[1]) for _, d in timed)
        length = f'{secs // 60}:{secs % 60:02d}' + (' spare' if timed[-1][1].endswith('spare') else '')
        out.append(e[:3] + (start, length) + e[5:])
    return out


def bgcol(n):
    items = BACKGROUND.get(n, [])
    body = ''.join(f'<h4>{escape(a)}</h4><p>{escape(b)}</p>' for a, b in items) or '<p style="color:#6a6e73">Nothing extra needed here.</p>'
    return f'<div class="bg"><div class="lab">Background</div>{body}</div>'


def page():
    css = """:root{--ink:#151515;--muted:#4d4d4d;--soft:#f2f2f2;--line:#d2d2d2;--red:#ee0000;--blue:#0066cc}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 "Red Hat Text",Helvetica,Arial,sans-serif;color:var(--ink);background:#fff}
h1,h2,h3{font-family:"Red Hat Display",Helvetica,Arial,sans-serif;margin:0 0 .4em;letter-spacing:-.01em}
a{color:var(--blue)}.mast{background:#151515;color:#fff;border-bottom:4px solid var(--red);padding:20px 5vw}
.mast h1{font-size:clamp(26px,3.4vw,40px)}.mast p{color:#c7c7c7;margin:.2em 0 0}.mast a{color:#92c5f9}
main{max-width:1240px;margin:0 auto;padding:24px 5vw 60px}h2.stop{margin:40px 0 12px;padding-bottom:6px;border-bottom:4px solid var(--red);font-size:28px}
.entry{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1.15fr) minmax(0,1fr);gap:24px;padding:18px 0;border-bottom:1px solid var(--line)}
.bg{background:#f5f9fd;border-left:4px solid var(--blue);padding:4px 14px 10px;font-size:14.5px}.bg .lab{color:var(--blue)}.bg h4{font:700 14px "Red Hat Display",sans-serif;margin:10px 0 2px}.bg p{margin:0}
.colhead{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1.15fr) minmax(0,1fr);gap:24px;position:sticky;top:0;background:#fff;z-index:2;padding:8px 0;border-bottom:2px solid var(--ink);font:700 13px "Red Hat Text",sans-serif;text-transform:uppercase;letter-spacing:.06em}
.dir{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;margin:8px 0 18px}.dir div{border:1px solid var(--line);border-top:4px solid var(--ink);border-radius:4px;padding:10px 14px}.dir h3{font-size:17px}.dir ul{margin:0;padding-left:18px}.dir li{margin:4px 0}
.views{position:fixed;right:14px;bottom:14px;z-index:5;background:#151515;border-radius:6px;padding:6px;display:flex;gap:4px}.views button{font:700 13px "Red Hat Text",sans-serif;background:#333;color:#fff;border:0;border-radius:4px;padding:6px 10px;cursor:pointer}.views button.on{background:var(--red)}
body.nobg .bg,body.nobg .colhead span:nth-child(3){display:none}body.nobg .entry,body.nobg .colhead{grid-template-columns:minmax(0,300px) minmax(0,1fr)}
body.script .thumbs,body.script .bg,body.script .colhead,body.script .hl,body.script .demo,body.script .bridge,body.script .light,body.script .lab{display:none}body.script .entry{grid-template-columns:1fr;padding:8px 0}body.script .say{font-size:19px}
@media(max-width:980px){.entry,.colhead{grid-template-columns:1fr}.colhead{display:none}}
.thumbs{display:grid;gap:8px}.thumbs img{width:100%;border:1px solid var(--line);border-radius:3px;display:block}
.meta{font:700 13px "Red Hat Mono",monospace;color:var(--muted);margin-bottom:4px}.kind{display:inline-block;font:700 12px "Red Hat Text",sans-serif;border:1px solid var(--line);border-radius:999px;padding:1px 8px;margin-left:8px;color:var(--muted)}
.kind.live{border-color:#3d7317;color:#3d7317}.kind.sim{border-color:#c46100;color:#c46100}
h3{font-size:21px}.lab{font:700 12px "Red Hat Text",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--red);margin-top:10px}
.say{font-size:17px}.bridge{color:var(--muted)}.light{background:var(--soft);border-left:4px solid var(--red);padding:8px 12px;margin-top:6px}
.thesis{background:#151515;color:#fff;border-left:6px solid var(--red);padding:16px 20px;font-size:20px;margin:8px 0 18px}.thesis b{color:#ff8a8a}
.star{display:inline-block;background:var(--red);color:#fff;font:700 12px "Red Hat Text",sans-serif;border-radius:999px;padding:1px 9px;margin-left:8px}
.hl{background:#fff4f4;border:1px solid #f9a8a8;border-radius:4px;padding:8px 12px;margin-top:8px}
.demo{border:2px solid var(--ink);border-radius:4px;padding:8px 12px;margin-top:8px}.demo b.c{font:700 13px "Red Hat Mono",monospace;padding:1px 8px;border-radius:3px;color:#fff;background:#3d7317;margin-right:6px}.demo b.c.POINT{background:#6a6e73}.demo b.c.PLAY{background:#c46100}
ol.tk li{margin:4px 0}
table{border-collapse:collapse;width:100%;margin-top:10px}th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{background:#151515;color:#fff}
@media print{.mast{background:#fff;color:#151515}.entry{break-inside:avoid}.views{display:none}}"""
    h = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         '<title>Will it rain tomorrow? Forecasting the Storm: talk track</title><link rel="stylesheet" href="../../demo/fonts/fonts.css">', f'<style>{css}</style></head><body>',
         '<header class="mast"><h1>Will it rain tomorrow? Forecasting the Storm: talk track</h1>',
         '<p>Everything for the 20-minute talk on one page: presenter directions, the thesis, what to say on each slide, and a background column with the deeper detail (two kinds of AI, physics vs learned models, graph networks, training) and which Q&amp;A slide answers which question. 19:45 with 15 seconds spare; times are not shown on the slides, only here and in the presenter notes. '
         '<a href="slides.html">Slides</a> · <a href="right-tool-20.pptx">PowerPoint</a> · <a href="chat.html">Ask the season</a> · <a href="../../script.html">Script and page index</a></p></header><main>',
         f'<div class="thesis"><b>Thesis.</b> {escape(THESIS)}</div>',
         '<h2>Presenter directions</h2><div class="dir">' + ''.join(f'<div><h3>{escape(t)}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>' for t, items in DIRECTIONS) + '</div>',
         '<h2>The five takeaways</h2><ol class="tk">' + ''.join(f'<li><b>{escape(a)}</b> {escape(b)}</li>' for a, b in TAKEAWAYS) + '</ol>',
         '<h2>Highlights: lean on these slides</h2><table><tr><th>Slide</th><th>Why</th></tr>' + ''.join(f'<tr><td><a href="slides.html#{n}">{n}</a></td><td>{escape(w)}</td></tr>' for n, w in sorted(HIGHLIGHT.items())) + '</table>',
         '<h2>Demos: open it, let it play, or just point</h2><p><b>OPEN</b> = click into it live. <b>PLAY</b> = it runs inside the slide while you talk. <b>POINT</b> = point at it and move on.</p><table><tr><th>Slide</th><th>Call</th><th>Why</th></tr>' + ''.join(f'<tr><td><a href="slides.html#{n}">{n}</a></td><td><b>{c}</b></td><td>{escape(w)}</td></tr>' for n, (c, w) in sorted(DEMO.items())) + '</table>',
         '<h2>Slide by slide</h2><p><b>Say</b> is written to be spoken. <b>Bridge</b> ties the slide to the ones around it. <b>Light touch</b> is one optional joke: use it if the room is warm, skip it if you are behind. <b>Background</b> is for you and for questions, not to read out. Click a slide picture to open that slide. The buttons at the bottom right switch between all three columns, no background, and a plain script to read straight through.</p>',
         '<div class="colhead"><span>Slide</span><span>Say it</span><span>Background and Q&amp;A</span></div>']
    for stop, slides, title, start, length, kind, say, bridge, light in S:
        if stop:
            h.append(f'<h2 class="stop">{escape(stop)}</h2>')
        k = 'live' if kind.startswith('Live') else 'sim' if kind.startswith('Sim') else ''
        th = ''.join(f'<a href="slides.html#{n}"><img src="img/slides/s{n:02d}.jpg" alt="Slide {n}" loading="lazy"></a>' for n in slides)
        n0 = slides[0]
        star = '<span class="star">★ highlight</span>' if n0 in HIGHLIGHT else ''
        extra = (f'<div class="hl"><b>Why lean on it:</b> {escape(HIGHLIGHT[n0])}</div>' if n0 in HIGHLIGHT else '') + (f'<div class="demo"><b class="c {DEMO[n0][0]}">{DEMO[n0][0]}</b>{escape(DEMO[n0][1])}</div>' if n0 in DEMO else '')
        h.append(f'<section class="entry"><div class="thumbs">{th}</div><div><div class="meta">{start} · {escape(length)}<span class="kind {k}">{escape(kind)}</span>{star}</div><h3>{escape(title)}</h3>{extra}'
                 f'<div class="lab">Say</div><div class="say">{escape(say)}</div>'
                 + (f'<div class="lab">Bridge</div><div class="bridge">{escape(bridge)}</div>' if bridge else '')
                 + (f'<div class="lab">Light touch</div><div class="light">{escape(light)}</div>' if light else '') + '</div>' + bgcol(n0) + '</section>')
    h.append('<h2 class="stop">Q&amp;A backup (after the appendix lead, not timed)</h2>')
    for slides, q, say, light in QA:
        th = ''.join(f'<a href="slides.html#{n}"><img src="img/slides/s{n:02d}.jpg" alt="Slide {n}" loading="lazy"></a>' for n in slides)
        h.append(f'<section class="entry"><div class="thumbs">{th}</div><div><div class="meta">Slide {slides[0]} · if asked</div><h3>{escape(q)}</h3>'
                 f'<div class="lab">Say</div><div class="say">{escape(say)}</div><div class="lab">Light touch</div><div class="light">{escape(light)}</div></div>' + bgcol(slides[0]) + '</section>')
    h.append('<h2 class="stop">If something breaks</h2><table><tr><th>What happened</th><th>What to do and say</th></tr>'
             + ''.join(f'<tr><td>{escape(a)}</td><td>{escape(b)}</td></tr>' for a, b in BREAKS) + '</table>')
    h.append('<p style="color:#6a6e73;font-size:13px;margin-top:30px">Numbers: weather-ai demo/data/season.js (2026 eastern Pacific, verified against NHC/JTWC fixes, preliminary) and the sources on each slide. The grid-window storm is idealized. Agency use cases are discovery ideas. Background figures: GraphCast (Lam et al., Science 2023), AIFS (ECMWF documentation), ERA5 (Copernicus).</p></main>'
             '<div class="views" role="group" aria-label="View"><button data-v="" class="on">3 columns</button><button data-v="nobg">No background</button><button data-v="script">Script only</button></div>'
             '<script>document.querySelectorAll(".views button").forEach(b=>b.onclick=()=>{document.body.className=b.dataset.v;document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x===b));});</script></body></html>')
    return '\n'.join(h)


def md():
    out = ['# Will it rain tomorrow? Forecasting the Storm: talk track', '', 'The 20-minute talk, slide by slide. 19:45 with 15 seconds spare; times are not shown on the slides, only here and in the presenter notes. [Slides](slides.html) · [PowerPoint](right-tool-20.pptx) · [Ask the season](chat.html)', '',
           f'> **Thesis.** {THESIS}', '', '## Presenter directions', ''] + sum(([f'### {t}', ''] + ['- ' + re.sub(r'<[^>]+>', '', x).replace('&amp;', '&') for x in items] + [''] for t, items in DIRECTIONS), []) + ['## The five takeaways', ''] + [f'{i}. **{a}** {b}' for i, (a, b) in enumerate(TAKEAWAYS, 1)] + ['',
           '## Highlights: lean on these slides', '', '| Slide | Why |', '| --- | --- |'] + [f'| {n} | {w} |' for n, w in sorted(HIGHLIGHT.items())] + ['',
           '## Demos: open it, let it play, or just point', '', 'OPEN = click into it live. PLAY = it runs inside the slide while you talk. POINT = point at it and move on.', '', '| Slide | Call | Why |', '| --- | --- | --- |'] + [f'| {n} | **{c}** | {w} |' for n, (c, w) in sorted(DEMO.items())] + ['', '## Slide by slide', '']
    for stop, slides, title, start, length, kind, say, bridge, light in S:
        if stop:
            out += [f'## {stop}', '']
        n0 = slides[0]
        out += [f'### {title} ({start}, {length}) · {kind}' + (' · ★ highlight' if n0 in HIGHLIGHT else ''), '', ' '.join(f'![Slide {n}](img/slides/s{n:02d}.jpg)' for n in slides), '']
        if n0 in HIGHLIGHT:
            out += [f'**Why lean on it:** {HIGHLIGHT[n0]}', '']
        if n0 in DEMO:
            out += [f'**Demo: {DEMO[n0][0]}.** {DEMO[n0][1]}', '']
        out += [f'**Say:** {say}', '']
        for a, b in BACKGROUND.get(n0, []):
            out += [f'> **Background, {a}:** {b}', '']
        if bridge:
            out += [f'**Bridge:** {bridge}', '']
        if light:
            out += [f'**Light touch:** {light}', '']
    out += ['## Q&A backup (after the appendix lead, not timed)', '']
    for slides, q, say, light in QA:
        out += [f'### {q} (slide {slides[0]})', '', ' '.join(f'![Slide {n}](img/slides/s{n:02d}.jpg)' for n in slides), '', f'**Say:** {say}', '', f'**Light touch:** {light}', ''] + sum(([f'> **Background, {a}:** {b}', ''] for a, b in BACKGROUND.get(slides[0], [])), [])
    out += ['## If something breaks', '', '| What happened | What to do and say |', '| --- | --- |'] + [f'| {a} | {b} |' for a, b in BREAKS]
    return '\n'.join(out) + '\n'


NOTE = re.compile(r'\n*<!--\nTALK TRACK[\s\S]*?-->\n?')


def notes():
    """Put the talk track into the presenter notes of deck.md (a second note per slide, marked TALK TRACK)."""
    path = os.path.join(DIR, 'deck.md')
    parts = open(path).read().split('\n---\n')
    for e in S:
        for i, n in enumerate(e[1]):
            part = NOTE.sub('\n', parts[n]).rstrip('\n')
            if i == 0:
                txt = (f'★ HIGHLIGHT: {HIGHLIGHT[n]}\n\n' if n in HIGHLIGHT else '') + (f'DEMO: {DEMO[n][0]}. {DEMO[n][1]}\n\n' if n in DEMO else '') + f'Say: {e[6]}' + (f'\n\nBridge: {e[7]}' if e[7] else '') + (f'\n\nLight touch: {e[8]}' if e[8] else '')
                if n == 1:
                    txt = f'THESIS: {THESIS_SHORT}\n\n' + txt
            else:
                txt = f'Continues "{e[2]}" from slide {e[1][0]}.'
            parts[n] = part + '\n\n<!--\nTALK TRACK · ' + txt.replace('--', '-') + '\n-->\n'
    for slides, q, say, light in QA:
        n = slides[0]
        part = NOTE.sub('\n', parts[n]).rstrip('\n')
        parts[n] = part + '\n\n<!--\nTALK TRACK · Say: ' + say.replace('--', '-') + '\n\nLight touch: ' + light + '\n-->\n'
    open(path, 'w').write('\n---\n'.join(parts))
    print('wrote talk track into the notes of presentation/right-tool-20/deck.md')


def main():
    global S
    S = deck_times()
    notes()
    for name, txt in (('talk-track.html', page()), ('talk-track.md', md())):
        with open(os.path.join(DIR, name), 'w', encoding='utf-8') as f:
            f.write(txt)
        print('wrote presentation/right-tool-20/' + name)


if __name__ == '__main__':
    main()
