#!/usr/bin/env python3
"""Build the hurricane-season screen simulation.

From demo/data/season.js and tools/ask.py this writes:

  demo/season-demo.json                      the scenes, every line with its truth label
  labs/season/run.sh                         the same scenes as a kit-style lab (simulate or live)
  presentation/two-kinds-of-ai/demo.html     the self-playing player (terminal, chat, cluster, desk)

Truth labels, shown on every pane:
  real            the output of the named command, captured while this script ran
  derived         numbers computed from season.js by this script, in sentences a person wrote
  representative  what the pipeline or an OpenShift cluster prints, shortened and anonymised
  scripted        the chat assistant's words and the search result, written by a person

No language model was called to make any of it. Re-run this script after the pipeline rewrites
season.js; `--check` re-captures every 'real' line and fails if the committed scenes differ.
"""
from __future__ import annotations

import argparse
import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLACE = ('Puerto Vallarta', 20.65, -105.23)
STORM, INIT = '20E', '2026-10-09T00:00Z'
GOOGLE_FONTS = ('https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@400;500;700;900'
                '&family=Red+Hat+Text:wght@400;500;700&family=Red+Hat+Mono:wght@400;500&display=swap')


def _load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ask = _load('ask', 'tools/ask.py')
try:
    RUNG_COLOUR = _load('build_brief', 'tools/build-brief.py').RUNG_COLOUR
except Exception:
    RUNG_COLOUR = {'data': '#286C88', 'information': '#1E7A55', 'knowledge': '#96620A', 'judgement': '#CC0000'}


def capture(fn, *a, **kw) -> str:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn(*a, **kw)
    return buf.getvalue().rstrip('\n')


def lines(text: str, classify=None) -> list:
    out = []
    for ln in text.split('\n'):
        out.append([classify(ln) if classify else '', ln])
    return out


def cls_table(ln: str) -> str:
    s = ln.strip()
    if s.startswith(('model ', 'id ', 'lead ', 'source', 'peak observed', 'models:')) or ' source: ' in s:
        return 'dim'
    if s.startswith(('model guidance', 'observed', 'mean track', 'peak-wind', '12 hurricanes', '2026 eastern')):
        return 'warn' if s.startswith('model guidance') else 'key'
    if s.startswith('AIFS') or s.startswith('AIGFS'):
        return 'ok'
    return ''


# --------------------------------------------------------------------------- scenes

