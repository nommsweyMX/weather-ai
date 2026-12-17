# Comfort follows the weather: a weather-aware thermostat

An IoT demo of a thermostat that sets itself from how the weather **feels**,
not from the outdoor thermometer. Hot and dry lets the house run warmer; hot
and sticky needs the air dried, not blasted colder. Then the same engine is
handed to an AI agent as MCP tools on Red Hat AI 3.6, with the agent kept on a
short leash.

**Live:** https://nommsweymx.github.io/weather-ai/comfort-index/ · **Offline:** open `index.html` for the presenter demo. It runs from a laptop with no
network: four simulated summer days (Houston, Phoenix, Puerto Vallarta,
Atlanta), a station-outage switch, the day-ahead schedule, the payloads sent
to the thermostat, and a replay of an agent using the tools.

## The thesis: data is the strategy

The model is interchangeable; the data it can reach and trust is what makes it
useful. Here that is a station on your roof, a fallback when it goes quiet, a
forecast grid and a measured indoor dew point, and every answer carries its
source trail. The demo then shows the three things that turn an agent from a
toy into an enterprise asset: data first, standard plugs (MCP for tools, a
reusable Skill for the procedure) and safe execution (sandbox, gateway,
guardrail in code). It is the same path Linux and containers took: an open
standard spreads, then a platform (RHEL, then OpenShift, now Red Hat AI on
OpenShift) makes it safe at scale. Open agent frameworks such as OpenClaw,
whose foundation Red Hat sponsors, can be the agent in the replay.

## Why it matters, and scaling it out

The page also covers what the demo prevents (heat stress, damp and mould, wasted
energy, peak-hour strain, blind spots from dead stations, a runaway agent),
why a Red Hat platform rather than a hosted model API alone (runs disconnected
and in-country, any model including Claude or GPT through MaaS, gateway and
sandbox around the tools), and how it scales up and out: a few thousand
stations across Jalisco, Nayarit and Colima feeding one OpenShift cluster, used
for just-in-time inventory, grid load and demand response, initialising
mesoscale models, hurricane landfall and heat-health. Those are illustrative
planning scenarios, not a deployed network. The Weather, Water & Climate AI
logo is in `assets/logo/`.

## The science behind it (2023 to 2026)

The `#fusion` section on the page summarises how AI and physics are fusing in
four domains, with a scorecard tying each one to Jalisco, Nayarit and Colima:
weather (GraphCast to WeatherNext 3, PARDIG and SatWeave, and a 2026 WRF
comparison), climate (NeuralGCM, NeuralGCM+), space weather (EarlyDetect) and
flooding (Flood Hub, Groundsource). Every figure links to its source.

## The data chain

| Step | Source | Why |
|---|---|---|
| 1 | Your personal weather station: **Ambient Weather** (`rt.ambientweather.net/v1/devices`) or **Davis WeatherLink v2** (`api.weatherlink.com/v2/current/{station}`) | It's on your roof. If the console has an indoor sensor, the engine uses the measured indoor dew point instead of estimating it |
| 2 | **Open-Meteo**, nearest grid point | Used when the station is down or more than 15 minutes stale |
| 3 | **NWS NDFD** grid (`api.weather.gov/points` then `forecastGridData`), hourly temperature and humidity | Builds tomorrow's schedule. NDFD covers only the US, so elsewhere (Mexico included) the forecast comes from Open-Meteo hourly |
| 4 | Comfort engine | Dew point (Magnus), NWS heat index (Rothfusz), Steadman humidity correction, ASHRAE 55 adaptive comfort target |
| 5 | Open thermostat | Home Assistant `climate.*` entity over REST (covers ESPHome, Zigbee, Z-Wave, ecobee and most others), or MQTT topics for ESPHome / Tasmota / HA MQTT climate. Mock by default |

## How the setpoint is chosen

1. **Comfort target** from the ASHRAE 55 adaptive line, `0.31 × mean outdoor + 17.8 C`, kept between 22.5 and 25.5 C. After a hot day people are comfortable a bit warmer.
2. **Humidity correction**: every extra hPa of indoor vapour pressure above a 12 C (54 F) dew point feels about 0.33 C warmer (Steadman). So the setpoint goes *up* in dry air and *down* in humid air.
3. **Mode**: indoor dew point above 15.5 C (60 F) means `dry` (dehumidify). Outside cooler than the setpoint means `fan_only`, or `dry` if it's muggy. Below 16 C outside, `heat`.
4. **Schedule**: a little cooler for sleep; pre-cool for two hours before a time-of-use peak, coast through the peak. All inside the homeowner's min and max.

