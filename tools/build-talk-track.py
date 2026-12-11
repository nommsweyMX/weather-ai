#!/usr/bin/env python3
"""Write the presenter talk track for the 20-minute talk, as a web page and as Markdown.

    python3 tools/build-talk-track.py

  presentation/right-tool-20/talk-track.html   slide pictures + Say / Bridge / Light touch, linked to the slides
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
    7: 'The line people quote back: measurably wrong vs fluently wrong.',
    8: 'The proof. Real forecasts, scored against reality, AI beating physics on track.',
    14: 'The "it\'s not just the grid" argument. Steering and eyewall, both columns.',
    20: 'The money shot: the chat assistant with data, and the refusal.',
    32: 'The thesis, out loud: scale picks the tool, in the sky and in the data centre.',
    37: 'The takeaways. Slow down here; this is what they repeat to customers.',
}
# first slide of an entry -> (call, why). OPEN = click into it live; PLAY = it runs inside the slide; POINT = point and move on
DEMO = {
    4: ('POINT', 'The launch buttons are for later. Opening a tab now costs 20 seconds and the room\'s attention.'),
    8: ('OPEN', 'Use the copy embedded in slide 10. It is static files on Pages, so the risk is low, and it is the proof everything else leans on. If it will not load, jump to the backup recording.'),
    12: ('PLAY', 'Animated graphic, not a demo. Let it loop once while you talk; do not wait for it.'),
    13: ('PLAY', 'Animated graphic. One loop is enough.'),
    18: ('PLAY', 'Scripted simulation in slide 19. Play scene 6 to 8 (about 20 seconds each). Behind schedule? Skip to scene 8 and point at the real tool table.'),
    20: ('OPEN', 'Use the copy in slide 22, built-in (offline) mode. No network or model needed, and it is the moment the talk turns on. Only connect a real model if you rehearsed it on this exact Wi-Fi.'),
    27: ('PLAY', 'Recording, not live typing. A live terminal at minute 14 is how talks run long. Only run the scorecard query live if you are ahead.'),
    29: ('PLAY', 'Animated zoom-out. Talk over it; it is the bridge to the second half.'),
    38: ('POINT', 'Point at the links and say "it\'s all on Pages". Opening one now eats your 15 seconds of spare.'),
}
S = [  # (stop heading or None, slides, title, start, length, kind, say, bridge, light)
    ('Open and stop 1: two kinds of AI', [1], 'Title', '0:00', '0:15', 'Slides',
     "Hi everyone, I'm Benedittu, and today is about two very different things we both call AI, shown working, on one real hurricane season. And yes, read the stamp: certified not made by AI. AI helped with the graphics, thanks Robert. The rest of the bad decisions are all mine.",
     'The promise: two AIs, real demos, a job for SAs. First, the house rules.',
     "Twenty minutes, two kinds of AI and zero org charts. I checked twice."),
    (None, [2], 'Social contract', '', '', 'Slides',
     "Five house rules. One: say I. What you built, what your customer said. Two: stop yelling 'it's AI' at anything good, and stop calling using AI cheating. Yes, AI experts, I'm looking at you. Three: no classholes. Four: if you want to play 'isn't SSH a protocol', we'll take it outside. Five: be a conversation, not an audience seeker; a collaborator, not an attention hog; a supporter, not a contrarian. If your first line is 'this won't work for my customer', make it 'what would it take for my customer?'",
     'Rules set. Here is everything we will see, on one page.',
     "Break a rule and you're buying the coffee. I've already budgeted for three of mine."),
    (None, [3], 'How it all connects', '', '', 'Slides',
     "Here's the whole talk on one page. Top: one use case, the 2026 eastern Pacific hurricane season and Hurricane Simon off Puerto Vallarta. Under it: one scored data file, 222 forecasts from five models, checked against where the storms actually went. Every pink box is a demo, and every demo reads that same file: the season replay, the chatbot examples, Ask the season, and the laptop. The grey band is the same platform from edge to data centre to cloud. Thesis: two kinds of AI, right tool, right time, right size, and a human makes the call.",
     'Same stops, now with a clock on them.',
     "If you only photograph one slide today, make it this one. Phones up, I'll wait two seconds."),
    (None, [4], 'The route', '0:15', '0:15', 'Slides',
     "Eight stops, four demos. One question carries all of it: will it rain tomorrow? Which AI answers it, with which data, on which box, for which decision? Hold on to that question.",
     'It comes back in stop 4, when the chat assistant politely refuses to answer it.', ''),
    (None, [5, 6], 'Two ways to forecast', '0:30', '1:00', 'Slides',
     "Quick show of hands: who has used a chatbot this week? Keep it up if you've used an AI weather model. Right, that gap is the talk. Physics models solve the equations, hours on a supercomputer. AI forecast models, GraphCast, AIFS, AIGFS, learned the six-hour jump from 40-plus years of past weather and do it in minutes on one GPU. Same observations in. And along the bottom: a graph neural network is not a chatbot.",
     'That is the forecasting AI. Next, side by side with the chat kind.',
     "Training took a week on 64 GPUs; running it takes minutes on one. The only thing in IT that gets faster after the project ends."),
    (None, [7], 'Forecast model vs chat assistant', '1:30', '1:30', 'Slides',
     'Read three rows only: predicts, scored, fails by. "The forecast model gets a report card every single day against what actually happened. The chat assistant gets no report card. When the forecast is wrong, you can measure it. When the chat assistant is wrong, it sounds fantastic. Predictive gives you a number. Generative gives you language."',
     '"Let me show you each one working." Go to the season replay.',
     "One is measurably wrong. The other is fluently wrong. I've managed both kinds of engineer."),
    ('Stops 2 to 4: the demos', [8, 9, 10], 'Live: replay Hurricane Simon', '3:00', '2:00', 'Live, in the slide',
     'All twelve hurricanes of the 2026 eastern Pacific. Five models forecast each one, and every forecast is scored against where the storm really went. This is Simon, forecast made 9 October. The white line is reality. At 72 hours: AIFS 34 kilometres off. The European physics model 119. GFS 206. Now click Peak wind. Simon hit 134 knots; AIFS said 27. Right place, wrong strength. Hold that thought.',
     'First AI, running. Next: why it nails where and misses strength.',
     '34 kilometres after three days. My GPS has done worse in a parking garage.'),
    (None, [11], 'What the forecast AI showed', '5:00', '0:30', 'Slides',
     "Whole season, same story. Track: AI wins; AIFS 89 kilometres at 72 hours against 114 for the physics model it was built beside. Strength: AI loses, 30 to 41 knots too weak at 48 hours. So it's hybrid, not replacement. Anyone who tells you AI replaced the forecaster this year didn't look at the intensity column.",
     'Now the why, in three slides: the eyewall, the steering, both side by side.', ''),
    (None, [12], 'The grid window (animated)', '5:30', '0:45', 'Slides',
     "Why it misses strength. A model only sees features several grid boxes wide; the red square is that window. On the 28-kilometre AI grid, the window is wider than the whole eyewall, so the peak gets averaged away. Watch it step down to 2 kilometres, the hurricane model's nest, and the eyewall appears. Idealized storm, an illustration, not model output; the real numbers are on the right.",
     'Scale shows up here for the first time. It comes back in stop 6 for systems.',
     "Through a 28-kilometre box, a Category 4 eyewall looks like a stiff breeze. It's the weather version of a 240p video call."),
    (None, [13], 'Steering is big enough for every grid (animated)', '', '', 'Slides',
     "Now why it nails the track. A hurricane doesn't steer itself; it's carried by a ridge thousands of kilometres wide. The purple box is the AI grid's window, about 200 kilometres. The ridge is some fifteen windows wide. Every global model, AI or physics, can see the river. Only the 2 kilometre nest can see the eyewall.",
     'If every grid sees the steering, the grid cannot explain why AI won. Next slide tests that.',
     "The hurricane is a cork in a river. The AI didn't need a better microscope; it needed a better map of the river."),
    (None, [14], 'Both comparisons: steering and eyewall', '', '', 'Slides',
     "Two columns, two answers. Steering: AIFS and IFS start from the same analysis. AIFS 89 kilometres, IFS 114, on a grid three times coarser. AIGFS against GFS, 121 against 143. The 2 kilometre nest wasn't best on track either. So the track win is learning: four decades of how big patterns move. Eyewall: here the grid wins. Strength bias about minus 40 knots on AI grids, minus 20 for physics, minus 5 at 2 kilometres. Simon near peak: HAFS-A 110 knots, AIFS 40, observed 130. One season, our own tracker, say that out loud.",
     'The grid buys the eyewall; the learning buys the steering. Next: what that learning cost.',
     "A bigger supercomputer buys you a sharper eyewall. It doesn't buy you a better sense of direction. I've met people like that."),
    (None, [15], 'The cost was paid once, up front', '', '', 'Slides',
     'Physics: knowledge built by people over decades, and you pay again on every run, on a supercomputer. AI: about a week on 64 GPUs, paid once by ECMWF, then about two and a half minutes a forecast on one GPU. And the honest row: both still start from the same analysis, so the observing system matters as much as ever.',
     "Cheap forecasts turn 'can we afford to run it?' into 'where should it run?'. That's the second half. First, the other AI.",
     "It's a gym membership that actually works: all the pain up front, then you just show up for two and a half minutes."),
    (None, [16, 17], 'Three paths, only one is a forecast', '6:15', '0:45', 'Slides',
     "The other AI. Ask a chat assistant 'will it rain tomorrow?' and it has three ways to answer. Alone, it writes weather-shaped text. With search, it relays someone else's forecast. With a tool, the numbers come from the tool. One study replayed 117 cases built from real weather alerts: with no alert feed, the assistant gave false reassurance in 37.7 percent of the alert cases. Real data fixed it. A disclaimer did not.",
     'Next: all three paths, played on Simon.',
     'Path one is my uncle at Thanksgiving: confident, fluent, and has never once looked at a radar.'),
    (None, [18, 19], 'Simulated: three answers on Simon', '7:00', '1:15', 'Simulated, in the slide',
     'Play scenes 6, 7 and 8. "The words are scripted to show the three documented paths. In scene 8 the table is real tool output. Only path three gives you numbers you could send a truck on."',
     '"So let\'s load the data for real."', 'If someone asks "is this scripted?": "Yes, and it says so on the screen. Unlike most demos."'),
    (None, [20, 21, 22], 'Live: Ask the season', '8:15', '2:00', 'Live, in the slide',
     '"This assistant has the whole season loaded, and in this mode there is no language model at all. It picks a tool and fills a template, so it cannot invent a number. Watch the trace on the right." Ask questions 1 to 3. Then, slowly, question 4: will it rain tomorrow in Puerto Vallarta? Let it decline. Pause. If you rehearsed a model, connect it and ask question 2 again. Last, untick Data tools and ask once more: that is path one, live.',
     "That refusal is right tool, right time in miniature: the assistant knows which question isn't its job.",
     "\"The only AI I know that says 'I don't know' on the first try. I'm told it's a feature. My manager calls it a growth area.\""),
    (None, [23], 'How the chat assistant is wired', '10:15', '0:30', 'Slides',
     "Five tools, one data file. The model picks the tool and writes the words; the tool supplies every number. Now swap the season file for your customer's cases, claims or tickets. Same pattern. That's the bit to steal.",
     'Next: the whole chain from open data to a person deciding.', ''),
    (None, [24], 'Open data, verified the same day, in front of a person', '', '', 'Slides',
     'Left to right. Open data anyone can reach, nothing to license. One pipeline in one container, wherever you need it. Every forecast verified against what happened, re-run daily. A chat assistant that only reads those verified numbers, with a trace. And a person at the end who makes the call. That is why it scales to any deployment and still ends in human judgement.',
     'Next question: how small can the box get?',
     'Open data: the only buffet where the food gets checked against reality every morning.'),
    ('Stops 5 and 6: small boxes, big picture', [25, 26], 'What runs where, honestly', '10:45', '0:45', 'Slides',
     "Honest version. The starting state still comes from a supercomputer at ECMWF and NOAA. But a 10-day AI forecast is about 1 GB of weights and roughly two and a half minutes on one A100. A whole season's comparison fits in a laptop container. And the chat assistant runs on a small local model.",
     "That's the claim. Next, the laptop proves it.",
     'The laptop does not replace the supercomputer. It removes the queue, and the queue was most of the forecast.'),
    (None, [27], 'On a laptop', '11:30', '1:00', 'Recording',
     'Let it play. "Three commands. Replay and score a storm in a container, no GPU. Run the same query tool the chat calls. Serve a small model locally with RamaLama and point Ask the season at it. The commands are real; the output is shortened."',
     "From one laptop to four tiers of hardware.",
     'The only hurricane model that has ever flown economy class.'),
    (None, [28], 'Hardware in four tiers', '12:30', '0:45', 'Slides',
     'Point at tier 3 only. "Two cores and two gigabytes. That is a forecast cache at a port, a clinic or on a ship, and it keeps working when the link dies at landfall, which is exactly when links die."',
     'First half done: that was the two AIs. Now zoom out to systems.', ''),
    (None, [29, 30], 'Zoom out (animated)', '13:15', '1:00', 'Slides',
     "Let it run. \"Start on the two AIs we just saw, side by side on OpenShift AI. Pull back: they sit in a data centre, fed by open data and burst capacity in the cloud, pushing forecasts to laptops, ports and ships at the edge. Underneath it all, one platform: RHEL, OpenShift, OpenShift AI, MicroShift, Ansible and ACM.\"",
     '"That was the atmosphere. Now the same rule for systems."',
     "Every architecture slide eventually zooms out until it's a logo. I promise to stop just before that."),
    (None, [31], 'In the atmosphere, scale picks the tool', '14:15', '0:30', 'Slides',
     'Three scales. Steering flow, thousands of kilometres: any global grid sees it, AI wins. Inner core, tens of kilometres: needs a 2 km nest, physics wins. Tornado, hundreds of metres: radar and a forecaster on duty.',
     'Same rule, next slide, for data centres.', ''),
    (None, [32], 'Scale picks the tool, in the sky and in the data centre', '14:45', '1:00', 'Slides',
     "Here's the thesis, out loud. One storm, one analyst: a laptop. Their storm, their sites: a desk-side node. Every cycle, many users: a cluster with OpenShift AI, the forecast model on KServe, the language model behind Models-as-a-Service with quotas. A site where the link fails: MicroShift. Right tool, right time, right size. Same images all the way down.",
     'Next: who owns which rung.',
     'Nobody buys a cluster to answer one question about one storm. Well, nobody who has seen the invoice.'),
    (None, [33], 'Four rungs, one platform', '15:45', '0:30', 'Slides',
     "Data, information, knowledge, judgement. The chat assistant is a great knowledge rung and a terrible information rung. And the forecaster still decides: asked whether AI replaces them, NHC said 'a resounding no.'",
     "Behind schedule? Cut this one. Next: beyond NOAA.", ''),
    ('Stops 7 and 8: other territories and takeaways', [34, 35], 'One forecast service, every account', '16:15', '1:00', 'Slides',
     'Beyond NOAA, and these are discovery ideas, not claims about what agencies do today. Fed Civ: FEMA staging. For Trudy at 96 hours the AI was 20 kilometres off and physics about 460, and that decides which state gets the trucks. LEJ: Bureau of Prisons evacuations, Coast Guard port conditions. Financials: IRS relief and the contact-centre surge after a declaration. Whose account is on this slide? Good, come find me after.',
     "That's weather. Next, any mission.",
     'Four hundred and sixty kilometres is the difference between staging supplies in the right state and sending them on a very scenic road trip.'),
    (None, [36], 'Every mission has a steering current and a tornado', '17:15', '1:00', 'Slides',
     "Every account has a steering current, the slow signal a model can forecast, and a tornado, the fast, rare event that needs a detector and a person on duty. Two discovery questions for your next meeting: what's your steering current, and what's your tornado?",
     'Those two questions lead straight into the takeaways.',
     'If your customer says they have no tornadoes, ask about the last change freeze.'),
    (None, [37], 'Takeaways', '18:15', '1:30', 'Slides',
     'Slow down. Read only the five bold phrases. One: there are two kinds of AI. Two: AI won where, physics won how strong. Three: a chat assistant is only as good as the tool it calls. Four: it fits on a laptop. Five: scale picks the tool and the platform. Then: "Tomorrow, open Ask the season with a customer and ask it three questions. That is the whole demo."',
     'Close the loop: "So, will it rain tomorrow? Ask the forecast. Then ask the assistant to explain it."',
     "And if anyone asks the chatbot about tomorrow, it'll say it doesn't know. Which makes it the most honest forecaster in the building."),
    (None, [38], 'Leave-behind and Questions', '19:45', '0:15 spare', 'Slides',
     '"Every demo is linked here; the deck is on Pages as slides and PowerPoint. Thank you." Take one question.', '',
     "If there's an awkward silence: \"No questions means it was either perfect or very confusing. I'll take either.\""),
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
.thesis{background:#151515;color:#fff;border-left:6px solid var(--red);padding:16px 20px;font-size:20px;margin:8px 0 18px}.thesis b{color:#ff8a8a}
.star{display:inline-block;background:var(--red);color:#fff;font:700 12px "Red Hat Text",sans-serif;border-radius:999px;padding:1px 9px;margin-left:8px}
.hl{background:#fff4f4;border:1px solid #f9a8a8;border-radius:4px;padding:8px 12px;margin-top:8px}
.demo{border:2px solid var(--ink);border-radius:4px;padding:8px 12px;margin-top:8px}.demo b.c{font:700 13px "Red Hat Mono",monospace;padding:1px 8px;border-radius:3px;color:#fff;background:#3d7317;margin-right:6px}.demo b.c.POINT{background:#6a6e73}.demo b.c.PLAY{background:#c46100}
ol.tk li{margin:4px 0}
table{border-collapse:collapse;width:100%;margin-top:10px}th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{background:#151515;color:#fff}
@media print{.mast{background:#fff;color:#151515}.entry{break-inside:avoid}}"""
    h = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         '<title>Will it rain tomorrow? Forecasting the Storm: talk track</title><link rel="stylesheet" href="../../demo/fonts/fonts.css">', f'<style>{css}</style></head><body>',
         '<header class="mast"><h1>Will it rain tomorrow? Forecasting the Storm: talk track</h1>',
         '<p>The 20-minute talk, slide by slide: the thesis, the highlights to lean on, whether to open each demo or just point at it, what to say, and one optional joke per slide. 19:45 with 15 seconds spare. '
         '<a href="slides.html">Slides</a> · <a href="right-tool-20.pptx">PowerPoint</a> · <a href="chat.html">Ask the season</a> · <a href="../../script.html">Script and page index</a></p></header><main>',
         f'<div class="thesis"><b>Thesis.</b> {escape(THESIS)}</div>',
         '<h2>The five takeaways</h2><ol class="tk">' + ''.join(f'<li><b>{escape(a)}</b> {escape(b)}</li>' for a, b in TAKEAWAYS) + '</ol>',
         '<h2>Highlights: lean on these slides</h2><table><tr><th>Slide</th><th>Why</th></tr>' + ''.join(f'<tr><td><a href="slides.html#{n}">{n}</a></td><td>{escape(w)}</td></tr>' for n, w in sorted(HIGHLIGHT.items())) + '</table>',
         '<h2>Demos: open it, let it play, or just point</h2><p><b>OPEN</b> = click into it live. <b>PLAY</b> = it runs inside the slide while you talk. <b>POINT</b> = point at it and move on.</p><table><tr><th>Slide</th><th>Call</th><th>Why</th></tr>' + ''.join(f'<tr><td><a href="slides.html#{n}">{n}</a></td><td><b>{c}</b></td><td>{escape(w)}</td></tr>' for n, (c, w) in sorted(DEMO.items())) + '</table>',
         '<h2>Slide by slide</h2><p><b>Say</b> is written to be spoken. <b>Bridge</b> ties the slide to the ones around it. <b>Light touch</b> is one optional joke: use it if the room is warm, skip it if you are behind. Click a slide picture to open that slide.</p>']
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
    out = ['# Will it rain tomorrow? Forecasting the Storm: talk track', '', 'The 20-minute talk, slide by slide. 19:45 with 15 seconds spare. [Slides](slides.html) · [PowerPoint](right-tool-20.pptx) · [Ask the season](chat.html)', '',
           f'> **Thesis.** {THESIS}', '', '## The five takeaways', ''] + [f'{i}. **{a}** {b}' for i, (a, b) in enumerate(TAKEAWAYS, 1)] + ['',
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