def build_scenes(d: dict, lab_header_lines: list | None) -> dict:
    cmd_season = 'python3 tools/ask.py --season'
    cmd_72 = (f"python3 tools/ask.py --storm {STORM} --init {INIT} --lead 72 "
              f"--place '{PLACE[0]}' --lat {PLACE[1]} --lon {PLACE[2]}")
    cmd_48 = cmd_72.replace('--lead 72', '--lead 48')
    cmd_score = 'python3 tools/ask.py --scorecard'
    cmd_json = f"python3 tools/ask.py --storm {STORM} --init {INIT} --lead 72 --place '{PLACE[0]}' --lat {PLACE[1]} --lon {PLACE[2]} --json"

    out_season = capture(ask.season, d)
    r72 = ask.forecast_table(d, STORM, INIT, 72, PLACE)
    r48 = ask.forecast_table(d, STORM, INIT, 48, PLACE)
    out_72 = capture(ask.print_forecast, r72)
    out_48 = capture(ask.print_forecast, r48)
    out_score = capture(ask.scorecard, d)
    storm = next(s for s in d['storms'] if s['id'] == STORM)
    cycles = sorted(storm['runs'])
    by72 = {m['model']: m for m in r72['models']}
    by48 = {m['model']: m for m in r48['models']}
    ob72, ob48 = r72['observed'], r48['observed']
    hom = d['stats']['homogeneous']
    n72 = hom['AIFS']['72']['n']

    tool_result = capture_cmd(cmd_json)  # the exact stdout of the named command, as the lab prints it
    missing72 = [m for m in d['models'] if m not in by72]
    extent = {m: max(p[0] for p in storm['runs'][INIT][m]) for m in missing72 if m in storm['runs'][INIT]}
    missing_text = ' '.join(f"{m} ran only to {h} hours in this cycle, so the 72 h table leaves it out." for m, h in extent.items())

    def km(m, key='km_to_place'):
        return by72[m][key]

    def nearest_first(rows):
        return ', '.join(f"{r['model']} {r['km_to_place']} km" for r in rows)

    scenes = []

    scenes.append({
        'id': 'archive', 'rung': 'data', 'kind': 'terminal',
        'title': 'Open the archive',
        'narration': (f"Everything in this demo comes from one file, demo/data/season.js, written by pipeline/build_season.py "
                      f"from the open model output and the NHC and JTWC TCVitals fixes. {len(d['storms'])} hurricanes, "
                      f"{sum(len(s['runs']) for s in d['storms'])} storm-cases. The query tool prints what is in it; it forecasts nothing."),
        'map': {'show': ['coast', 'obs', 'place'], 'lead': None},
        'steps': [{'kind': 'cmd', 'truth': 'real', 'cmd': cmd_season, 'out': lines(out_season, cls_table),
                   'note': 'The data rung: observations and the models’ own output files, scored after the fact.'}],
    })

    run_lines = [['dim', f"{len(cycles)} forecast cycles, {len(cycles)} storm-cases"]]
    for i, c in enumerate(cycles, 1):
        run_lines.append(['', f"[{i}/{len(cycles)}] {c[:10]} {c[11:13]}Z {STORM}"])
    size_mb = os.path.getsize(os.path.join(ROOT, 'demo', 'data', 'season.js')) / 1e6
    run_lines.append(['ok', f"  {size_mb:.2f} MB  demo/data/season.js"])
    scenes.append({
        'id': 'pipeline', 'rung': 'data', 'kind': 'terminal',
        'title': 'Rebuild it any time',
        'narration': ("The archive is reproducible. The pipeline lists the cycles it found in the fixes, pulls each model’s "
                      "fields for that start time, tracks the storm centre with the same code for every model, and writes the file "
                      "the chart and the query tool read. Shown shortened; the real run was on 4 December, and season.js carries its stamp."),
        'map': {'show': ['coast', 'obs', 'place'], 'lead': None},
        'steps': [{'kind': 'cmd', 'truth': 'representative',
                   'cmd': f"python3 pipeline/build_season.py --storms {STORM} --workers 4 --out demo/data",
                   'out': run_lines,
                   'note': f"Shown, never run by this lab: a rebuild downloads for an hour and rewrites demo/data. The line formats are the pipeline’s and the packager’s; {len(cycles)} is the real number of {storm['name']} cycles in season.js and the size is the real file’s."}],
    })

    scenes.append({
        'id': 'where', 'rung': 'information', 'kind': 'terminal',
        'title': f"Replay {storm['name']}: where",
        'narration': (f"The featured cycle, {INIT[:10]} 00Z, 72 hours out, measured from {PLACE[0]}. The learned model is "
                      f"{by72['AIFS']['track_error_km']} km from the later fix; the physics models {by72['IFS']['track_error_km']}, "
                      f"{by72['GFS']['track_error_km']} and {by72['HAFS-A']['track_error_km']} km. "
                      + (missing_text + ' ' if missing_text else '')
                      + "AI for where: the track rides the steering flow, a feature thousands of kilometres wide that a quarter-degree grid resolves."),
        'map': {'show': ['coast', 'obs', 'place', 'fcst'], 'lead': 72},
        'steps': [{'kind': 'cmd', 'truth': 'real', 'cmd': cmd_72, 'out': lines(out_72, cls_table),
                   'note': 'Position, track error against the fix, intensity error, and distance to a place a person cares about.'}],
    })

    scenes.append({
        'id': 'strong', 'rung': 'information', 'kind': 'terminal',
        'title': f"Replay {storm['name']}: how strong",
        'narration': (f"Same cycle, 48 hours out, when the storm was observed at {ob48['kt']} kt. The learned models say "
                      f"{by48['AIFS']['kt']} and {by48['AIGFS']['kt']} kt; the global physics models {by48['IFS']['kt']} and {by48['GFS']['kt']}; "
                      f"the hurricane model with its nest of about 2 km {by48['HAFS-A']['kt']}. Intensity lives in the eyewall, tens of kilometres wide: a quarter-degree grid trained on smoothed reanalysis blurs it, a storm-following nest of about 2 km does not. "
                      "Physics for how strong. A tornado, a few hundred yards wide and gone in minutes, is smaller still: radar, a 3 km model and a forecaster, not a global grid. Right tool, right scale."),
        'map': {'show': ['coast', 'obs', 'place', 'fcst'], 'lead': 48},
        'steps': [{'kind': 'cmd', 'truth': 'real', 'cmd': cmd_48, 'out': lines(out_48, cls_table),
                   'note': 'The kt err column is the forecast peak wind minus the observed peak wind at the valid time.'}],
    })

    scenes.append({
        'id': 'scorecard', 'rung': 'information', 'kind': 'terminal',
        'title': 'The whole season, one table',
        'narration': (f"One storm is an anecdote. On the {n72} cases where all four global models ran to 72 hours, the mean track error is "
                      f"{hom['AIFS']['72']['track_km']:.0f} km for AIFS, {hom['IFS']['72']['track_km']:.0f} for IFS, "
                      f"{hom['AIGFS']['72']['track_km']:.0f} for AIGFS and {hom['GFS']['72']['track_km']:.0f} for GFS. "
                      "Each learned model beats the physics model it starts from. At 48 hours every model is too weak, the learned ones most."),
        'map': {'show': ['coast', 'obs', 'place'], 'lead': None},
        'steps': [{'kind': 'cmd', 'truth': 'real', 'cmd': cmd_score, 'out': lines(out_score, cls_table),
                   'note': 'Homogeneous means the same cases for every model, so the comparison is fair.'}],
    })

    question = f"Will Hurricane {storm['name']} hit {PLACE[0]} this weekend? I have a crew to position."
    scenes.append({
        'id': 'path1', 'rung': 'knowledge', 'kind': 'chat',
        'title': 'Ask a chat assistant: path one, the model alone',
        'narration': ("A language model predicts the next token. Trained on text that ends at a cutoff date, with no connection "
                      "to the observing network or to any forecast model, it can only produce fluent sentences about a storm it has never "
                      "heard of. The honest answer is a refusal. The dangerous one is a confident guess."),
        'map': {'show': ['coast', 'place'], 'lead': None},
        'steps': [
            {'kind': 'turn', 'role': 'user', 'truth': 'scripted', 'text': question},
            {'kind': 'turn', 'role': 'assistant', 'truth': 'scripted',
             'text': (f"I can’t tell you. I have no live weather data and no forecast model; my training ended before this storm "
                      f"existed. Anything I said about {storm['name']}’s track would be a guess dressed as an answer. For the official "
                      "forecast and any watches or warnings, go to the National Hurricane Center and Mexico’s Servicio Meteorológico "
                      "Nacional, or let me look it up with a tool if one is connected."),
             'label': 'next-token prediction, no data'},
        ],
    })

    scenes.append({
        'id': 'path2', 'rung': 'knowledge', 'kind': 'chat',
        'title': 'Path two: search, then summarise someone else’s forecast',
        'narration': ("With web search on, the assistant fetches pages and summarises them. The forecast is now the forecaster’s, "
                      "relayed. It is as good as the page it found and the summary it wrote; the assistant adds no forecast skill of its own, "
                      "and it may blur a watch into a warning or a county line. The source matters more than the prose."),
        'map': {'show': ['coast', 'place'], 'lead': None},
        'steps': [
            {'kind': 'turn', 'role': 'user', 'truth': 'scripted', 'text': question},
            {'kind': 'turn', 'role': 'tool', 'truth': 'scripted', 'label': 'web search, result list written by a person',
             'call': 'search("Hurricane Simon advisory Puerto Vallarta")',
             'result': ("3 results\n"
                        "1. nhc.noaa.gov · Hurricane SIMON forecast advisory archive, October 2026\n"
                        "2. smn.conagua.gob.mx · Aviso de ciclón tropical en el Pacífico\n"
                        "3. a news site · “Simon strengthens off Jalisco”\n"
                        "(advisory text not reproduced here; read it at the source)")},
            {'kind': 'turn', 'role': 'assistant', 'truth': 'scripted',
             'text': ("I found the National Hurricane Center’s advisory archive for Simon and the Servicio Meteorológico Nacional’s "
                      "tropical cyclone notice. Those are the forecast; I am only pointing at them. Read the current advisory’s "
                      "watches and warnings and its forecast cone before you move a crew. If you want numbers rather than a summary, "
                      "I can query the forecast guidance directly."),
             'label': 'summary of a page; skill belongs to the page'},
        ],
    })

    call_args = {'storm': STORM, 'init': INIT, 'lead_h': 72, 'place': PLACE[0], 'lat': PLACE[1], 'lon': PLACE[2]}
    answer3 = (f"From the {INIT[:10]} 00Z guidance, 72 hours out: the learned model (AIFS) places {storm['name']} at "
               f"{by72['AIFS']['lat']:.1f}N {abs(by72['AIFS']['lon']):.1f}W, {km('AIFS')} km from {PLACE[0]}; "
               f"the physics models put it {nearest_first([m for m in r72['models'] if m['model'] != 'AIFS'])} away. "
               f"All of them are too weak on wind: {by72['AIFS']['kt']} kt from AIFS against the {ob72['kt']} kt later observed. "
               f"The archive also holds what happened: the centre passed {ob72['km_to_place']} km from the city. "
               f"This is model guidance, not an official forecast; warnings come from NHC and SMN. The decision is yours.")
    scenes.append({
        'id': 'path3', 'rung': 'knowledge', 'kind': 'chat',
        'title': 'Path three: a tool, and the numbers are the tool’s',
        'narration': ("Tool use: the language model reads the tool’s description, selects it, and writes the arguments. "
                      "The application runs the tool and hands the result back; the model turns it into sentences. The tool here is the "
                      "query you watched run two scenes ago. The assistant picked the tool and phrased the answer; the forecast model, through the tool, supplied the numbers."),
        'map': {'show': ['coast', 'obs', 'place', 'fcst'], 'lead': 72},
        'steps': [
            {'kind': 'turn', 'role': 'user', 'truth': 'scripted', 'text': question},
            {'kind': 'turn', 'role': 'tool', 'truth': 'scripted', 'label': 'tool call written by the assistant',
             'call': 'get_forecast_guidance(' + json.dumps(call_args) + ')'},
            {'kind': 'turn', 'role': 'tool', 'truth': 'real', 'label': 'tool result: ' + cmd_json,
             'result': tool_result},
            {'kind': 'turn', 'role': 'assistant', 'truth': 'scripted', 'text': answer3,
             'label': 'sentences by the assistant, numbers by the tool'},
        ],
    })

    scenes.append({
        'id': 'cluster', 'rung': 'knowledge', 'kind': 'terminal',
        'title': 'Behind the tool: one cluster, two kinds of model',
        'narration': ("On OpenShift AI the two kinds of AI sit side by side. The forecast guidance model is a predictive workload: "
                      "a KServe InferenceService with its own endpoint. The language model is a generative workload: an LLMInferenceService "
                      "on vLLM behind the Models-as-a-Service gateway, where a subscription sets token quotas and an auth policy says who may call. "
                      "No policy, 403. Over quota, 429. The organisation, not a vendor, holds those knobs."),
        'map': {'show': [], 'lead': None},
        'steps': [
            {'kind': 'cmd', 'truth': 'representative', 'cmd': 'oc get inferenceservice -n forecast-guidance',
             'out': [['dim', 'NAME             URL                                                            READY   PREV   LATEST   PREVROLLEDOUTREVISION   LATESTREADYREVISION   AGE'],
                     ['', 'track-guidance   https://track-guidance-forecast-guidance.apps.cluster.example   True                                                                 62d']],
             'note': 'Predictive: a KServe InferenceService with a ServingRuntime. The tool you saw calls this endpoint.'},
            {'kind': 'cmd', 'truth': 'representative', 'cmd': 'oc get llminferenceservice -n agency-assistant',
             'out': [['dim', 'NAME               READY   AGE'], ['', 'agency-assistant   True    41d']],
             'note': 'Generative: an LLMInferenceService on vLLM, the resource that lets a model sit behind the MaaS gateway.'},
            {'kind': 'cmd', 'truth': 'representative', 'cmd': 'oc get maassubscription,maasauthpolicy -n redhat-ai-gateway-infra',
             'out': [['dim', 'NAME                                      AGE'], ['', 'maassubscription/analysts-200k-tokens-day   41d'],
                     ['', ''], ['dim', 'NAME                                      AGE'], ['', 'maasauthpolicy/analysts-group              41d']],
             'note': 'Both are required per model and live in the MaaS infrastructure namespace: the subscription defines token limits, the policy grants gateway access.'},
            {'kind': 'cmd', 'truth': 'representative',
             'cmd': "curl -s -o /dev/null -w '%{http_code}\\n' $MAAS_URL/agency-assistant/v1/chat/completions -d @labs/season/question.json",
             'out': [['err', '403']], 'note': 'No API key and no matching auth policy: the gateway refuses before any token is generated.'},
            {'kind': 'cmd', 'truth': 'representative',
             'cmd': "curl -s -H \"Authorization: Bearer $MAAS_API_KEY\" $MAAS_URL/agency-assistant/v1/chat/completions -d @labs/season/question.json | jq '.choices[0].message.tool_calls[0].function, .usage'",
             'out': [['', '{'], ['', '  "name": "get_forecast_guidance",'],
                     ['', '  "arguments": "{\\"storm\\": \\"20E\\", \\"init\\": \\"2026-10-09T00:00Z\\", \\"lead_h\\": 72, \\"place\\": \\"Puerto Vallarta\\"}"'],
                     ['', '}'], ['', '{'], ['', '  "prompt_tokens": 412,'], ['', '  "completion_tokens": 58,'], ['', '  "total_tokens": 470'], ['ok', '}']],
             'note': 'With a key inside quota: the model answers with a tool call, and the usage block is what the subscription meters.'},
            {'kind': 'cmd', 'truth': 'representative',
             'cmd': "curl -s -H \"Authorization: Bearer $MAAS_API_KEY\" -o /dev/null -w '%{http_code}\\n' $MAAS_URL/agency-assistant/v1/chat/completions -d @labs/season/question.json",
             'out': [['err', '429']], 'note': 'The same key once the day’s token quota is spent. Showback counts it; the subscription’s token limit stops it.'},
        ],
    })

    scenes.append({
        'id': 'desk', 'rung': 'judgement', 'kind': 'desk',
        'title': 'The judgement desk',
        'narration': ("The top rung is not a screen. A forecaster issues the warning; an emergency manager moves the crew. "
                      "The desk shows what the person had in front of them: the guidance and its spread, what the guidance is bad at, "
                      "who holds the authority, and the choice. The model gave a number. The person owned the decision, and the log says what it rested on."),
        'map': {'show': ['coast', 'obs', 'place', 'fcst'], 'lead': 72},
        'steps': [
            {'kind': 'card', 'truth': 'derived', 'title': 'What the guidance says, 72 h',
             'lines': [f"{m['model']}: {m['km_to_place']} km from {PLACE[0]}, {m['kt']} kt" for m in r72['models']]
                      + [f"spread between models: {min(m['track_error_km'] for m in r72['models'])} to {max(m['track_error_km'] for m in r72['models'])} km of error against the later fix"]},
            {'kind': 'card', 'truth': 'derived', 'title': 'What the guidance is bad at',
             'lines': [f"peak wind at 48 h: AIFS {by48['AIFS']['kt']}, AIGFS {by48['AIGFS']['kt']}, IFS {by48['IFS']['kt']}, GFS {by48['GFS']['kt']}, HAFS-A {by48['HAFS-A']['kt']} kt",
                       f"observed at that hour: {ob48['kt']} kt", f"the learned models’ 48 h winds are {ob48['kt'] - by48['AIFS']['kt']} and {ob48['kt'] - by48['AIGFS']['kt']} kt short"]},
            {'kind': 'card', 'truth': 'scripted', 'title': 'Who holds the authority',
             'lines': ['watches and warnings: the National Hurricane Center and the Servicio Meteorológico Nacional',
                       'model output is guidance; by policy a forecaster issues the warning', 'the assistant relayed; it did not decide']},
            {'kind': 'card', 'truth': 'scripted', 'title': 'The decision',
             'lines': ['pre-position the crew inland of the bay tonight', 'alternative: wait for the 12Z cycle and the next advisory',
                       'reading: trust the learned models for where, not for how strong',
                       'rests on: the 00Z guidance above, the current advisory, the road closure plan'],
             'form': [['Decided by', 'a named person, not the model'], ['Signed', '✓'], ['Logged with', 'the guidance it rested on']]},
        ],
    })

    scenes.append({
        'id': 'run', 'rung': 'data', 'kind': 'terminal',
        'title': 'Run it yourself',
        'narration': ("The whole simulation is also a lab script in the kit’s format. Simulate mode prints these scenes on any laptop with "
                      "nothing installed but bash and Python. Live mode runs the query tool for real against season.js; the pipeline rebuild is only ever shown; "
                      "the cluster steps run only when oc is on the path and logged in, and are shown otherwise. Rebuild the scenes with tools/build-season-demo.py whenever the pipeline writes a new season."),
        'map': {'show': ['coast', 'obs', 'place', 'fcst'], 'lead': None},
        'steps': [
            {'kind': 'cmd', 'truth': 'real', 'cmd': 'LAB_MODE=simulate LAB_SPEED=0 ./labs/season/run.sh | sed -n 2,5p',
             'out': [['head' if i == 1 else 'dim', ln] for i, ln in enumerate(lab_header_lines or ['(run the build once more to capture the lab header)'])],
             'note': 'LAB_MODE=live runs tools/ask.py for real; LAB_PACE=step waits for Enter between commands when a terminal is attached.'},
        ],
    })

    # map data
    coast = [[16.85, -99.9], [17.64, -101.55], [17.95, -102.2], [18.1, -102.9], [18.7, -103.7], [19.05, -104.32],
             [19.2, -104.68], [19.6, -105.1], [20.4, -105.7], [20.5, -105.4], [20.65, -105.23], [20.77, -105.53],
             [21.1, -105.3], [21.54, -105.29], [22.3, -105.7], [23.22, -106.42], [24.0, -107.1], [24.8, -108.0], [25.6, -109.05], [26.0, -109.4]]
    baja = [[26.0, -112.4], [25.0, -112.1], [24.3, -111.6], [23.4, -110.3], [22.9, -109.9], [23.6, -109.5], [24.14, -110.31], [25.0, -110.7], [26.0, -111.35]]
    fc = {m: [[p[0], p[1], p[2], p[3]] for p in storm['runs'][INIT][m]] for m in storm['runs'][INIT]}
    obs = [[o[0], o[1], o[2], o[3]] for o in storm['obs']]
    return {
        'title': f"The 2026 season, replayed: a screen simulation",
        'subtitle': (f"Hurricane {storm['name']} and the whole eastern Pacific season through a terminal, a chat assistant, a cluster and a desk. "
                     "Every number from this repository’s own verification."),
        'meta': {'season': 2026, 'generated': d['generated'], 'storm': STORM, 'name': storm['name'], 'init': INIT,
                 'place': {'name': PLACE[0], 'lat': PLACE[1], 'lon': PLACE[2]}, 'peak_kt': storm['peak_kt'],
                 'models': d['models'],
                 'honesty': ("Lines marked real are the output of the named command over demo/data/season.js, captured when this page was built. "
                             "Lines marked derived are numbers computed from season.js by the page builder, in sentences a person wrote. "
                             "Lines marked representative show what the pipeline or an OpenShift cluster prints, shortened and anonymised. "
                             "Lines marked scripted are the chat assistant’s words and the search result, written by a person to show the three documented paths. "
                             "No language model was called to make this page. Terminal tables pan sideways on a narrow screen.")},
        'rungs': [{'id': r, 'label': r, 'colour': RUNG_COLOUR.get(r, '#888'),
                   'weather': w} for r, w in [('judgement', 'the warning is issued, signed, by a person'),
                                                ('knowledge', 'why the models disagree; a tool call; a summary'),
                                                ('information', 'analysis, forecast fields, verification tables'),
                                                ('data', 'balloons, satellites, fixes; the archive')]],
        'map': {'box': d['hero_box'][STORM], 'coast': coast, 'baja': baja, 'obs': obs, 'fcst': fc,
                'place': {'name': PLACE[0], 'lat': PLACE[1], 'lon': PLACE[2]},
                'colours': {'AIFS': '#286C88', 'IFS': '#5B2E91', 'GFS': '#96620A', 'AIGFS': '#1E7A55', 'HAFS-A': '#CC0000'}},
        'scenes': scenes,
    }


