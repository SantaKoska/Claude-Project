# SIM 01 (silent info, "A vs B" simulation): clay pot vs steel bottle

**Format:** new silent series on info.inmalayalam (owner, 2 Dec 2026, after the AeroJAX "AC only vs door fanning" reel: 106K likes, 18K saves). No voice; short Malayalam + English labels; a real 3D cutaway of both vessels with a thermal colour map, a live graph, a macro of the clay wall, then the twist.
**Length:** 32 s. **Hook:** "മൺകലം vs സ്റ്റീൽ കുപ്പി · ഏതിലെ വെള്ളം തണുക്കും?" **Twist:** humidity decides; in the Kerala monsoon the pot barely helps. **Payoff:** drier air = colder water; keep the pot in shade where air moves.

## Beats
| t (s) | beat | on screen |
| --- | --- | --- |
| 0-3 | hook | both vessels in a bright studio; card "മൺകലം vs സ്റ്റീൽ കുപ്പി / CLAY POT vs STEEL BOTTLE"; chip "KOCHI · 33°C · ഈർപ്പം 65%" |
| 3-4.5 | cut open | a scan plane slices both vessels; thermal section of the water appears |
| 4.5-14 | simulation | 6 hours of model time; clay water cools from the wall inward, cold water settles at the bottom; vapour leaves the pot; live graph; readouts 28°C vs 33°C; result "≈ −5°C" |
| 14-17.5 | how | macro into the clay wall: water seeps through pores, evaporates and carries heat away; "steel has no pores" |
| 17.5-18.3 | silence | hold |
| 18.3-27 | twist | three pots: Kerala monsoon (28°C, 88%) ≈ −1°C; Kerala summer (33°C, 65%) ≈ −5°C; dry north India (41°C, 20%) ≈ −8°C |
| 27-32 | payoff | "ഈർപ്പം കുറയുന്തോറും തണുപ്പ് കൂടും · DRIER AIR = COLDER WATER"; tip "തണലിൽ, കാറ്റുള്ളിടത്ത് · SHADE + MOVING AIR"; footer "SIMPLIFIED MODEL" |

## The model (our own calculation, labelled "SIMPLIFIED MODEL" on screen)
- Water in a porous pot can at best fall to the wet-bulb temperature of the air around it. Wet-bulb from air temperature and humidity with Stull's formula (2011).
- Real pots do not reach it fully (heat leaks in). Efficiency calibrated on a lab study that measured 4.7 °C of cooling at 23 °C / 60% RH and 8.3 °C at 15% RH (wet-bulb gaps 5.3 and 13.0 °C -> efficiency 0.89 and 0.64, interpolated linearly in the wet-bulb gap).
- Results: Kochi summer 33 °C / 65% -> wet-bulb 27.6 °C, gap 5.4 -> ≈ 4.8 °C cooler (28.2 °C). Kerala monsoon 28 °C / 88% -> gap 1.6 -> ≈ 1.4 °C. Dry north India 41 °C / 20% -> gap 17.6 -> ≈ 8.6 °C (extrapolated; on screen "≈ −8°C", consistent with the 6-8 °C reported for matkas).
- The 6-hour curve is a first-order approach (time constant 1.5 h), an assumption for the animation; the voice-free labels claim only the end temperatures, rounded.
- Steel bottle: no evaporation, so the water stays at room temperature (33 °C).

## Sources (searched 2 Dec 2026)
- Lab study, humidity vs cooling of water in a small porous vessel (4.7 °C at 60% RH -> 8.3 °C at 15% RH, 23 °C): "Evaporative Cooling of Water in a Small Vessel Under Varying Ambient Humidity" https://www.researchgate.net/publication/233162245_Evaporative_Cooling_of_Water_in_a_Small_Vessel_Under_Varying_Ambient_Humidity
- Physics of pot-in-pot coolers (evaporation, heat transfer): Chemin et al., American Journal of Physics 86 https://perso.ens-lyon.fr/nicolas.plihon/Publis/Chemin_AJP_86.pdf ; "Cooling jug physics" https://arxiv.org/pdf/1710.00667
- Experimental analysis of porous clay vessels under varying ambient conditions https://www.researchgate.net/publication/356714083_Experimental_Analysis_of_Evaporative_Cooling_Water_in_Porous_Clay_Vessels_Under_Varying_Ambient_Conditions
- Matkas cool water by about 6-8 °C (AFP via Arab News) https://www.arabnews.pk/node/2525701 ; mechanism: https://researchmatters.in/sciqs/earthen-pots?amp=1 ; https://en.wikipedia.org/wiki/Matki_(earthen_pot)
- Kochi climate: April highs ≈ 33 °C (weather-atlas https://www.weather-atlas.com/en/india/kochi-climate), humidity ≈ 75% average in April (https://wanderlog.com/weather/68/4), IMD Kochi 77% at 08:30 on 25 Apr 2024 (https://city.imd.gov.in/citywx/city_weather.php?id=43353); afternoon humidity is lower than the morning reading, so 65% is used for a summer afternoon.
- Wet-bulb formula: R. Stull, "Wet-Bulb Temperature from Relative Humidity and Air Temperature", J. Appl. Meteor. Climatol. 50 (2011).

## Accuracy notes
- All temperatures are model results for typical conditions, rounded; a real pot varies with clay, wall thickness, glaze (a glazed or painted pot does not sweat), shade and wind.
- "Dry north India" is a typical May afternoon (≈ 41 °C, 20%), not a named city.
- Monsoon pair (28 °C / 88%) is a typical rainy day, not a measured station value.