The "cooling load" figure is a proxy (degree-hours plus a moisture term) against a fixed 72 F. Use it as a ratio, not as kWh.

Many heat pumps and mini-splits honour `dry` with a setpoint; some central systems don't have it. If yours doesn't, map `dry` to `cool` with a low fan speed in Home Assistant.

## Run it

```bash
cd comfort-index
python -m wxstat --offline now          # bundled fixtures, no network
python -m wxstat --offline plan
python -m wxstat comfort 33 70          # what does 33 C at 70 % call for?
python -m pytest -q tests

cp .env.example .env                    # station keys, Home Assistant token
set -a; . ./.env; set +a
python -m wxstat now                    # live chain
python -m wxstat apply                  # dry run; WXSTAT_ALLOW_WRITE=1 or --write to really set it
python -m wxstat publish --write        # push the day's schedule (MQTT retained / mock)
python -m wxstat mcp                    # MCP server on stdio; --http for :8080/mcp
```

The core is Python standard library only. `pip install -r requirements.txt` adds `mcp` and `paho-mqtt`.
`python tools/make_fixtures.py` rebuilds the fixtures and `scenarios.js` (simulated days).

## The agent, on Red Hat AI 3.6

`wxstat/mcp_server.py` exposes five tools: `get_conditions`, `explain_comfort`,
`plan_day`, `get_guardrails` (read only) and `set_thermostat` (dry run by
default). `skill/weather-aware-thermostat/SKILL.md` is a reusable agent Skill
that tells any agent how to use them.

Defense in depth, outside in:

| Layer | Red Hat AI 3.6 piece | Status (8 Dec 2026 announcement) |
|---|---|---|
| Model | Models-as-a-Service with guardrail integration | new in 3.6 |
| Agent runtime | OpenShell: isolated sandbox, delegated identity, works disconnected | tech preview |
| Tool access | MCP Gateway: one endpoint, caller identity, per-tool policy (`deploy/openshift/mcp-gateway.yaml`) | GA |
| Tool publishing | MCP tool registry and catalog, tool lifecycle management; trust badges in the catalog | new in 3.6 (catalog was dev preview in 3.5) |
| Tool server | wxstat deployed by the MCP lifecycle operator (`kind: MCPServer`, `deploy/openshift/mcpserver.yaml`), egress limited to weather APIs and the thermostat | |
| Device | `Guardrail` in code: setpoint band, max step, writes per hour | |

Plus Gen AI studio (GA) to try the tools in the playground, agent
observability with MLflow, and scheduled red-team tests in the evaluation hub
(GA). Sources: [press release](https://redhat.com/en/about/press-releases/red-hat-brings-autonomous-ai-agents-under-enterprise-control-red-hat-ai-36),
[MCP trust badges](https://developers.redhat.com/articles/2026/12/10/mcp-server-trust-badges-red-hat-openshift-ai),
[MCP catalog](https://www.redhat.com/en/blog/mcp-catalog-here-discover-deploy-and-connect-red-hat-openshift-ai),
[mcp-lifecycle-operator](https://github.com/kubernetes-sigs/mcp-lifecycle-operator),
[Kuadrant mcp-gateway](https://github.com/Kuadrant/mcp-gateway).

Vendor and validated MCP servers that fit alongside: `openshift-mcp-server`
(Red Hat tier in the catalog, all four trust badges, for the ops side) and the
official Home Assistant [MCP Server integration](https://www.home-assistant.io/integrations/mcp_server)
(vendor-provided, brought in behind the gateway).

## On OpenShift

```bash
oc new-project wxstat
oc create secret generic wxstat-secrets --from-env-file=.env
oc apply -k deploy/openshift          # ImageStream, BuildConfig, ConfigMap, CronJobs, egress policy, MCPServer
oc start-build wxstat --follow
```

`wxstat-apply` runs every 15 minutes and `wxstat-plan` each morning: the
scheduler path needs no AI. The MCPServer runs with writes off until the
gateway policy is in place. The `MCPServer` needs the MCP lifecycle operator;
`mcp-gateway.yaml` needs the MCP Gateway, so it is commented out in the
kustomization until that is installed.

## Not verified here

The cloud session that built this could not reach the weather APIs, so the
parsers are tested against fixtures copied from each API's documented
response shape. Check field names against your own station on the first live
call (Davis sensor types differ a little). The OpenShift manifests were
checked for shape, not applied to a cluster.