# --------------------------------------------------------------------------- lab script

def sh_single(s: str) -> str:
    return "'" + s.replace("'", "'\\''") + "'"


def write_lab(demo: dict, path: str):
    L = []
    L.append('#!/usr/bin/env bash')
    L.append('# Season lab: the 2026 eastern Pacific hurricanes as a screen simulation.')
    L.append('# Generated by tools/build-season-demo.py from demo/data/season.js. Edit the generator, not this file.')
    L.append('#')
    L.append('#   LAB_MODE=simulate   print every scene (default; needs bash only)')
    L.append('#   LAB_MODE=live       run the query tool for real; cluster steps run only if oc is present')
    L.append('#   LAB_PACE=step       wait for Enter between commands')
    L.append('set -euo pipefail')
    L.append('cd "$(dirname "${BASH_SOURCE[0]}")/../.."')
    L.append('source tools/lib.sh')
    n_steps = sum(1 for sc in demo['scenes'] for st in sc['steps']
                  if (st['kind'] == 'cmd' and not st['cmd'].startswith('LAB_MODE=')) or (st['kind'] == 'turn' and st.get('truth') == 'real'))
    L.append(f'LAB_STEPS_TOTAL={n_steps}')
    L.append('')
    L.append('# A cluster step runs for real only when oc is on the path and logged in; otherwise it is shown, even in live mode.')
    L.append('cluster_step() {')
    L.append('  local save="$LAB_MODE"')
    L.append('  if [[ "$LAB_MODE" == "live" ]] && ! { command -v oc >/dev/null 2>&1 && oc whoami >/dev/null 2>&1; }; then LAB_MODE=simulate; fi')
    L.append('  step "$@"')
    L.append('  LAB_MODE="$save"')
    L.append('}')
    L.append('# A shown step is never run: the pipeline rebuild downloads for an hour and rewrites demo/data.')
    L.append('show_step() { local save="$LAB_MODE"; LAB_MODE=simulate; step "$@"; LAB_MODE="$save"; }')
    L.append('# step() reads its heredoc from stdin, so pacing has to ask the terminal directly.')
    L.append('_lab_pause() {')
    L.append('  [[ "$LAB_PACE" != "step" ]] && return 0')
    L.append('  [[ -r /dev/tty ]] || return 0')
    L.append('  printf \'%s[Enter] to run, s to skip, q to quit: %s\' "$C_DIM" "$C_RESET"')
    L.append('  local key; read -r key </dev/tty || return 0')
    L.append('  case "$key" in q|Q) printf \'\\n%sLab stopped by user.%s\\n\' "$C_DIM" "$C_RESET"; exit 0 ;; s|S) return 1 ;; *) return 0 ;; esac')
    L.append('}')
    L.append('say() { printf \'%s%s%s\\n\' "$C_KEY" "$*" "$C_RESET"; }')
    L.append('# Live cluster steps need these; the defaults keep set -u quiet when they are absent.')
    L.append('MAAS_URL="${MAAS_URL:-https://maas.apps.cluster.example}"')
    L.append('MAAS_API_KEY="${MAAS_API_KEY:-}"')
    L.append('')
    L.append(f'lab_header "WX" {sh_single(demo["title"])} "OpenShift AI · KServe · Models-as-a-Service · season.js"')
    L.append('')
    L.append(f'lab_note {sh_single("Truth labels: real = output of the command over season.js; derived = numbers computed from season.js in sentences a person wrote;")}')
    L.append(f'lab_note {sh_single("representative = what the pipeline or a cluster prints, shortened; scripted = the assistant’s words, written by a person.")}')
    L.append(f'lab_note {sh_single("No language model was called to make this lab.")}')
    for i, sc in enumerate(demo['scenes'], 1):
        L.append('')
        L.append('lab_section ' + sh_single(str(i) + '. ' + sc['title'] + '  [' + sc['rung'] + ']'))
        for ln in _wrap(sc['narration'], 92):
            L.append(f'lab_note {sh_single(ln)}')
        for st in sc['steps']:
            if st['kind'] == 'cmd':
                if st['truth'] == 'representative' and (st['cmd'].startswith('oc ') or st['cmd'].startswith('curl ')):
                    fn = 'cluster_step'
                elif st['truth'] == 'representative':
                    fn = 'show_step'
                else:
                    fn = 'step'
                if st.get('note'):
                    L.append(f'lab_note {sh_single("[" + st["truth"] + "] " + st["note"])}')
                cmd = st['cmd'].replace('"', '\\"').replace('$', '\\$') if st['truth'] == 'representative' else st['cmd'].replace('"', '\\"')
                if st['cmd'].startswith('LAB_MODE='):
                    # the lab must not recurse into itself; show the header text as a note instead
                    L.append(f'lab_note {sh_single("[real] " + st["cmd"])}')
                    for _, text in st['out']:
                        L.append(f'say {sh_single(text)}')
                    continue
                L.append(f'{fn} "{cmd}" <<\'OUT\'')
                for _, text in st['out']:
                    L.append(text)
                L.append('OUT')
            elif st['kind'] == 'turn':
                if st['role'] == 'user':
                    L.append(f'say {sh_single("you>        " + st["text"])}')
                elif st['role'] == 'assistant':
                    L.append(f'lab_note {sh_single("[scripted] " + st.get("label", "assistant"))}')
                    for ln in _wrap(st['text'], 84):
                        L.append(f'say {sh_single("assistant>  " + ln)}')
                else:
                    if st.get('call'):
                        L.append(f'lab_note {sh_single("[" + st["truth"] + "] " + st.get("label", "tool"))}')
                        L.append(f'say {sh_single("tool call>  " + st["call"])}')
                    if st.get('result') and st['truth'] == 'real':
                        cmd = st['label'].split(': ', 1)[1]
                        L.append(f'lab_note {sh_single("[real] tool result: the command below is what the application ran")}')
                        L.append(f'step "{cmd}" <<\'OUT\'')
                        L.extend(capture_cmd(cmd).split('\n'))
                        L.append('OUT')
                    elif st.get('result'):
                        L.append(f'lab_note {sh_single("[" + st["truth"] + "] " + st.get("label", "tool result"))}')
                        for ln in st['result'].split('\n'):
                            L.append(f'say {sh_single("tool result> " + ln)}')
            elif st['kind'] == 'card':
                L.append(f'lab_note {sh_single("[" + st["truth"] + "] " + st["title"])}')
                for ln in st['lines']:
                    L.append(f'say {sh_single("  - " + ln)}')
                for k, v in st.get('form', []):
                    L.append(f'say {sh_single("  " + k + ": " + v)}')
    L.append('')
    L.append('lab_footer')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    os.chmod(path, 0o755)


