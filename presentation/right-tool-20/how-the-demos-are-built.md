# How the demos are built and why they matter

Dec 11, 2026 · Brad Michael Scalio · companion to the talk "Will it rain tomorrow? Forecasting the Storm"

## The point in one paragraph

Every demo in the talk is the same small stack: open forecast data, a scoring pipeline, a data file, and a chat assistant that answers only through tools that read that file. It is packaged once, in one Red Hat UBI 9 container image, and that image runs unchanged on a laptop with Podman, on OpenShift Local, and on an OpenShift cluster in a data centre. So a forward team on a ship, a clinic or a store counter gets the same numbers from the same code as the operations centre, even when the network drops. The person still makes the call. The tools make sure every site is judging from the same facts, with the right-sized tool for where they are.

The talk shows three demos: the **season replay** (the forecast AI, scored), the **season simulation** (what a chat assistant does with that data, scene by scene) and **Ask the season** (the chat assistant itself, running on the data). The laptop recording and the OpenShift deploy are how they travel.

## Build sequence

The demos were built in this order. Each step uses only what the step before it produced.

1. **Pull the open data.** `pipeline/models.py` reads the public buckets for GFS and AIGFS (NOAA, on AWS) and IFS and AIFS (ECMWF open data). It uses HTTP range requests to fetch only sea-level pressure and 10 m wind, about 2 MB a step instead of the whole file. Observed storm positions come from NOAA's TCVitals (`pipeline/tcvitals.py`), and the HAFS-A hurricane model's own tracks are added for reference.
2. **Track and score every forecast.** `pipeline/tracker.py` runs one vortex tracker over all four global models, so the comparison is fair. `pipeline/build_season.py` scores 222 forecasts of the twelve 2026 eastern Pacific hurricanes against where each storm really went. A full run is 30 to 60 minutes on a laptop; one storm takes about 3 minutes.
3. **Package the result as data.** `pipeline/package_demo.py` writes `demo/data/season.js`: tracks, intensities, errors and the scorecard. This one file is the shared source of truth for every demo after it.
4. **Season replay (the forecast AI demo).** `demo/index.html` draws that file: the storm replay on Hurricane Simon, wind fields and the season scorecard. It is a static page with bundled fonts, so it runs offline in any browser.
5. **The query tool.** `tools/ask.py` answers fixed questions from the same file: season, scorecard, one storm, distance to a place. It is the tool a chat assistant would call instead of guessing.
6. **Season simulation (chatbot examples).** `presentation/two-kinds-of-ai/demo.html` plays eleven scenes: terminal, chat assistant, cluster and the judgement desk. `tools/build-season-demo.py` builds it from `season.js`, and its `--check` flag fails if a line labelled real no longer matches the data.
7. **Ask the season (the chatbot with the data loaded).** `presentation/right-tool-20/chat.html` gives a chat assistant five tools over `season.js` and shows each tool call in a trace pane. By default it answers with a built-in keyword router and fixed templates, so it runs offline and cannot invent a number. **Connect a model** sends the same five tools to any OpenAI-compatible endpoint: Ollama or RamaLama on the laptop, or vLLM behind Models-as-a-Service on OpenShift AI.
8. **One container image.** The `Containerfile` builds everything above onto Red Hat UBI 9 (`ubi9/python-312`) and runs as a non-root user, as OpenShift requires. One image does two jobs: it serves the demo on port 8080, and it reruns the pipeline as a Job to refresh the data.
9. **The laptop.** `podman build` and `podman run` start that image on a laptop. `Containerfile.aifs` runs ECMWF's AIFS model itself in a UBI 9 container, on a laptop GPU or slowly on CPU. `ramalama serve` gives the chat assistant a local language model.
10. **The cluster.** `oc apply -k deploy/openshift` creates the same image in OpenShift: a BuildConfig builds the Containerfile from GitHub, and a Deployment, Service and Route serve it. A shared volume holds the data, and a CronJob reruns the pipeline daily at 06:00 UTC. `notebooks/explore.ipynb` opens the same results in an OpenShift AI workbench.

The same `season.js` sits under steps 4 to 10. The same image runs in steps 8 to 10. Changing where it runs never changes the answer.

## Where each piece shows up in the talk

