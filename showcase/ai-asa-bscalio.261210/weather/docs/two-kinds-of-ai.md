# Will it rain tomorrow? A companion note

What the forecast AI models choose and use, what a consumer chat assistant predicts instead, and why serving both kinds of model on one governed OpenShift AI cluster matters for every agency with its own weather.

## The question everyone asks

Ask a room of federal technologists who has typed "will it rain tomorrow" into a consumer chat assistant (ChatGPT) this month, and most hands go up. Weather is the one domain where a machine's answer is checked against reality the next day, where public agencies have published forecasts and verification scores for decades, and where those agencies now run learned models in production beside their physics models. For predictive AI against generative AI, and what a governed platform must do to let an agency run both, weather is the cleanest example we have.

This note follows the talk without the slides: the chain from balloon launch to signed warning, what the forecast AI models consume and emit, what the chat assistant's vendor says its model is trained to do, and how OpenShift AI serves both kinds of model on one cluster, the language model behind the Red Hat Models-as-a-Service gateway. Every fact was read on a primary page on 7 December 2026, the scale and other-accounts sections on 8 December; anything that was not is in the verify list.

> Weather is the one domain where a machine's answer is checked against reality the next day.

**Recap: Weather is the cleanest test of predictive against generative AI, because tomorrow checks the answer.**

- Ask a room of federal technologists who has typed "will it rain tomorrow" into a chat assistant this month, and most hands go up; public agencies have published forecasts and verification scores for decades.
- Those agencies now run learned models in production beside their physics models.
- The platform question: can an agency run both kinds of model, governed, on one cluster?
- Every fact in this note was read on a primary page on 7 or 8 December 2026; what was not is in the verify list.

## What a forecast actually is

A forecast is not a sentence. It is the last link of a chain, each link documented by the agencies that run it. It starts with instruments: the National Weather Service launches radiosondes at 92 stations; "worldwide, there are over 800 upper-air observation stations and through international agreements data are exchanged between countries", twice a day, "365 days a year". Satellites, aircraft, ships, buoys and radar add to the stream.

The second link is the one a chat assistant has no equivalent of. Data assimilation, in ECMWF's 2025 fact sheet, "combines the latest observations with a short-range forecast constrained by previous observations to obtain the best possible estimate of the current state of the Earth system. That estimate, called the analysis, is used as the initial conditions on which weather forecasts are based." ECMWF has used 4D-Var since 1997, and "overall today satellite data make the biggest contribution to global forecast skill".