QUESTION = {
    'model': 'agency-assistant',
    'messages': [{'role': 'user', 'content': 'Will Hurricane Simon hit Puerto Vallarta this weekend? I have a crew to position.'}],
    'tools': [{'type': 'function', 'function': {
        'name': 'get_forecast_guidance',
        'description': 'Model guidance for a named storm from the season archive: positions, winds and distance to a place at one lead time. Not an official forecast.',
        'parameters': {'type': 'object', 'properties': {
            'storm': {'type': 'string', 'description': 'storm id, for example 20E'},
            'init': {'type': 'string', 'description': 'forecast cycle, for example 2026-10-09T00:00Z'},
            'lead_h': {'type': 'integer', 'description': 'lead time in hours'},
            'place': {'type': 'string'}, 'lat': {'type': 'number'}, 'lon': {'type': 'number'}},
            'required': ['storm', 'init', 'lead_h']}}}],
    'tool_choice': 'auto',
}


def write_question(path: str):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(QUESTION, f, indent=1)
        f.write('\n')


def capture_cmd(cmd: str) -> str:
    return subprocess.run(['bash', '-c', cmd], cwd=ROOT, capture_output=True, text=True, check=True).stdout.rstrip('\n')


def _wrap(text: str, width: int) -> list:
    words, out, cur = text.split(), [], ''
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            out.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        out.append(cur)
    return out


