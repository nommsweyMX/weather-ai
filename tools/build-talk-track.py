#!/usr/bin/env python3
"""Write the presenter talk track for the 20-minute talk, as a web page and as Markdown.

    python3 tools/build-talk-track.py

  presentation/right-tool-20/talk-track.html   slide pictures + Say / Bridge / Light touch, linked to the slides
  presentation/right-tool-20/talk-track.md     the same in Markdown

Slide pictures are presentation/right-tool-20/img/slides/sNN.jpg (NN = slide number in deck.md).
The same text is kept in the Claude Doc "Right tool, right time: talk track"; edit both together."""
from __future__ import annotations

import os
import re
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'presentation', 'right-tool-20')

S = [  # (stop heading or None, slides, title, start, length, kind, say, bridge, light)
    ('Open and stop 1: two kinds of AI', [1], 'Title', '0:00', '0:15', 'Slides',
     "Today I'll show you two very different things we both call AI in weather. I'll show each one working. Then I'll show why picking the right one, at the right size, is the job of the people in this room. And point at the stamp: it's certified, not made by AI. AI helped with some of the graphics, thanks Robert, but the right tool at the right time today is mostly me.",
     'This sets the promise: two AIs, demos and a job for SAs. The next slide is the map.',
     'Twenty minutes, two kinds of AI, zero slides of org charts. I checked.'),
    (None, [2], 'Social contract', '', '', 'Slides',
     "Five ground rules before we start. One: say I. Tell us what you built and what your customer said, not what they say. Two: stop yelling 'it's AI' every time something is good, and stop treating using AI as cheating. Yes, AI experts, I'm looking at you. Three: no classholes allowed; professional courtesy for every colleague and every question. Four: if you want to play 'isn't SSH a protocol', we can take it offline and outside. Five: be a conversation, not an audience seeker; a collaborator, not an attention hog; a supporter, not a contrarian. If your first line is 'this won't work for my customer', try 'what would it take for my customer?'",
     'With the rules set, the next slide shows how every demo connects.',
     "Break a rule and the next coffee is on you. I've budgeted for at least three of mine."),
    (None, [3], 'How it all connects', '', '', 'Slides',
     "Here's how it all hangs together. One use case on top: the 2026 eastern Pacific hurricane season, and Hurricane Simon off Puerto Vallarta. Under it, one scored data file: 222 forecasts from five models, checked against where the storms actually went, built once by one pipeline in one container. Every pink box reads that same file. The season replay shows how the forecasts performed. The chatbot examples show three ways a chat assistant can answer. Ask the season puts the chat assistant on top of the data. Small form factor runs it all on a laptop. Then the grey band: the same platform from the edge to the data centre to the cloud. Then other territories, and the takeaways.",
     'Next, the route: the same stops with the clock on them.',
     'If you lose track in the next twenty minutes, this is the slide to photograph.'),
    (None, [4], 'The route', '0:15', '0:15', 'Slides',
     'Eight stops, and four of them are live or simulated demos, the pink ones. One question carries the whole thing: will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision?',
     'That question comes back in stop 4, when the chat assistant politely declines to answer it.', ''),
    (None, [5, 6], 'Two ways to forecast', '0:30', '1:00', 'Slides',
     "Forecasting kind first. Physics models solve the equations, and that takes hours on a supercomputer. The AI forecast models, Google DeepMind's GraphCast, ECMWF's AIFS and NOAA's AIGFS, learned the six-hour jump from 40-plus years of past weather. They do the same job in minutes on one GPU. Both start from the same observations. And along the bottom: a graph neural network is not a chatbot.",
     'This is the forecasting AI. The next slide puts it side by side with the chat kind.',
     "Training took about a week on 64 GPUs. Running it takes minutes on one. It's the only thing in IT that gets faster after the project ends."),
    (None, [7], 'Forecast model vs chat assistant', '1:30', '1:30', 'Slides',
     'Read only three rows of the table: predicts, scored, fails by. "The forecast model gets a report card every day against what actually happened. The chat assistant does not. When the forecast model is wrong, you can measure it. When the chat assistant is wrong, it sounds great. Predictive gives a number. Generative gives language."',
     '"Let me show you each one," and go to the season replay.',
     "One of them is measurably wrong. The other is fluently wrong. I've managed both kinds of engineer."),
    ('Stops 2 to 4: the demos', [8, 9, 10], 'Live: replay Hurricane Simon', '3:00', '2:00', 'Live, in the slide',
     'Here are all twelve hurricanes of the 2026 eastern Pacific season. Five models forecast each one, and every forecast is scored against where the storm actually went. This is Simon, forecast made on 9 October. The white line is reality. At 72 hours AIFS was 34 kilometres off. The European physics model was 119 and GFS 206. Now click Peak wind. Simon hit 134 knots, and AIFS said 27. It got the place right and the strength wrong.',
     'This is the first of the two AIs from the last slide, running. The next slide explains why it is good at where and weak on strength.',
     '34 kilometres after three days. My GPS has done worse in a parking garage.'),
    (None, [11], 'What the forecast AI showed', '5:00', '0:30', 'Slides',
     'Across the season the AI models won on track. AIFS averaged 89 km at 72 hours against 114 for the physics model it was built beside. On intensity they lost: 30 to 41 knots too weak at 48 hours. So it\'s hybrid, not replacement.',
     'This states the pattern. The next three slides give the reasons: the eyewall grid window, steering, and both side by side.', ''),
    (None, [12], 'The grid window (animated)', '5:30', '0:45', 'Slides',
     "Here's why. A model can only see features several grid boxes wide; the red square is that window. On the 28-kilometre AI grid, the window is wider than the whole eyewall, so the peak gets averaged away. Watch it step down to 2 kilometres, the hurricane model's nest, and the eyewall appears. This storm is idealized, an illustration, not model output. The real season numbers are on the right.",
     'This is the first time scale shows up. It comes back in stop 6, where it applies to systems too.',
     "Through a 28-kilometre box, a Category 4 eyewall looks like a stiff breeze. It's the weather version of a 240p video call."),
    (None, [13], 'Steering is big enough for every grid (animated)', '', '', 'Slides',
     "Now the other half of the scale story. A hurricane doesn't steer itself; it's carried by the flow around a ridge thousands of kilometres wide. Watch the storm ride it. The purple box is the AI grid's window, about 200 km. The ridge is some fifteen windows wide, so every global model, AI or physics, sees the steering. The eyewall fits inside one window, which is why only the 2 km nest gets the strength.",
     'If every grid sees the steering, the grid cannot explain why AI won the track. The next slide tests that with the season.',
     "The hurricane is basically a cork in a river. The AI didn't need a better microscope; it needed a better map of the river."),
    (None, [14], 'Both comparisons: steering and eyewall', '', '', 'Slides',
     "Two columns, two answers. Steering: AIFS and IFS start from the same analysis; AIFS was 89 km at 72 hours and IFS 114, on a grid three times coarser. AIGFS against GFS, 121 against 143. The 2 km nest wasn't the best on track either. So the track win is what the network learned: four decades of how big patterns move. Now the eyewall column: here the grid wins. The strength bias shrinks from about minus 40 knots on the AI grids to minus 20 for physics and minus 5 at 2 km. Simon near its peak: HAFS-A said 110 knots, AIFS said 40, for an observed 130. One season, our own tracker: say that out loud.",
     'So the grid buys the eyewall and the learning buys the steering. The next slide shows what that learning cost, and when it was paid.',
     "A bigger supercomputer buys you a sharper eyewall. It does not buy you a better sense of direction. I've met people like that."),
    (None, [15], 'The cost was paid once, up front', '', '', 'Slides',
     'One line per row. Physics: knowledge built by people over decades, and you pay for it again on every run, on a supercomputer. AI: about a week of training on 64 GPUs, paid once by ECMWF, then about two and a half minutes a forecast on one GPU. Be honest on the last row: both still start from the same analysis, so the observing system matters as much as ever.',
     "Cheap forecasts change the question from 'can we afford to run it?' to 'where should it run?', which is the second half of the talk. First, the other AI.",
     "It's like a gym membership that actually works: all the pain up front, and then it's just showing up for two and a half minutes."),
    (None, [16, 17], 'Three paths, only one is a forecast', '6:15', '0:45', 'Slides',
     "Now the other AI. Ask a chat assistant 'will it rain tomorrow?' and it can answer three ways. On its own, it continues weather-shaped text. With search, it relays someone else's forecast. With a tool, the numbers come from the tool. One study replayed 117 cases built from real weather-service alerts. With no alert feed, the assistant gave false reassurance in 37.7 percent of the alert cases. Real data fixed that; a disclaimer did not.",
     'This sets up the simulation, which plays all three paths on Simon.',
     'Path one is my uncle at Thanksgiving: confident, fluent, and he has never looked at a radar.'),
    (None, [18, 19], 'Simulated: three answers on Simon', '7:00', '1:15', 'Simulated, in the slide',
     'Play scenes 6, 7 and 8, about 20 seconds each. "The assistant\'s words are scripted to show the three documented paths. In scene 8 the table is real tool output. Only path three has numbers you could act on."',
     '"So let\'s load the data and make it live."', ''),
    (None, [20, 21, 22], 'Live: Ask the season', '8:15', '2:00', 'Live, in the slide',
     '"This assistant has the season loaded. In this mode there\'s no language model at all. It picks a tool and fills a template, so it can\'t invent a number. Watch the trace on the right." Ask questions 1 to 3, then question 4, Will it rain tomorrow in Puerto Vallarta?, and let it decline. If you rehearsed a model, connect it and ask question 2 again. Finally, untick Data tools and ask once more to show path one live.',
     "The refusal is right tool, right time in miniature: the assistant knows which question isn't its job.",
     "On the refusal: \"It is the only AI I know that says 'I don't know' on the first try. I'm told that's a feature.\""),
    (None, [23], 'How the chat assistant is wired', '10:15', '0:30', 'Slides',
     'Five tools and one data file. The model picks the tool and writes the words; the tool supplies every number. Swap the season file for an account\'s cases, claims or tickets and the pattern holds.',
     'The wiring is the knowledge rung. The next slide shows the whole chain from open data to a decision.', ''),
    (None, [24], 'Open data, verified the same day, in front of a person', '', '', 'Slides',
     'Walk the five boxes left to right. Open data anyone can reach, with nothing to license. One pipeline in one container, wherever you need it. Every forecast verified against what happened, re-run daily. A chat assistant that reads only those verified numbers, with a trace. And a person at the end who makes the call. That is why it scales to any deployment and still ends in human judgement.',
     'Next question: how small can the box get?',
     "Open data is the only buffet where the food gets checked against reality every morning."),
    ('Stops 5 and 6: small boxes, big picture', [25, 26], 'What runs where, honestly', '10:45', '0:45', 'Slides',
     'Be honest about what moved. The starting state still comes from a supercomputer at ECMWF and NOAA. But a 10-day AI forecast is about 1 GB of weights and roughly two and a half minutes on one A100. Comparing a whole season fits in a laptop container. And the chat assistant you just saw can run on a small local model.',
     "That's the claim. The next slide shows it on a laptop.",
     'The laptop does not replace the supercomputer. It just removes the queue, and the queue was most of the forecast.'),
    (None, [27], 'On a laptop', '11:30', '1:00', 'Recording',
     'Let the recording play. "Three commands. Replay and score a storm in a container, no GPU. Run the same query tool the chat calls. Serve a small model locally with RamaLama, and point Ask the season at it. The recording is a mock: the commands are real and the output is shortened." If you have a terminal, run the scorecard query from tools/ask.py live. It takes about a second.',
     "From one laptop to the next slide's four tiers.",
     'This is the only hurricane model that has flown economy class.'),
    (None, [28], 'Hardware in four tiers', '12:30', '0:45', 'Slides',
     'Point at tier 3. "Two cores and two gigabytes. That\'s a forecast cache at a port, a clinic or a ship, and it keeps working when the link fails at landfall."',
     'Close the first half here. Everything so far has been about the two AIs. Now zoom out.', ''),
    (None, [29, 30], 'Zoom out (animated)', '13:15', '1:00', 'Slides',
     "Let the animation run. \"It starts on the two AIs we just saw, the forecast model and the chat assistant calling it, side by side on OpenShift AI. Pull back and that pair sits in a data centre. It's fed by open data and burst capacity in the cloud, and it pushes forecasts out to laptops, ports and ships at the edge. Underneath all of it is one platform: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible and ACM.\"",
     '"That was the first half. Now the systems."',
     "Every good architecture slide eventually zooms out until it's a logo. I promise to stop before that."),
    (None, [31], 'In the atmosphere, scale picks the tool', '14:15', '0:30', 'Slides',
     'Three scales. The steering flow is thousands of kilometres, and any global grid sees it, so AI wins. The inner core is tens of kilometres and needs a 2 km nest, so physics wins. A tornado is hundreds of metres, so you need radar and a forecaster.',
     'This recalls the grid window from stop 2, ready for the turn on the next slide.', ''),
    (None, [32], 'Scale picks the tool, in the sky and in the data centre', '14:45', '1:00', 'Slides',
     "The same rule holds for systems. One storm and one analyst need a laptop. Their storm and their sites need a desk-side node. Every cycle for many users needs a cluster with OpenShift AI, with the forecast model on KServe and the language model behind Models-as-a-Service with quotas. A site where the link fails needs MicroShift. That's right tool, right time, right size.",
     'This is the thesis of the talk. The four rungs on the next slide say who owns what.',
     'Nobody buys a cluster to answer one question about one storm. Well, nobody who has seen the invoice.'),
    (None, [33], 'Four rungs, one platform', '15:45', '0:30', 'Slides',
     "Data, information, knowledge, judgement. The chat assistant is a great knowledge rung and a terrible information rung. The forecaster still decides; asked whether AI replaces them, NHC's answer was 'a resounding no.'",
     "If you're behind, this is the slide to cut. Next: beyond NOAA.", ''),
    ('Stops 7 and 8: other territories and takeaways', [34, 35], 'One forecast service, every account', '16:15', '1:00', 'Slides',
     'Beyond NOAA, these are discovery ideas, not claims about what agencies do today. Fed Civ: FEMA staging. For Trudy at 96 hours the AI was 20 km off and physics about 460, and that decides which state gets the trucks. LEJ: Bureau of Prisons evacuations and Coast Guard port conditions. Financials: IRS relief and the contact-centre surge after a declaration.',
     "That's weather. The next slide makes it about any mission.",
     'Four hundred and sixty kilometres is the difference between staging supplies in the right state and giving them a very scenic road trip.'),
    (None, [36], 'Every mission has a steering current and a tornado', '17:15', '1:00', 'Slides',
     "Every account has a steering current, the slow signal a model can forecast, and a tornado, the fast, rare event that needs a detector and a person on duty. Ask two questions: what's your steering current, and what's your tornado?",
     'Those two questions lead into the takeaways.',
     'If your customer says they have no tornadoes, ask about the last change freeze.'),
    (None, [37], 'Takeaways', '18:15', '1:30', 'Slides',
     'Read only the five bold phrases: there are two kinds of AI; AI won where, physics won how strong; a chat assistant is only as good as the tool it calls; it fits on a laptop; scale picks the tool and the platform. Then: "Tomorrow, open Ask the season with a customer and ask it three questions. That\'s the whole demo."',
     'Callback to the opening question: "So, will it rain tomorrow? Ask the forecast. Then ask the assistant to explain it."',
     "And if anyone asks the chatbot about tomorrow, it will tell them it doesn't know. Which makes it the most honest forecaster in the building."),
    (None, [38], 'Leave-behind and Questions', '19:45', '0:15 spare', 'Slides',
     '"Every demo is linked here, and the deck is on Pages as slides and as PowerPoint." Take one question.', '', ''),
]
QA = [  # (slides, question, say, light) - the untimed Q&A backup after the appendix lead
    ([41], 'Could an AI forecast model just use a finer grid?',
     "Yes in principle; the graph mesh can be refined. What holds it at about a quarter degree is what it learns from. ERA5 is a 31 km record, and hurricanes in it are too weak, so the network never sees a sharp eyewall. Training scores a global average error, so a 30 km ring barely registers. And halving the spacing means four times the points. People are pushing finer: Aurora at 0.1 degree, CorrDiff down to 2 km over Taiwan. But notice where the fine data comes from: physics models. Hybrid again.",
     "You can't learn to draw eyelashes from a passport photo."),
    ([42], 'What is ERA5?',
     "ECMWF's reanalysis. Take one frozen version of the forecast model, replay every observation since 1940 through data assimilation, and you get a consistent hourly picture of the whole atmosphere on a quarter-degree grid. It's free and it's what every AI weather model trained on. It isn't ground truth: it's the best model-plus-observation estimate, and it's soft on hurricanes.",
     "ERA5 is the textbook every AI weather model studied. Great textbook. Blurry photos of hurricanes."),
    ([43], 'How is an AI forecast model trained?',
     "Cut decades of ERA5 into 6-hour pairs. The network learns to turn one state into the next, and the error against ERA5 is what training reduces. Then it practises on its own predictions for several steps so it doesn't drift, and it's fine-tuned on today's operational analyses. GraphCast took about three weeks on 32 TPUs, AIFS about a week on 64 GPUs. After that, a 10-day forecast is a minute or two.",
     "Three weeks of training, then it works for minutes a day. Honestly, I'd like that contract."),
    ([44], 'What does "the 6-hour step" mean?',
     "The model learned one move: now to 6 hours from now. To reach day 10, it feeds its own answer back in, 40 times. Six hours matches the 00, 06, 12 and 18 UTC analyses it learned from. The catch is that small errors compound step to step, which is why training practises several steps in a row and why far-out AI forecasts look smoother.",
     "A forecaster who can only see 6 hours ahead, but is allowed to ask themselves 40 times in a row."),
    ([45], 'How were the demos made?',
     "One pipeline, one file, three demos. A Python pipeline in one container pulls the open forecasts from NOAA on AWS and ECMWF on Google Cloud, finds the storms, and scores every forecast against where the storm really went. That makes one file, season.js. The replay draws it, the simulation quotes it, and Ask the season answers from it, offline by default or with a real model through Ollama, RamaLama or OpenShift AI. Even the slides are Markdown, built with Marp.",
     "The most expensive piece of infrastructure in this talk is the coffee."),
    ([46], 'Where does it run, and where are the docs?',
     "Everything you saw today is static files on GitHub Pages, from a public repository. The same container image runs on OpenShift, where a CronJob refreshes the data every morning, and on a laptop with Podman, no network needed. The README on GitHub has every build step, and the links are on this slide.",
     "Same image on the laptop, the cluster and the edge. If that sounds familiar, you've been listening."),
]
BREAKS = [
    ("Season replay won't load", 'Open the backup slide with the two-minute recorded walkthrough. "Here\'s one I made earlier."'),
    ("The live model won't answer", 'Switch Ask the season to Built-in (offline). "The model is thinking. The tools never needed it."'),
    ('No network at all', 'The PowerPoint has the walkthrough and laptop videos embedded, and the built-in chat runs from a downloaded copy of the repository.'),
    ('Running long', 'Cut the four-rungs slide (0:30) or the up-front cost slide (0:30), and shorten stop 7 to the accounts graphic.'),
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


def page():
    css = """:root{--ink:#151515;--muted:#4d4d4d;--soft:#f2f2f2;--line:#d2d2d2;--red:#ee0000;--blue:#0066cc}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 "Red Hat Text",Helvetica,Arial,sans-serif;color:var(--ink);background:#fff}
h1,h2,h3{font-family:"Red Hat Display",Helvetica,Arial,sans-serif;margin:0 0 .4em;letter-spacing:-.01em}
a{color:var(--blue)}.mast{background:#151515;color:#fff;border-bottom:4px solid var(--red);padding:20px 5vw}
.mast h1{font-size:clamp(26px,3.4vw,40px)}.mast p{color:#c7c7c7;margin:.2em 0 0}.mast a{color:#92c5f9}
main{max-width:1240px;margin:0 auto;padding:24px 5vw 60px}h2.stop{margin:40px 0 12px;padding-bottom:6px;border-bottom:4px solid var(--red);font-size:28px}
.entry{display:grid;grid-template-columns:minmax(0,420px) minmax(0,1fr);gap:24px;padding:18px 0;border-bottom:1px solid var(--line)}
@media(max-width:820px){.entry{grid-template-columns:1fr}}
.thumbs{display:grid;gap:8px}.thumbs img{width:100%;border:1px solid var(--line);border-radius:3px;display:block}
.meta{font:700 13px "Red Hat Mono",monospace;color:var(--muted);margin-bottom:4px}.kind{display:inline-block;font:700 12px "Red Hat Text",sans-serif;border:1px solid var(--line);border-radius:999px;padding:1px 8px;margin-left:8px;color:var(--muted)}
.kind.live{border-color:#3d7317;color:#3d7317}.kind.sim{border-color:#c46100;color:#c46100}
h3{font-size:21px}.lab{font:700 12px "Red Hat Text",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--red);margin-top:10px}
.say{font-size:17px}.bridge{color:var(--muted)}.light{background:var(--soft);border-left:4px solid var(--red);padding:8px 12px;margin-top:6px}
table{border-collapse:collapse;width:100%;margin-top:10px}th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{background:#151515;color:#fff}
@media print{.mast{background:#fff;color:#151515}.entry{break-inside:avoid}}"""
    h = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         '<title>Right tool, right time: talk track</title><link rel="stylesheet" href="../../demo/fonts/fonts.css">', f'<style>{css}</style></head><body>',
         '<header class="mast"><h1>Right tool, right time: talk track</h1>',
         '<p>The 20-minute talk, slide by slide: what to say, how each slide connects to the next, and an optional light touch. 19:45 with 15 seconds spare. '
         '<a href="slides.html">Slides</a> · <a href="right-tool-20.pptx">PowerPoint</a> · <a href="chat.html">Ask the season</a> · <a href="../../script.html">Script and page index</a></p></header><main>',
         '<p><b>Say</b> is written to be spoken. <b>Bridge</b> ties the slide to the ones around it. <b>Light touch</b> is one optional joke: use it if the room is warm, skip it if you are behind. Click a slide picture to open that slide.</p>']
    for stop, slides, title, start, length, kind, say, bridge, light in S:
        if stop:
            h.append(f'<h2 class="stop">{escape(stop)}</h2>')
        k = 'live' if kind.startswith('Live') else 'sim' if kind.startswith('Sim') else ''
        th = ''.join(f'<a href="slides.html#{n}"><img src="img/slides/s{n:02d}.jpg" alt="Slide {n}" loading="lazy"></a>' for n in slides)
        h.append(f'<section class="entry"><div class="thumbs">{th}</div><div><div class="meta">{start} · {escape(length)}<span class="kind {k}">{escape(kind)}</span></div><h3>{escape(title)}</h3>'
                 f'<div class="lab">Say</div><div class="say">{escape(say)}</div>'
                 + (f'<div class="lab">Bridge</div><div class="bridge">{escape(bridge)}</div>' if bridge else '')
                 + (f'<div class="lab">Light touch</div><div class="light">{escape(light)}</div>' if light else '') + '</div></section>')
    h.append('<h2 class="stop">Q&amp;A backup (after the appendix lead, not timed)</h2>')
    for slides, q, say, light in QA:
        th = ''.join(f'<a href="slides.html#{n}"><img src="img/slides/s{n:02d}.jpg" alt="Slide {n}" loading="lazy"></a>' for n in slides)
        h.append(f'<section class="entry"><div class="thumbs">{th}</div><div><div class="meta">Slide {slides[0]} · if asked</div><h3>{escape(q)}</h3>'
                 f'<div class="lab">Say</div><div class="say">{escape(say)}</div><div class="lab">Light touch</div><div class="light">{escape(light)}</div></div></section>')
    h.append('<h2 class="stop">If something breaks</h2><table><tr><th>What happened</th><th>What to do and say</th></tr>'
             + ''.join(f'<tr><td>{escape(a)}</td><td>{escape(b)}</td></tr>' for a, b in BREAKS) + '</table>')
    h.append('<p style="color:#6a6e73;font-size:13px;margin-top:30px">Numbers: weather-ai demo/data/season.js (2026 eastern Pacific, verified against NHC/JTWC fixes, preliminary) and the sources on each slide. The grid-window storm is idealized. Agency use cases are discovery ideas.</p></main></body></html>')
    return '\n'.join(h)


def md():
    out = ['# Right tool, right time: talk track', '', 'The 20-minute talk, slide by slide. 19:45 with 15 seconds spare. [Slides](slides.html) · [PowerPoint](right-tool-20.pptx) · [Ask the season](chat.html)', '']
    for stop, slides, title, start, length, kind, say, bridge, light in S:
        if stop:
            out += [f'## {stop}', '']
        out += [f'### {title} ({start}, {length}) · {kind}', '', ' '.join(f'![Slide {n}](img/slides/s{n:02d}.jpg)' for n in slides), '', f'**Say:** {say}', '']
        if bridge:
            out += [f'**Bridge:** {bridge}', '']
        if light:
            out += [f'**Light touch:** {light}', '']
    out += ['## Q&A backup (after the appendix lead, not timed)', '']
    for slides, q, say, light in QA:
        out += [f'### {q} (slide {slides[0]})', '', ' '.join(f'![Slide {n}](img/slides/s{n:02d}.jpg)' for n in slides), '', f'**Say:** {say}', '', f'**Light touch:** {light}', '']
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
                txt = f'Say: {e[6]}' + (f'\n\nBridge: {e[7]}' if e[7] else '') + (f'\n\nLight touch: {e[8]}' if e[8] else '')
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