![Seven links, observe, assimilate, analysis, model, ensemble and blend, review, warn, each coloured by the ladder rung it serves: data for observation, information from assimilation through the blend, knowledge for the forecaster's review, judgement for the warning.](img/two-kinds/wxchain.png)

*Seven links, observe, assimilate, analysis, model, ensemble and blend, review, warn, each coloured by the ladder rung it serves: data for observation, information from assimilation through the blend, knowledge for the forecaster's review, judgement for the warning.*

The model steps that state forward: NOAA's GFS at 13 km, four times a day, to 16 days. Because "the atmosphere is a chaotic system", the centres run ensembles; ECMWF's ENS is "an ensemble of 51 forecasts", and the greater the spread, the greater the uncertainty. Then the blend: the National Blend of Models is "calibrated forecast guidance based on a blend of both NWS and non-NWS numerical weather prediction model data", meant as "a consistent starting point for the gridded forecast".

Then people. "Often, the models yield different results, and in these circumstances, forecasters will determine which models perform best for the given situation or seek a blended solution." The warning is a human act by instruction: NWS Instruction 10-511 says "WFO forecasters issue TORs", and a tornado emergency "should never be a single forecaster's choice, but rather a team decision".

> It should never be a single forecaster's choice, but rather a team decision.

**Recap: A forecast is the last link of a documented chain, and the warning is a human act by instruction.**

- Observe: NWS radiosondes at 92 stations, over 800 upper-air stations worldwide, twice a day, 365 days a year.
- Assimilate: the analysis combines observations with a short-range forecast and becomes the initial condition. A chat assistant has no equivalent.
- Model, ensemble, blend: GFS at 13 km four times a day; ECMWF's ENS runs 51 forecasts; the National Blend of Models is meant as a consistent starting point for the gridded forecast.
- Review and warn: forecasters weigh models that disagree, "WFO forecasters issue TORs", and a tornado emergency is "a team decision".

## What the forecast AI models choose and use

The learned models take the model step. ECMWF's authors write that "the AIFS has been fully operational at ECMWF since the 25th of February 2025"; it "is run four times daily alongside ECMWF's physics-based NWP model", with weights "published under a Creative Commons Attribution 4.0 International (CC BY 4.0)". NOAA's Service Change Notice put AIGFS, a 31-member AIGEFS and a 62-member hybrid HGEFS into operations "effective on December 17, 2025", the first two "based on Google DeepMind's GraphCast model", an open model.

What do they use? Decades of reanalysis: AIFS pre-training "was performed on ERA5 for the years 1979 to 2022", then fine-tuning on "operational real-time IFS NWP analyses for the years 2016 to 2022", about one week on 64 GPUs. An analysis to start from: "The AIFS uses the same initial conditions for its forecasts as the IFS", built from "around 60 million quality-controlled observations" every six hours. The National Hurricane Center says the same of the US models: "AIWP models also begin with the initial conditions".

![A six-row table, one row per model (AIFS Single, AIGFS, GraphCast, GenCast, Pangu-Weather, FastNet), with columns for who built it and when, what it is initialised from, what it outputs, and its licence or operational status.](img/two-kinds/wxmodels.png)

*A six-row table, one row per model (AIFS Single, AIGFS, GraphCast, GenCast, Pangu-Weather, FastNet), with columns for who built it and when, what it is initialised from, what it outputs, and its licence or operational status.*

What do they emit? Physical fields on a grid of roughly 0.25 degrees, six hours at a time. Pangu-Weather makes the artefact concrete: four ONNX files of about 1.1 GB, one gridded state in, the state 1, 3, 6 or 24 hours later out. They are cheap: "A 10-day forecast can be produced in about 2 minutes and 30 seconds on a single A100 GPU", ECMWF reports "a reduction of approximately 1,000 times in energy use", and an AIGFS run uses "only 0.3% of the computing resources of the operational GFS".

Licences differ sharply. AIFS weights are CC BY 4.0 and NOAA's products CC0; Pangu-Weather's weights are "BY-NC-SA 4.0" and "the commercial use of these models is forbidden"; the Met Office's FastNet is "not intended for operational forecasting, safety-critical decision making or issuing public warnings". The GraphCast weights licence is on the verify list.

> One gridded state in, the state six hours later out. No language anywhere.

**Recap: The learned models take the model step: an analysis in, gridded fields out, no language anywhere.**

- AIFS has been fully operational at ECMWF since 25 February 2025; NOAA put AIGFS, AIGEFS and HGEFS into operations on 17 December 2025.
- Trained on decades of reanalysis (AIFS: ERA5, 1979 to 2022) and started from the same analysis as the physics model.
- Cheap to run: a 10-day forecast in about 2 minutes 30 seconds on a single A100 GPU; an AIGFS run uses 0.3% of the operational GFS's computing.
- Licences differ: AIFS CC BY 4.0, NOAA's products CC0, Pangu-Weather non-commercial, FastNet not for operational forecasting.

## The 2026 season, replayed

The repository this note lives in is the showcase. Its pipeline replays every forecast that four global models made while a 2026 eastern Pacific hurricane was alive, 222 forecasts from 20 July to 28 October, and scores each one against the fixes the National Hurricane Center sent to the models in real time. Each learned model is paired with the physics model that shares its starting analysis, AIGFS with GFS at NOAA and AIFS with IFS at ECMWF, so what differs inside a pair is only the forecast engine, which is exactly the question this talk asks.

On where the storm goes, the learned models win. Mean 72-hour track error on the same 145 cases was 89 km for AIFS, 114 km for IFS, 121 km for AIGFS and 143 km for GFS. Each AI model beat its physics sibling at every lead time from 12 hours on, and AIFS had the smallest 72-hour error for ten of the twelve hurricanes. For Hurricane Simon, from the forecast made at 00Z on 9 October, AIFS was 34 km off at 72 hours while IFS was 119 km and GFS 206 km off.

![Two charts from this repository's verification of the 2026 eastern Pacific season: mean 72-hour track error on 145 homogeneous cases, where each AI model beats the physics model it starts from, and 48-hour peak-wind bias, where the AI models run far too weak and only the 2 km hurricane model comes close to zero.](img/two-kinds/hurricanes.png)

*Two charts from this repository's verification of the 2026 eastern Pacific season: mean 72-hour track error on 145 homogeneous cases, where each AI model beats the physics model it starts from, and 48-hour peak-wind bias, where the AI models run far too weak and only the 2 km hurricane model comes close to zero.*

On how strong it gets, they lose. At 48 hours the learned models forecast storms 41 and 30 kt weaker than observed, against about 20 kt for the physics pair and 5 kt for HAFS-A, NOAA's hurricane-specific model with a 2 km moving nest. A 25 km grid trained on smoothed reanalysis blurs an eyewall; the same AIFS forecast that placed Simon correctly gave it a 42 kt peak for a storm that reached 134 kt. The lesson for an agency is the one the whole talk is built on: use the learned model for the track, physics or a corrected model for intensity, and keep a person reading both before anything is issued. Two caveats travel with the numbers: the observed track is the operational TCVitals, not the final best track, and the tracker is simpler than the operational ones, so absolute errors run a little high while the comparison between models stays fair.

The same numbers can be watched rather than read. demo.html, beside the talk, is a self-playing screen simulation in eleven scenes: a terminal runs the repository's query tool over season.js (the season list, Simon's 9 October cycle at 72 and 48 hours measured from Puerto Vallarta, the season scorecard); a chat pane shows the three ways an assistant answers the question "will Simon hit Puerto Vallarta", the model alone, search, and a tool whose result is the query tool's own JSON; a cluster pane shows the KServe InferenceService, the LLMInferenceService behind the Models-as-a-Service gateway, the subscription and auth policy, and the 403 and 429 the gateway returns; and a desk shows what the person deciding had in front of them. Every pane is labelled real, derived, representative or scripted, and no language model was called to make it. labs/season/run.sh plays the same scenes in the kit's lab format, and tools/build-season-demo.py regenerates all three from season.js, with a check that fails when the committed scenes no longer match the data.

> The AI saw where Simon was going. It did not see how strong Simon was.

**Recap: The AI models won on where the storm went and lost on how strong it got.**

- 222 forecasts from four models, 20 July to 28 October 2026, scored against the fixes NHC sent to the models in real time.
- Track at 72 hours on 145 cases: AIFS 89 km, IFS 114, AIGFS 121, GFS 143. Each AI model beat its physics sibling from 12 hours on.
- Intensity at 48 hours: the AI models 41 and 30 kt too weak, the physics pair about 20 kt, HAFS-A 5 kt.
- Use the learned model for the track, physics or a corrected model for intensity, and keep a person reading both.
- Two caveats: the observed track is the operational TCVitals, not the final best track, and the tracker is simpler than the operational ones, so absolute errors run a little high while the comparison between models stays fair.

## A matter of scale: why the learned models win on where and lose on how strong

The season's two results have one cause. Where a hurricane goes is set by the air it is embedded in. A May 2026 preprint on steering tropical cyclones inside an AI weather model opens with the textbook statement: "Tropical cyclone (TC) trajectories are governed by large-scale steering flows and exhibit sensitive dependence on atmospheric initial conditions." The physics-based downscaling model behind another preprint spells out the classical approximation: the storm "follows a weighted-average of the large-scale winds, plus a poleward and westward beta-drift correction", and "as a tropical cyclone's circulation deepens, it is steered by winds further up in the atmosphere." The ridge and trough that carry a storm are thousands of kilometres across, so a global grid of 0.25 degrees (28 km, in ECMWF's description of the operational AIFS) sees them whole, and a learned model trained on four decades of such grids learns them well. ECMWF's own verification says so: in the AIFS paper, "AIFS exhibits substantially lower tropical cyclone (TC) position forecast errors than IFS", and the Spring 2026 newsletter repeats it for the operational year: "Tropical cyclone (TC) position errors are reduced substantially in the AIFS compared to the IFS, whereas TC intensity errors are generally larger due to a weak-intensity bias."

How strong it gets is set somewhere else. The HAFS team's 2024 paper on the storm-following nest: "The inner core of a TC contains dynamically important features such as the eye and eyewall with sharp gradients over scales of a few kilometers", and simulating them takes a resolution of "2 km or finer". NOAA's answer was a physics model that moves a grid of about 2 km with the storm. HAFS version 1 went into operations on 27 June 2023 with a "Single convection-allowing, high-resolution (~2 km) storm-following nest", and NOAA's launch release says the nest lets the model "zoom in with a resolution of 1.2 miles on areas of a hurricane that are key to improving wind intensity and rain forecasts." The EMC implementation record shows the HAFS-A nest refined to 1.8 km on 16 July 2024 ("5.4-1.8 km, instead of 6-2 km"). A learned model on a quarter-degree grid cannot resolve gradients a few kilometres across, and its training adds blur. ECMWF's 2026 blog says the AIFS grid "is too coarse to fully resolve the inner core of a TC, and the deterministic training methods further prevent AIFS from skilful TC intensity predictions"; the AIFS paper says the weak storms "might be explained by the on average too low intensity of TCs in ERA5 and IFS analyses, as well as the tendency of AIFS to smooth forecast fields during the forecast", and that the mean squared error objective "leads to more smoothing at longer lead times". The answer is not to give up on the learned model but to correct it where it is weak: in August 2026 ECMWF and the University of Cambridge reported a prototype correction that, "On the 2025 test data", "reduced the AIFS intensity error by roughly a factor of three", taking a global wind-speed bias of "almost –29 knots" to "about –2 knots"; the next step, ECMWF says, is a real-time system. That is the hybrid the season section argues for, built by the model's owners with a university partner and not yet in operations.

![A horizontal scale from 100 metres to 10,000 kilometres with three bands, tornado, inner core and steering flow, the grid spacings of the tools that resolve each, and a card per band saying what it sets, which tool resolves it and what the season showed.](img/two-kinds/wxscales.png)

*A horizontal scale from 100 metres to 10,000 kilometres with three bands, tornado, inner core and steering flow, the grid spacings of the tools that resolve each, and a card per band saying what it sets, which tool resolves it and what the season showed.*

The question the author was asked was whether the same learned models would work on tornadoes. They would not, and NOAA's tools at that scale are different in kind. The Storm Prediction Center's FAQ: tornadoes "tend to be a few hundred yards in diameter, last for minutes", most "last less than 10 minutes", and "Small features, like individual thunderstorms and tornadoes, happen on a scale way too small for nationwide computer models to resolve. This is why humans are, and will remain, important in forecasting." Radar first: dual-polarisation radar "more clearly detects airborne tornado debris (the debris ball), allowing forecasters to confirm when a tornado is on the ground and causing damage". Convection-allowing models at 3 km next: the operational HRRR, built "especially" for "the US severe weather forecasting community", and NSSL's experimental Warn-on-Forecast System, "an ensemble analysis and prediction system running over 900 km x 900 km relocatable forecast domains at 3-km grid spacing" with guidance "at 5-minute intervals for up to 6 hours", demonstrated since 2017. And machine learning, but a different machine learning: NOAA/CIMSS ProbSevere, "a set of four machine-learning models that predict the probabilities of severe hail (≥ 1″ diameter), severe wind gusts (≥ 50 kt), tornadoes, and any of those hazards in any identified convective storm", gradient-boosted decision trees over radar, satellite, lightning and short-range model fields, issuing every two minutes, "widely used by NOAA's National Weather Service (NWS) since 2016", version 3 operational in August 2025. Its builders call it "probabilistic guidance to forecasters" and describe machine-learning tools of its kind as a "force multiplier". The warning itself stays with a person: under NWS Instruction 10-511, "WFO forecasters issue TORs" when "there is radar indication and/or reliable reports of a tornado or developing tornado", and the highest tier "should never be a single forecaster's choice, but rather a team decision".

Right tool, right job is the kit's third rule, and the weather makes it measurable. The scale of the thing you are predicting picks the sensor, the grid and the kind of model; the person on duty stays the same. A quarter-degree learned model for the steering current, a physics nest of about 2 km or a corrected model for the eyewall, radar and trees over radar for the tornado, and a forecaster who signs the warning: four tools, one chain, and a daily score for each.

> A grid resolves only what is many times wider than its spacing.

**Recap: A grid resolves only what is many times wider than its spacing: the steering flow yes, the eyewall no, a tornado never.**

- Track rides the steering flow, thousands of kilometres across, which a quarter-degree grid (28 km for AIFS) sees whole.
- Intensity lives in the eyewall, with sharp gradients over a few kilometres; NOAA's HAFS moves a nest of about 2 km with the storm.
- A prototype correction from ECMWF and Cambridge cut the AIFS intensity error "by roughly a factor of three" on 2025 test data; not yet operational.
- Tornadoes are "way too small for nationwide computer models to resolve": radar, 3 km models, ProbSevere's trees over radar, and a forecaster who issues the warning.

## What a chat assistant predicts

Now the other engine, in its vendor's own words. The vendor's 2023 technical report for its then-newest model describes it as "pre-trained to predict the next token in a document". The report also says the model "does not learn from its experience" after its training data ends, that it "can also be confidently wrong in its predictions", and that "the post-training hurts calibration significantly". In weather, calibration is the product.

The vendor's 2025 paper on hallucination explains the incentive: models "hallucinate because the training and evaluation procedures reward guessing over acknowledging uncertainty", and under binary grading "IDK-type responses are maximally penalized". The one fetched study that asked the model to forecast rainfall on its own found it "often reverting to historical averages": climatology dressed as a forecast.

![Three paths side by side from the same question, model alone, web search, tool call, each ending in a box that says where the number came from and how far to trust it.](img/two-kinds/askbot.png)

*Three paths side by side from the same question, model alone, web search, tool call, each ending in a box that says where the number came from and how far to trust it.*

So a chat assistant's answer to "will it rain tomorrow" comes from one of three places. The model alone, which continues text about weather. A search: a second vendor's web-search tool documents the example prompt "What's the weather in NYC?" and relays a published page with citations. Or a tool call: both vendors' docs use a weather lookup as the example and say the model only emits a structured call; the assistant's vendor writes that "the API will not actually execute any function calls", the second vendor that "your code runs the lookup".

In the second and third paths the forecast is a real forecast model's output passing through the assistant. But the relay can fail. The model "might guess values you didn't supply", such as a location it was never given, and grading "still rewards guessing whenever search fails to yield a confident answer". A replay of 117 frozen cases built from real NWS alerts found that an assistant with no alert feed gave implicit false reassurance in 37.7 percent (26 of 69) of alert cases; a disclosure instruction did not help, real alerts did. The answer is wiring, not prompting.

> The answer is wiring, not prompting.

**Recap: A chat assistant predicts the next token; a real forecast reaches you only through a search or a tool call.**

- The vendor's own report: "pre-trained to predict the next token", "can also be confidently wrong", and post-training "hurts calibration significantly".
- Training rewards "guessing over acknowledging uncertainty"; a model asked to forecast rainfall on its own reverted to historical averages.
- Three paths: the model alone, a web search that relays a page, or a tool call that the assistant's own code must execute.
- In a replay of 117 frozen cases, an assistant with no alert feed gave implicit false reassurance in 37.7% (26 of 69) of alert cases; a disclosure instruction did not help, real alerts did. The answer is wiring, not prompting.

## Two kinds of AI, the kit's framing

The kit's AI-in-plain-English slide already uses the weather forecast as its analogy for predictive AI: "there is a 70% chance", not a guarantee. This talk extends it. Predictive AI gives a number, data to information: a forecast model turns an analysis into fields and probabilities. Generative AI gives language, information to knowledge: a language model turns context into fluent text, useful for explaining, drafting and routing, and "still capable of being wrong", as the kit's card says.

They fail differently. A forecast model fails measurably: wrong intensity, wrong timing, caught by verification the next day and recorded in a public score. A language model fails plausibly: the sentence carries no sign of its own error. So they are governed differently. The forecast model is governed by skill scores and WMO-standard verification. The language model is governed by grounding, citation, quotas and an audit trail of what it was shown. The strongest workflows chain them. NOAA's HGEFS already chains two forecast engines, "one physics-based, one AI-based"; the next chain runs forecast model to language model to forecaster, and never in reverse.

![A two-column comparison, forecast model against chat assistant, on seven rows: what it predicts, what it is trained on, what it starts from, what it outputs, how it expresses uncertainty, how it is scored and how it fails.](img/two-kinds/twoengines.png)

*A two-column comparison, forecast model against chat assistant, on seven rows: what it predicts, what it is trained on, what it starts from, what it outputs, how it expresses uncertainty, how it is scored and how it fails.*

> Predictive gives a number. Generative gives language. They fail differently, so they are governed differently.

**Recap: Predictive gives a number, generative gives language; they fail differently, so govern them differently.**

- A forecast model turns an analysis into fields and probabilities: "there is a 70% chance", data to information.
- A language model turns context into fluent text for explaining, drafting and routing, and is "still capable of being wrong".
- The forecast model is governed by skill scores and WMO-standard verification; the language model by grounding, citation, quotas and an audit trail of what it was shown.
- Chain them in one direction only: forecast model to language model to forecaster, never in reverse.

## The right tool at the right time

Put the ladder's owners in a row. On the data rung sit the instruments and the observing network. On the information rung sits the forecast model, physics or learned; the National Hurricane Center values both because "their forecasts have different types of errors, which can be very valuable to forecasters". On the knowledge rung sits the language model, grounded on the forecast fields and the forecast discussion, explaining why the models disagree, summarising for a briefing, routing a question to the right tool. On the judgement rung sits the forecaster. Asked whether AI will replace the human hurricane forecaster, the NHC's science operations officer says the answer is "a resounding 'no'" and that "now more than ever, we need trusted experts in the loop".

The failure mode is letting the knowledge rung invent the information rung. A 2026 benchmark built on NWS forecast discussions found that language models "hallucinate numerical values when generating high-stakes meteorological text". The forecast must come from the forecast model; the sentence must cite it; the person must sign.

![The four-rung ladder, data, information, knowledge, judgement, with a weather example on each rung and its owner beside it: observing networks, forecast models, the language model, the forecaster.](img/two-kinds/wxladder.png)

*The four-rung ladder, data, information, knowledge, judgement, with a weather example on each rung and its owner beside it: observing networks, forecast models, the language model, the forecaster.*

> The language model explains and routes. The forecast model forecasts. The forecaster decides.

**Recap: The language model explains and routes, the forecast model forecasts, the forecaster decides.**

- Data rung: the instruments and the observing network. Information rung: the forecast model, physics or learned; NHC values both because their errors differ.
- Knowledge rung: a language model grounded on the forecast fields and the forecast discussion, explaining why models disagree, summarising, routing.
- Judgement rung: the forecaster. Asked whether AI will replace the human hurricane forecaster, the NHC's science operations officer says the answer is "a resounding 'no'".
- The failure mode is the knowledge rung inventing the information rung: a 2026 benchmark on NWS forecast discussions found language models "hallucinate numerical values" in high-stakes meteorological text. The forecast comes from the forecast model; the sentence cites it; the person signs.

## One platform: Models-as-a-Service on OpenShift AI

This is the pattern Red Hat sells into agencies today; its support status can be stated exactly. "Models-as-a-Service (MaaS) is now Generally Available in Red Hat OpenShift AI 3.4. Previously introduced as a Technology Preview feature in version 3.3." Red Hat's life cycle data puts 3.4 GA on 14 May 2026 and 3.5 GA on 27 August 2026, in Full Support until 29 March 2027; 3.4 is already end of life, so 3.5 is the release to deploy.

The 3.5 release notes draw the line the talk needs. "Predictive workloads are not affected by this wording and continue to use InferenceService with ServingRuntime deployments" (known issue RHOAIENG-85220, on a misleading UI label), where an ONNX weather model lands on MLServer, OpenVINO or Triton under KServe, with a new GPU runtime, "mlserver-onnx-gpu". For generative workloads "the recommended approach is to use LLMInferenceService, which provides additional capabilities and enables models to transition to the Models-as-a-Service (MaaS) infrastructure". Underneath, Distributed Inference with llm-d uses "the Envoy proxy" for routing and vLLM for inference; Red Hat AI Inference 3.5.0 "packages the upstream vLLM v0.24.0"; llm-d is a CNCF sandbox project under Apache 2.0.

The gateway is the Kubernetes Gateway API with Red Hat Connectivity Link (Kuadrant). "Authorino and Limitador" authenticate and rate-limit; "Both a MaaSSubscription and a MaaSAuthPolicy are required for each model", a 429 when the quota is missing and a 403 when the access policy is. Users "must use an API key to access models". Metering is stated honestly: "the observability dashboard is designed for showback reporting, not as a billing-grade metering system". In 3.5 external OIDC is GA; the vLLM runtime on MaaS, the dashboard and routing to external providers are Technology Preview; external metering via BBR plugins is Developer Preview. Promise what is GA.

![Eight stacked layers from identity at the top to the boundary at the bottom, each naming the Red Hat or upstream component and what it does, with the generative path under the MaaS gateway and the predictive KServe path beside it, outside the token gateway.](img/two-kinds/maas.png)

*Eight stacked layers from identity at the top to the boundary at the bottom, each naming the Red Hat or upstream component and what it does, with the generative path under the MaaS gateway and the predictive KServe path beside it, outside the token gateway.*

> A forecast model on KServe and a language model behind the MaaS gateway, on one cluster.

**Recap: A forecast model on KServe and a language model behind the MaaS gateway, on one cluster. Promise what is GA.**

- Models-as-a-Service is Generally Available in OpenShift AI 3.4; 3.5 (GA 27 August 2026, Full Support until 29 March 2027) is the release to deploy.
- Predictive workloads keep InferenceService with ServingRuntime (ONNX on MLServer, OpenVINO or Triton); generative workloads use LLMInferenceService behind MaaS.
- The gateway is the Gateway API with Connectivity Link: Authorino and Limitador, a MaaSSubscription and a MaaSAuthPolicy per model, API keys, 429 without a quota and 403 without access.
- The observability dashboard is for showback, not billing-grade metering, and in 3.5 it, the vLLM runtime on MaaS and routing to external providers are all Technology Preview.

## Inside the boundary

Everything the two operational agency pipelines need is open: the data, the AIFS weights, NOAA's products. ECMWF's real-time open data "may be redistributed and used commercially, subject to appropriate attribution" under CC BY 4.0. NOAA Open Data Dissemination "provides public access to NOAA's open data on commercial cloud platforms" at "no net cost to the taxpayer". The operational weights are open: AIFS Single under CC BY 4.0 on a public model hub (Hugging Face), the Anemoi training framework under Apache 2.0, NOAA's GraphCast-based products under CC0.

The platform's job is to run them where the data lives and record who called what. OpenShift AI 3.5 documents a disconnected install, mirroring images to a private registry with the oc-mirror plugin v2, and a 3.5 fix for the MaaS dashboard "when the cluster was disconnected" shows MaaS is tested there.

Be exact about authorization. Red Hat OpenShift Service on AWS in AWS GovCloud holds a FedRAMP High authorization, announced on 18 January 2024 alongside Red Hat Insights, with hosted control planes added as "an incremental addition" on 17 December 2025. Red Hat's blog says OpenShift AI integrates "controls that align with multiple compliance frameworks"; no Red Hat page claims an authorization for OpenShift AI itself, and whether it sits in an agency's ATO scope is the agency's question. One sourced tie-in: ECMWF's Bologna supercomputer, 7,680 compute nodes, runs "Red Hat Enterprise Linux" with Slurm.

> Bring the model to the mission, not the mission data to somebody else's model.

**Recap: Bring the model to the mission: the data, the weights and the products are open, and the platform installs disconnected.**

- ECMWF's open data is CC BY 4.0 and may be used commercially; NOAA Open Data Dissemination puts NOAA's data on commercial clouds at no net cost to the taxpayer.
- The operational weights are open: AIFS Single under CC BY 4.0, the Anemoi framework under Apache 2.0, NOAA's GraphCast-based products under CC0.
- OpenShift AI 3.5 documents a disconnected install with the oc-mirror plugin v2, and a MaaS dashboard fix for disconnected clusters shows MaaS is tested there.
- Be exact: OpenShift Service on AWS in GovCloud holds FedRAMP High; no Red Hat page claims an authorization for OpenShift AI itself, and ATO scope is the agency's question.

## Why it matters, and every agency's own weather

Four lessons. Verification culture: ECMWF names two headline scores, the lead time at which 500 hPa anomaly correlation "reaches 80%" and at which ensemble CRPSS for 850 hPa temperature "reaches 25%", publishes "a detailed report on the performance of our forecasts every year", and compares itself with other centres under WMO procedures. Sovereignty: the whole chain can be open and self-hosted. Cost: according to the contractor, NOAA's operational supercomputing is "a 10-year, $505 million contract" on machines of "12.1 petaflops" each; the learned model finishes in minutes on one GPU. Judgement: a team decision, trusted experts in the loop.

The stakes are real. The NWS enterprise analysis estimates that "between three-to-six percent of variability in US GDP can be attributed to weather", up to 1,344 billion dollars a year on 2011 to 2014 figures; flag the vintage. NOAA's AI policy, NAO 216-128, effective 16 April 2026, requires "scientific integrity", safeguards for "data provenance" and "continuous monitoring and auditing", which are platform functions.

Every agency has its own weather. Returns, claims, tickets and logs are the observations. A predictive model that scores a case or forecasts a load is the forecast model; hold it to the weather standard, initialised from your data, scored against your outcomes, its skill published. The language model explains the score, drafts the letter, routes the case and cites the guidance, grounded on your records behind your gateway. The examiner, the adjudicator and the on-call engineer are the forecaster, and the kit's rule stands: a score is not a determination, a person decides.

![The kit's data-to-judgement pyramid beside its three rules: solve a problem someone has, keep judgement human, right tool at the right time.](img/two-kinds/pyramid.png)

*The kit's data-to-judgement pyramid beside its three rules: solve a problem someone has, keep judgement human, right tool at the right time.*

> Ask of any AI system in your agency: where is its daily score against reality?

**Recap: Ask of any AI system in your agency: where is its daily score against reality?**

- Four lessons from the weather: a verification culture, sovereignty (the whole chain can be open and self-hosted), cost (minutes on one GPU beside a 10-year, $505 million supercomputing contract, according to the contractor), judgement (a team decision).
- The stakes: three to six percent of US GDP variability attributed to weather, on 2011 to 2014 figures; flag the vintage. NAO 216-128 requires data provenance and continuous monitoring and auditing.
- Every agency's returns, claims, tickets and logs are its observations; a model that scores a case or forecasts a load is its forecast model, held to the weather standard: initialised from your data, scored against your outcomes, skill published.
- The language model explains the score, drafts, routes and cites, grounded on your records behind your gateway; the examiner, the adjudicator and the on-call engineer decide. The kit's rule: a score is not a determination.

## The other FinLEJ accounts: the same two scales

The kit was written for tax administration, and the weather lesson lands there first. The steering current is the slow, broad, well-sampled signal: filing-season volume, notice response rates, call demand, the load on the estate. Lab 03 serves the tuned language model as a per-case classifier through an April load rehearsal, the capacity side of that current, and Lab 08's tabular scorer, trained on 180 days of estate features with its AUC published, says which systems will fail next; the scorer is the predictive model, and the weather standard applies to it: initialised from your data, scored against your outcomes, skill published. The tornado is the small, fast, rare event: a new refund scheme this week, one taxpayer's unusual return, or Lab 07's incident at 14:20 on a Tuesday, where four log lines and a tripled p99 were the only warning. No seasonal model forecast that. The engineer noticed it and asked; retrieval over logs, runbooks and change records proposed a probable cause in the lab's eleven seconds, with citations to check before acting. Lab 07 is the on-call desk that answers in seconds with its sources; the kit's nearest thing to ProbSevere, a detector that watches the stream and hands a person something to confirm, is Lab 05's rulebook on the alert stream and Lab 08's OutageRiskHigh event behind its human gate.

Read FinLEJ as finance, law enforcement and justice (the author's reading; the segment name is not publicly documented, so confirm it with the account team) and the pattern repeats. Finance: typologies across millions of reports and the seasonal flow of payments are forecastable; one network of accounts moving money in days is the tornado, caught by a detector on the stream and decided by an analyst or compliance officer who files, or does not. Law enforcement: demand for resources by season and place is a steering current; a tip, a threat or an incident under way is not, and a score is not probable cause. Courts: docket volumes, backlog and scheduling can be forecast; the facts of one case cannot, and no model decides liberty. In every row the right-hand column is the same: a named person, with the detector's output as guidance and the record saying what the decision rested on.

What the platform must do follows. Both kinds of model on one cluster, as the platform section shows: the forecast-scale model on KServe, the language model metered behind the gateway, and the detector's alerts flowing to the person on duty rather than to an automated action. NOAA's AI policy, NAO 216-128, effective 16 April 2026, writes the requirement down for NOAA's own AI use: a risk management framework for high-risk use cases "safeguarding the operational integrity, safety, security and data provenance of these systems and their training data", and, for every office and program using AI, "mechanisms for continuous monitoring and auditing to assess performance and accuracy". The kit's labs already carry those functions: the registry and signing in Lab 06, the audit trail in Lab 05, the review step in Lab 08. The one thing the weather adds is the discipline of the daily score: for the steering-current model, a published skill against outcomes; for the detector, a hit rate and a false-alarm rate the person on duty can see. Ask of any account's AI: at what scale does this thing live, and which tool can see it?

![A table of accounts with, for each, the large slow well-sampled signal a predictive model forecasts, the small fast rare event that needs a detector and a person, and who decides.](img/two-kinds/wxaccounts.png)

*A table of accounts with, for each, the large slow well-sampled signal a predictive model forecasts, the small fast rare event that needs a detector and a person, and who decides.*

> Every mission has a steering current and a tornado.

**Recap: Every mission has a steering current a predictive model can forecast, and a tornado that needs a detector and a person.**

- Tax: filing-season volume and call demand are the current. Lab 03 rehearses capacity for the April peak; Lab 08's tabular scorer, 180 days of features with its AUC published, says which systems fail next.
- The tornado: a new refund scheme, one unusual return, Lab 07's incident at 14:20. Retrieval proposes a probable cause with citations; Lab 05's rulebook and Lab 08's alert event are the unprompted detectors, each behind a person.
- Finance, law enforcement and justice (the author's reading of FinLEJ; confirm with the account team): typologies, seasonal demand and dockets are forecastable; one network, one tip, one case are not, and no model decides liberty.
- The platform: both kinds of model on one cluster, alerts to the person on duty, NAO 216-128's provenance and monitoring, and a daily score for the model and the detector alike.

## How this was made, and where to check it

This note was made the way the kit was made. Research agents fetched primary pages through an allow-listed proxy and recorded every host that refused. Independent checkers tried to refute each load-bearing claim against the page itself, and two were corrected: the FedRAMP framing, because Red Hat Insights holds the same authorization, and the statement that all three NOAA models are GraphCast-based, because HGEFS is half GEFSv12. The author re-fetched every page quoted here, kept what survived and moved the rest to the verify list. The scale and other-accounts sections were added on 8 December 2026 the same way: each quote fetched, re-fetched by a second agent and compared byte for byte, and anything the page did not support moved to the verify list.

The blocked hosts are named there: the journal versions of the model papers, the consumer assistant's own help and platform pages, DoD and FAA weather pages. The kit's methods pages describe the same approach for the IRS deck: the briefing at /how-it-was-built.html, the longer talk, the essay and the adapting guide, published at nommsweymx.github.io/redhat-ai-tax-labs/. The standing rules held: no model names for the language model, public and open sources only, a verify list on every page, judgement human.

> Refuted items never reached a slide.

**Recap: Every quoted page fetched, each load-bearing claim attacked by independent checkers, and whatever did not survive moved to the verify list.**

- Research agents fetched primary pages through an allow-listed proxy and recorded every host that refused.
- Independent checkers tried to refute each load-bearing claim; two were corrected, the FedRAMP framing and the claim that all three NOAA models are GraphCast-based.
- The scale and other-accounts sections followed the same method on 8 December 2026: every quote re-fetched by a second agent and compared byte for byte.
- The standing rules held: no model names for the language model, public and open sources only, a verify list on every page, judgement human.

## Takeaways

1. **The question everyone asks.** Weather is the cleanest test of predictive against generative AI, because tomorrow checks the answer.
2. **What a forecast actually is.** A forecast is the last link of a documented chain, and the warning is a human act by instruction.
3. **What the forecast AI models choose and use.** The learned models take the model step: an analysis in, gridded fields out, no language anywhere.
4. **The 2026 season, replayed.** The AI models won on where the storm went and lost on how strong it got.
5. **A matter of scale: why the learned models win on where and lose on how strong.** A grid resolves only what is many times wider than its spacing: the steering flow yes, the eyewall no, a tornado never.
6. **What a chat assistant predicts.** A chat assistant predicts the next token; a real forecast reaches you only through a search or a tool call.
7. **Two kinds of AI, the kit's framing.** Predictive gives a number, generative gives language; they fail differently, so govern them differently.
8. **The right tool at the right time.** The language model explains and routes, the forecast model forecasts, the forecaster decides.
9. **One platform: Models-as-a-Service on OpenShift AI.** A forecast model on KServe and a language model behind the MaaS gateway, on one cluster. Promise what is GA.
10. **Inside the boundary.** Bring the model to the mission: the data, the weights and the products are open, and the platform installs disconnected.
11. **Why it matters, and every agency's own weather.** Ask of any AI system in your agency: where is its daily score against reality?
12. **The other FinLEJ accounts: the same two scales.** Every mission has a steering current a predictive model can forecast, and a tornado that needs a detector and a person.
13. **How this was made, and where to check it.** Every quoted page fetched, each load-bearing claim attacked by independent checkers, and whatever did not survive moved to the verify list.

**Four questions to take into any room**

1. At what scale does the thing you are predicting live? Days and millions of records, or minutes and one case?
2. Which sensor sees it at that scale, and how often does it update?
3. Where is its daily score against what actually happened?
4. Who signs, and what does the record say the signature rested on?

## Verify before quoting

- GraphCast journal figure: Science reportedly says 89.3% of 2760 targets; the arXiv version fetched says 90% of 1380. science.org blocked.
- GenCast journal figure: Nature reportedly says 97.2%; arXiv says 97.4% of 1320 targets. GenCast's training span (reportedly 40 years of ERA5) is not on the abstract page fetched. nature.com blocked.
- Pangu-Weather: Nature reportedly says 39 years and 10,000 times faster; the arXiv abstract fetched says 43 years. nature.com blocked.
- AIFS ENS: confirmed to run four times daily with CC BY 4.0 weights and CRPS training; the 1 July 2025 operational start, 51 members, 'up to 20% better' and '10 times faster, 1,000 times less energy' ensemble claims are from ECMWF pages not fetched.
- GraphCast and GenCast weights licence: current README says code Apache 2.0 and 'all other materials' CC BY 4.0; ECMWF's ai-models plugin and the pre-2026 README say CC BY-NC-SA 4.0. Check the licence file next to each weights file.
- FourCastNet: original repository code is BSD 3-Clause (LICENSE file re-read 7 December 2026) and its README carries no weights licence; the NVIDIA checkpoint on the public model hub is Apache 2.0. Confirm which artefact an agency would use.
- Whether NOAA publishes the fine-tuned AIGFS weights (not only CC0 products) is unconfirmed; NCEP office notes 521 and 522 were refused by the proxy.
- NHC Q&A page date: HTML metadata says June 24th 2026; the URL slug 261102 suggests November 2026. Confirm before citing a date. The quotes are from one named officer, not a directive.
- The consumer assistant's search help article (help.openai.com) and its vendor's platform function-calling guide (platform.openai.com) were not fetched; the vendor's public cookbook notebook and a second vendor's docs carry the tool-calling point.
- The consumer assistant's current model and its knowledge cutoff were not fetched; the 2023 report's September 2021 cutoff applies to that year's model only.
- False-reassurance study (arXiv 2611.05290): single-author preprint, 3 Nov 2026, 117 cases, one rater, one vendor's pipeline.
- Rainfall study (arXiv 2411.13724): preprint, 20 Nov 2024; baseline is an LSTM and 30-year averages, not an operational forecast model.
- AFDBench (arXiv 2608.24954): preprint, 25 Aug 2026; inputs are a proprietary weather model's forecasts, so it measures text fidelity, not forecast skill.
- Air Force 557th Weather Wing synthetic radar and FAA machine-learning confidence metrics: hosts blocked (403); leads only, not citations.
- The 505 million dollar WCOSS2 figure is from the contractor's (GDIT) release; NOAA's page confirms the February 2020 award but not the value. Say 'according to GDIT'.
- NWS economic figures (3 to 6 percent of GDP variability, up to 1,344 billion dollars) are from a June 2017 report using 2011 to 2014 GDP; check for a newer valuation.
- Aardvark Weather: the Nature version (s41586-025-08897-0) was not fetched; the arXiv v3 preprint is quoted.
- OpenShift AI 3.0 and 3.1 release notes are no longer published; the exact 3.0 wording introducing MaaS as Developer Preview is unverified (3.2 notes and the 25 Nov 2025 developers.redhat.com article carry it).
- llm-d v1.0 release year rests on the README's [2026-10] tag; GitHub release pages show day and month only.
- No Red Hat page claims a FedRAMP authorization for OpenShift AI itself; the authorization is for Red Hat OpenShift Service on AWS in AWS GovCloud (and Red Hat Insights). Whether OpenShift AI is in an agency ATO scope is an agency question. The FedRAMP marketplace listing was not fetched.
- Red Hat 'Supported Configurations for 3.x' knowledgebase article not fetched; runtime names come from the 3.5 guides. Triton is tested-and-verified, not directly supported by Red Hat.
- In OpenShift AI 3.5: vLLM runtime on MaaS, the observability dashboard and routing to external model providers are Technology Preview; external metering via BBR plugins is Developer Preview. Do not present as supported.
- ECMWF supercomputer page: the table lists Red Hat Enterprise Linux and Slurm; older prose on the page mentions RHEL 7, which may be dated. Quote the table line, not a version.
- NODD data volume totals (24 PB, 40 PB) seen only in search snippets; unverified and not used.
- The agency analogies on slide 15 (returns, claims, logs as 'weather') are the author's framing in the kit's terms, not sourced claims.
- The kit's methods pages, deck wording ('there is a 70% chance', 'still capable of being wrong', 'a score is not a determination') and README were read from the local repository checkout at /home/user/redhat-ai-tax-labs on 2026-12-07, not fetched from the published site; the published URL is cited as the place to check.
- Hugging Face model cards (AIFS Single, AIFS ENS, FourCastNet 1 and 3, FastNet) were read as raw README files; the model page URLs cited on the slides are the canonical location of the same text.
- Red Hat's MaaS overview lists 'Extending beyond text-based models to include predictive analytics' as a direction; no 3.5 page puts a predictive KServe model behind the MaaS gateway, so do not say the forecast model is metered by MaaS.
- The 3.5 release notes sentence on predictive workloads ('continue to use InferenceService with ServingRuntime deployments') is from known issue RHOAIENG-85220, a clarification of a misleading 'Legacy deployment' UI label, not a feature section.
- The steering-flow quotes come from arXiv preprints (2605.29248, 2302.09455) read on 8 December 2026; the NOAA AOML Hurricane Research Division FAQ (G5), the usual NOAA reference for this point, returned 403 to automated fetches and was not read, so its wording is unverified.
- The scale bands on the graphic (steering flow thousands of km, inner core tens of km, tornado hundreds of metres) are the author's framing of standard meteorology; only the quoted sizes are sourced.
- '25 km' is a rounding of the AI models' 0.25 degree grids: the AIGFS service change notice says '0.25 degree lat-lon grid', ECMWF's 25 February 2025 operational announcement gives AIFS 'a grid spacing of currently 28 km', and its 2024 AIFS paper puts the native N320 grid at 'approximately 31 km'. Say 'a quarter-degree grid' when the figure matters.
- HAFS nest spacing: about 2 km is the June 2023 HAFSv1 figure (Service Change Notice 23-60 writes '~2 km'); the EMC implementation page records the HAFS-A nest at 1.8 km since 16 July 2024 (HAFSv2), so the 2026 HAFS-A forecasts scored here come from a 1.8 km nest.
- The factor-of-three intensity correction is a prototype post-processing step tested on 2025 storms, developed by ECMWF with the University of Cambridge; ECMWF's page says the next step is a real-time system. Do not present it as operational.
- Tornado-warning lead-time statistics (an average in minutes, a year) were not fetched; the detection-based warning paradigm is sourced, the figure is not.
- ProbSevere's two-minute cadence is the product's output frequency (the v3 file description: 'Frequency: 2 minutes'); its inputs update at their own rates, hourly for the HRRR fields.
- The Warn-on-Forecast page carries no visible date; its timeline runs to September 2026 and it describes the system as experimental. The SPC tornado FAQ header reads last modified 1 August 2026.
- FinLEJ is read as finance, law enforcement and justice; the segment name is not publicly documented. The account rows are the author's framing in the kit's terms, not sourced claims about any agency's practice.
- The 14:20 incident, change record CR-9012, the eleven seconds, and Lab 08's 180-day training window and AUC are the kit's simulated lab output: representative figures, not measurements.

## Pages read while writing

- https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ai-forecasts-become-operational
- https://huggingface.co/ecmwf/aifs-single-1.0/raw/main/README.md
- https://huggingface.co/ecmwf/aifs-ens-1.0/raw/main/README.md
- https://arxiv.org/html/2509.18994
- https://arxiv.org/abs/2509.18994
- https://arxiv.org/abs/2406.01465
- https://www.ecmwf.int/en/about/media-centre/focus/2025/fact-sheet-earth-system-data-assimilation
- https://www.ecmwf.int/en/forecasts/quality-our-forecasts
- https://www.ecmwf.int/en/forecasts/documentation-and-support/medium-range-forecasts
- https://www.ecmwf.int/en/forecasts/datasets/open-data
- https://www.ecmwf.int/en/computing/our-facilities/supercomputer-facility
- https://www.ecmwf.int/en/about/media-centre/focus/2022/global-numerical-modelling-heart-ecmwfs-forecasts
- https://www.ecmwf.int/en/about/media-centre/focus/2017/fact-sheet-ensemble-weather-forecasting
- https://www.weather.gov/media/directives/010_pdfs/pd01005011curr.pdf
- https://www.weather.gov/about/forecast-process
- https://www.weather.gov/upperair/factsheet
- https://www.weather.gov/news/261102-AI-Hurricane-Forecasting
- https://www.weather.gov/media/notification/pdf_2025/scn25-89_AIGFS_AIGEFS_and_HGEFS.pdf
- https://www.weather.gov/media/notification/pdf_2026/scn26-24NBM_V5(1).0_aaa.pdf
- https://www.weather.gov/about/warnings-issuance-process
- https://www.noaa.gov/news-release/noaa-deploys-new-generation-of-ai-driven-global-weather-models
- https://www.nco.ncep.noaa.gov/pmb/changes/
- https://www.emc.ncep.noaa.gov/emc/pages/numerical_forecast_systems/gfs.php
- https://www.emc.ncep.noaa.gov/emc/pages/ncep-numerical-forecast-systems.php
- https://vlab.noaa.gov/web/mdl/nbm
- https://registry.opendata.aws/noaa-nws-graphcastgfs-pds/
- https://www.noaa.gov/information-technology/open-data-dissemination
- https://www.noaa.gov/nao-216-128-artificial-intelligence-in-noaa
- https://www.noaa.gov/news-release/us-supercomputers-for-weather-and-climate-forecasts-get-major-bump
- https://www.gdit.com/about-gdit/press-releases/noaa-awards-general-dynamics-high-performance-computing-contract/
- https://wmo.int/media/news-from-members/noaa-deploys-new-generation-of-ai-driven-global-weather-models
- https://arxiv.org/abs/2303.08774
- https://arxiv.org/pdf/2303.08774
- https://arxiv.org/abs/2509.04664
- https://arxiv.org/html/2509.04664v1
- https://arxiv.org/abs/2611.05290
- https://arxiv.org/abs/2411.13724
- https://arxiv.org/abs/2608.24954
- https://arxiv.org/abs/2412.15687
- https://arxiv.org/abs/2404.00411
- https://arxiv.org/abs/2212.12794
- https://arxiv.org/abs/2312.15796
- https://arxiv.org/abs/2211.02556
- https://arxiv.org/abs/2405.13063
- https://arxiv.org/abs/2509.17658
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
- https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/How_to_call_functions_with_chat_models.ipynb
- https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.4/html-single/release_notes/index
- https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.5/html-single/release_notes/index
- https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.5/html-single/govern_llm_access_with_models-as-a-service/index
- https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.5/html-single/deploy_models_using_distributed_inference_with_llm-d/index
- https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.5/html-single/deploying_models/index
- https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.5/html-single/configuring_your_model-serving_platform/index
- https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/3.5/html-single/installing_and_uninstalling_openshift_ai_self-managed_in_a_disconnected_environment/index
- https://docs.redhat.com/en/documentation/red_hat_ai_inference/3.5/html-single/release_notes/index
- https://access.redhat.com/product-life-cycles/api/v1/products?name=Red%20Hat%20OpenShift%20AI%20Self-Managed
- https://www.redhat.com/en/about/press-releases/red-hat-openshift-service-aws-hosted-control-planes-aws-govcloud-achieves-fedramp-high-authorization
- https://www.redhat.com/en/about/press-releases/red-hat-openshift-service-aws-govcloud-and-red-hat-insights-achieve-fedrampr-high-authorization
- https://www.redhat.com/en/blog/how-red-hat-openshift-ai-simplifies-trust-and-compliance
- https://www.redhat.com/en/resources/models-as-a-service-overview
- https://developers.redhat.com/articles/2025/11/25/introducing-models-service-openshift-ai
- https://raw.githubusercontent.com/llm-d/llm-d/main/README.md
- https://raw.githubusercontent.com/google-deepmind/graphcast/main/README.md
- https://raw.githubusercontent.com/198808xc/Pangu-Weather/main/README.md
- https://raw.githubusercontent.com/NVlabs/FourCastNet/master/README.md
- https://raw.githubusercontent.com/NVlabs/FourCastNet/master/LICENSE
- https://huggingface.co/nvidia/fourcastnet1/raw/main/README.md
- https://huggingface.co/nvidia/fourcastnet3/raw/main/README.md
- https://raw.githubusercontent.com/microsoft/aurora/main/README.md
- https://raw.githubusercontent.com/microsoft/aurora/main/LICENSE.txt
- https://www.microsoft.com/en-us/research/project/aurora-forecasting/
- https://huggingface.co/MetOffice/FastNet-global/raw/main/README.md
- https://raw.githubusercontent.com/ecmwf-lab/ai-models/main/README.md
- https://raw.githubusercontent.com/ecmwf/anemoi-core/main/README.md
- https://raw.githubusercontent.com/ecmwf/ecmwf-opendata/main/README.md
- https://www.weather.gov/media/about/Final_NWS%20Enterprise%20Analysis%20Report_June%202017.pdf
- https://arxiv.org/abs/2605.29248
- https://arxiv.org/abs/2302.09455
- https://www.ecmwf.int/en/newsletter/187/news/forecast-performance-2025
- https://www.ecmwf.int/en/about/media-centre/aifs-blog/2026/ai-tropical-cyclone-forecasts
- https://www.frontiersin.org/journals/earth-science/articles/10.3389/feart.2024.1419233/full
- https://www.weather.gov/media/notification/pdf_2023_24/scn23-60_ncep_hurricane_models.pdf
- https://www.noaa.gov/news-release/noaa-launches-new-hurricane-forecast-model-as-atlantic-season-starts-strong
- https://www.spc.noaa.gov/faq/tornado/
- https://www.noaa.gov/jetstream/doppler/how-radar-works
- https://vlab.noaa.gov/web/osti-modeling/warn-on-forecast-system
- https://www.emc.ncep.noaa.gov/emc/pages/numerical_forecast_systems/hrrr.php
- https://cimss.ssec.wisc.edu/probsevere/ps/
- https://repository.library.noaa.gov/view/noaa/67694
- https://cimss.ssec.wisc.edu/probsevere/wp-content/uploads/sites/29/2025/11/ProbSevere_v3_FileDescription.docx.pdf
- https://www.emc.ncep.noaa.gov/hurricane/HFSA/about.php?branch=impl