# --------------------------------------------------------------------------- player

def write_html(demo: dict, path: str, font_href: str):
    tpl = open(os.path.join(ROOT, 'tools', 'season-demo.tpl.html'), encoding='utf-8').read()
    data = json.dumps(demo, ensure_ascii=False).replace('</', '<\\/')
    html = tpl.replace('__FONT_HREF__', font_href).replace('__TITLE__', demo['title']).replace('__DATA__', data)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--json', default='demo/season-demo.json')
    ap.add_argument('--lab', default='labs/season/run.sh')
    ap.add_argument('--html', default='presentation/two-kinds-of-ai/demo.html')
    ap.add_argument('--font-css', default='../../demo/fonts/fonts.css', help="stylesheet href for the player; 'google' uses Google Fonts")
    ap.add_argument('--check', action='store_true', help='re-capture every real line and compare with the committed scenes')
    a = ap.parse_args()
    d = ask.load()

    lab_path = os.path.join(ROOT, a.lab)
    header = None
    if os.path.exists(lab_path):
        header = subprocess.run(['bash', '-c', 'LAB_MODE=simulate LAB_SPEED=0 NO_COLOR=1 ' + a.lab + ' | sed -n 2,5p'],
                                cwd=ROOT, capture_output=True, text=True).stdout.rstrip('\n').split('\n')
    demo = build_scenes(d, header)
    if a.check:
        old = json.load(open(os.path.join(ROOT, a.json), encoding='utf-8'))
        bad = []
        for sc_old, sc_new in zip(old['scenes'], demo['scenes']):
            if sc_old.get('narration') != sc_new.get('narration'):
                bad.append(f"{sc_old['id']}: narration")
            if len(sc_old['steps']) != len(sc_new['steps']):
                bad.append(f"{sc_old['id']}: step count"); continue
            for st_old, st_new in zip(sc_old['steps'], sc_new['steps']):
                if st_old.get('truth') in ('real', 'derived'):
                    for key in ('cmd', 'out', 'result', 'lines', 'form', 'label', 'truth'):
                        if st_old.get(key) != st_new.get(key):
                            bad.append(f"{sc_old['id']}: {st_old.get('cmd') or st_old.get('title') or st_old.get('label')} ({key})"); break
        if old.get('map') != demo.get('map') or old.get('meta') != demo.get('meta'):
            bad.append('map or meta')
        if bad or len(old['scenes']) != len(demo['scenes']):
            print('season-demo.json is stale for:\n  ' + '\n  '.join(bad or ['scene count']))
            return 1
        n_real = sum(1 for s in demo['scenes'] for t in s['steps'] if t.get('truth') == 'real')
        n_der = sum(1 for s in demo['scenes'] for t in s['steps'] if t.get('truth') == 'derived')
        print(f"season-demo.json: every real and derived line and every narration matches season.js ({n_real} real steps, {n_der} derived cards)")
        return 0

    os.makedirs(os.path.dirname(lab_path), exist_ok=True)
    write_question(os.path.join(os.path.dirname(lab_path), 'question.json'))
    write_lab(demo, lab_path)
    if header is None:  # first build: now the lab exists, capture its header and rebuild the last scene
        header = subprocess.run(['bash', '-c', 'LAB_MODE=simulate LAB_SPEED=0 NO_COLOR=1 ' + a.lab + ' | sed -n 2,5p'],
                                cwd=ROOT, capture_output=True, text=True).stdout.rstrip('\n').split('\n')
        demo = build_scenes(d, header)
        write_lab(demo, lab_path)
    with open(os.path.join(ROOT, a.json), 'w', encoding='utf-8') as f:
        json.dump(demo, f, ensure_ascii=False, indent=1)
        f.write('\n')
    font = GOOGLE_FONTS if a.font_css == 'google' else a.font_css
    write_html(demo, os.path.join(ROOT, a.html), font)
    n_real = sum(1 for s in demo['scenes'] for t in s['steps'] if t.get('truth') == 'real')
    print(f"wrote {a.json}, {a.lab}, {a.html}: {len(demo['scenes'])} scenes, {n_real} real steps")
    return 0


if __name__ == '__main__':
    sys.exit(main())