| Slide | What you see | Built from |
| --- | --- | --- |
| 9 | Season replay, live inside the slide | `demo/index.html` reading `season.js` |
| 11, 12, 29 | Animated graphics: eyewall grid window, steering flow, zoom-out | SVG animations from `tools/build-animated-heroes.py` and `tools/build-steering-hero.py`, recorded to mp4 in `presentation/media/` for PowerPoint and Google Slides |
| 18 | Season simulation, scenes 6 to 8 | `presentation/two-kinds-of-ai/demo.html` from `tools/build-season-demo.py` |
| 21 | Ask the season, built-in (offline) mode | `presentation/right-tool-20/chat.html` with five tools over `season.js` |
| 26 | Laptop session recording | Real commands, shortened output |
| 44, 45 | Q&A: how the demos were made, where they run and where the docs are | This document, in slide form |

## How the talk itself is built and hosted

- **Slides are Markdown.** `presentation/right-tool-20/deck.md` is a Marp deck. `marp --html` makes `slides.html` (demos run inside it), and `marp --pptx` plus `tools/pptx-embed.py` make `right-tool-20.pptx`, with screenshots and "Open live" buttons where a slide holds a live page, and the animations and recordings as embedded videos.
- **The graphics are code.** Every full-slide graphic is an SVG written by a Python script in `tools/`, so a number change is a rebuild, not a redraw.
- **The talk track is generated.** `tools/build-talk-track.py` writes the presenter page `talk-track.html` (directions, what to say, background and Q&A per slide) and puts the same Say, Bridge and joke lines into each slide's presenter notes.
- **Hosting.** Everything is static files on GitHub Pages from the public `nommsweyMX/weather-ai` repository, so the demos open from any browser with no server. The same container image runs on OpenShift (with the daily CronJob) and on a laptop with Podman, with no network needed.
- **Links.** Slides: https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/slides.html · Presenter page: https://nommsweymx.github.io/weather-ai/presentation/right-tool-20/talk-track.html · Repository and README: https://github.com/nommsweyMX/weather-ai

## Why it matters to SAs and customers

The demos prove one claim: the knowledge a person uses to make a call is the same wherever they stand, because the code and the data are the same. That is what customers with forward teams need, whether the network is a data centre backbone, a satellite link or nothing at all.

&#91;embedded content: where the demo stack runs · 3 sites, 1 image\]

Read it top down: open data feeds the data centre, the same image and data file go to the edge and the laptop, and every site ends at a person making the call.

| Who | Where they decide | What the demo proves for them |
| --- | --- | --- |
| Emergency managers and deployed response teams | A field command post or a ship, often on a weak link | The replay and Ask the season keep working offline, with the same numbers headquarters sees |
| Point of care (public health, clinics) | A clinic or field hospital | A local chat assistant answers from approved data through tools, so it cannot invent a figure |
| Point of sale (retail, logistics, financial accounts) | A store, depot or branch | The same image scales down to one box and up to a cluster without a rewrite |
| The central data centre team | OpenShift and OpenShift AI | One build, one pipeline, one set of models to govern, with quotas and showback through Models-as-a-Service |

**Right tool, right time** is the rule behind the picture. Use the forecast AI for where a storm goes and a physics model for how strong it gets. Use a chat assistant only to read out what the tools return. Use a laptop for one storm and one analyst, MicroShift where the link fails, and a cluster for every cycle and many users. The customer ideas beyond weather (health, retail, financial) are discovery ideas, not tested deployments.

For an account SA, the value is that one conversation covers the whole estate. The same Red Hat stack runs at the edge, in the data centre and in the cloud, so the customer buys consistency rather than another island.

## Saying it in the room, and what is real

A line for the room: "Same container, same data, same answer, whether it's in the data centre, on the ship or on my laptop with the Wi-Fi off. The model doesn't make the call. It makes sure everyone making the call is looking at the same facts."

| Piece | Status |
| --- | --- |
| Season scores (222 forecasts, 12 hurricanes) | Real: computed by the pipeline from open data, verified against NHC/JTWC TCVitals fixes |
| Season replay and Ask the season (built-in answerer) | Real and running on Pages; numbers come only from `season.js` |
| Season simulation | Scripted scenes; every pane is labelled real, derived, representative or scripted |
| Ask the season with a live model | Built for Ollama, RamaLama and OpenShift AI MaaS; tested only against a stand-in server, so rehearse with your model first |
| Laptop session video | Mock recording: real commands, shortened output |
| OpenShift deploy | Manifests in `deploy/openshift`; the BuildConfig builds the `main` branch |
| Edge with MicroShift, and customer uses beyond weather | Design and discovery ideas, not tested deployments |

Sources: the weather-ai repository ([README](https://github.com/nommsweyMX/weather-ai#readme), `Containerfile`, `deploy/openshift`, `tools/ask.py`).
