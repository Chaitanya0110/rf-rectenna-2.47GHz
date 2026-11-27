# 2.47 GHz Patch Antenna + Dickson Rectifier (RF Energy Harvesting)

Simulation of an RF energy-harvesting front end (rectenna) for the 2.4 GHz ISM band:

- **Antenna** - inset-fed microstrip patch on FR-4, designed and simulated in **Ansys HFSS**.
- **Rectifier** - two-stage Dickson (voltage-doubler) rectifier with HSMS-2850 Schottky diodes, simulated in **LTspice**.
- **Co-simulation** - the HFSS antenna is exported as a rational-fit SPICE sub-circuit (`antenna.lib`) and placed directly in the LTspice schematic, so the rectifier is driven through the antenna's simulated impedance.

> Status: simulation only. Nothing has been fabricated or measured.

## Results at a glance

| Metric | Value |
|---|---|
| Resonant frequency | 2.47 GHz |
| S11 at resonance | -33.5 dB |
| -10 dB bandwidth | about 2.43 - 2.51 GHz |
| VSWR at resonance | about 1.04 |
| Peak gain (broadside) | 3.58 dB at 2.47 GHz |
| DC output, 0 dBm input, 470 kOhm load | about 7.3 V |

---

## 1. Antenna (HFSS)

### Design

| Item | Value |
|---|---|
| Type | Inset-fed rectangular microstrip patch with two rectangular slots |
| Substrate | FR-4 epoxy, er = 4.4, tan d = 0.02, 50 x 50 x 1.6 mm |
| Patch | 38 x 27.5 mm |
| Feed line | 3 mm wide, 18 mm long, inset notches 1 x 8 mm each side |
| Slots | Two 5 x 4 mm slots |
| Ground | Full 50 x 50 mm plane on the bottom layer |
| Excitation | Lumped port, driven-modal solution |
| Boundary | Radiation box, 100 x 100 x 51.6 mm |
| Solver setup | Adaptive at 2.45 GHz, max delta S = 0.02, up to 12 passes |
| Frequency sweep | 2.2 - 2.7 GHz, 5 MHz step (interpolating) |

![Dimensioned top view](docs/images/antenna_layout.png)

### Model views

| Top | Bottom (ground plane) |
|---|---|
| <img src="docs/images/Top_View_Antina.png" alt="Top view" width="100%"> | <img src="docs/images/Bottom_View_Antina.png" alt="Bottom view" width="100%"> |

| General view | Side view |
|---|---|
| <img src="docs/images/General_view_antina.png" alt="General view" width="100%"> | <img src="docs/images/Side_View_Antina.png" alt="Side view" width="100%"> |

### Return loss (S11)

S11 reaches -33.5 dB at 2.47 GHz, and the -10 dB markers sit at about 2.43 and 2.51 GHz.

![S11 parameter](docs/images/S11-Parameter_graph.png)

### VSWR

VSWR is plotted in dB in HFSS. The marker reads 0.37 dB at 2.47 GHz, which is a VSWR of about 1.04. The dashed line at 5.74 dB corresponds to VSWR = 1.92, the level at the -10 dB return-loss edges.

![VSWR](docs/images/VSWR.png)

### Gain and radiation pattern

Peak gain is 3.58 dB at 2.47 GHz (Phi = 0, Theta = 0). The main lobe points broadside, perpendicular to the patch.

![Gain vs frequency](docs/images/Gain_graph.png)

| 3D gain pattern | Pattern on the antenna |
|---|---|
| <img src="docs/images/Gain-plot.png" alt="3D gain plot" width="100%"> | <img src="docs/images/Screenshot_2026-11-24_144750.png" alt="Radiation pattern overlaid on the antenna" width="100%"> |

---

## 2. Rectifier (LTspice)

### Circuit

| Item | Value |
|---|---|
| Topology | Two-stage Dickson / voltage-doubler rectifier |
| Diodes | 4 x HSMS-2850 (Schottky; SPICE model embedded in the schematic) |
| Matching network | C1 = 2 pF shunt, L1 = 14 nH series |
| Pump / coupling caps | C2, C3, C4 = 10 pF |
| Output filter / load | C5 = 100 pF, R1 = 470 kOhm (swept below) |
| Source | 2.47 GHz sine current source driving the 50 Ohm HFSS antenna model. 12.65 mA peak gives about 0 dBm of available power (P = I^2 x 50 / 8 = 1 mW) |
| Analysis | `.tran 0 30u 0 20p` |

![Complete circuit](docs/images/Complete_Circuit_Diagram_LTspice.png)

### Output voltage at 0 dBm input (R1 = 470 kOhm)

V(out) settles at about 7.3 V.

![Vout at 0 dBm](docs/images/V_out_0dbm_main_.png)

### Input power sweep (R1 = 470 kOhm)

The source amplitude is scaled to set the available power.

| -5 dBm (I = 7.11 mA) | -10 dBm (I = 4 mA) |
|---|---|
| <img src="docs/images/V_out_for_-5dbm.png" alt="Vout at -5 dBm" width="100%"> | <img src="docs/images/V_out_for_-10dbm.png" alt="Vout at -10 dBm" width="100%"> |

### Load resistance sweep (0 dBm input)

| R1 = 10 kOhm | R1 = 50 kOhm | R1 = 100 kOhm |
|---|---|---|
| <img src="docs/images/V_out_R1_changes_to_10k.png" alt="Vout, R1 = 10k" width="100%"> | <img src="docs/images/V_out_R1_change_to_50K.png" alt="Vout, R1 = 50k" width="100%"> | <img src="docs/images/V_out_R1_changes_to_100k.png" alt="Vout, R1 = 100k" width="100%"> |

### Summary of transient results

Voltages are read from the LTspice plots above (30 us run). DC power is V^2 / R1, and the ratio is DC power divided by the available source power.

| Input power | R1 | V(out) | DC power | DC / available power |
|---|---|---|---|---|
| 0 dBm | 470 kOhm | about 7.3 V | about 113 uW | about 11 % |
| 0 dBm | 100 kOhm | about 7.05 V | about 497 uW | about 50 % |
| 0 dBm | 50 kOhm | about 4.3 V, still rising at 30 us | not settled | - |
| 0 dBm | 10 kOhm | about 1.13 V | about 128 uW | about 13 % |
| -5 dBm | 470 kOhm | about 1.02 V | about 2.2 uW | about 0.7 % |
| -10 dBm | 470 kOhm | about 0.33 V | about 0.24 uW | about 0.24 % |

These are idealised simulation numbers (ideal current source, no PCB or layout parasitics), so a built circuit would give lower values.

---

## Repository layout

```
rf-rectenna-2.47GHz/
├── README.md
├── .gitignore
├── hfss/
│   └── RX_FINAL_2.aedt                    # HFSS project (design: Wideband_Patch_2_4GHz)
├── ltspice/
│   ├── RF_Dickson_Rectifier_2_47GHz.asc   # rectifier schematic
│   ├── antenna.asy                        # LTspice symbol for the antenna model
│   ├── antenna.lib                        # HFSS-exported SPICE sub-circuit (2.2-2.7 GHz)
│   └── antenna.snb                        # exported S-parameter data
├── scripts/
│   ├── plot_s11.py                        # plots S11 from antenna.snb
│   └── plot_layout.py                     # draws the dimensioned top view
└── docs/
    └── images/                            # HFSS and LTspice screenshots used above
```

## How to run

**LTspice** - open `ltspice/RF_Dickson_Rectifier_2_47GHz.asc`. Keep `antenna.asy`, `antenna.lib` and `antenna.snb` in the same folder as the schematic, then run the transient simulation. The 2.47 GHz source with a 20 ps maximum step is heavy, so even a 30 us run takes a while. Change the source amplitude (`SINE(0 <I> 2.47G)`) and R1 to reproduce the sweeps.

**HFSS** - open `hfss/RX_FINAL_2.aedt` in Ansys Electronics Desktop and run `Setup1` / `Sweep1`. Results are not included in the repo (`.aedtresults/` is git-ignored); re-running regenerates them.

**Scripts** - `pip install numpy matplotlib`, then from the repo root:

```
python scripts/plot_s11.py
python scripts/plot_layout.py
```

## Tools

Ansys HFSS / Electronics Desktop, LTspice, Python (numpy, matplotlib).

## Roadmap

- Fabricate the antenna and compare measured S11 and gain with the simulation
- Find the load resistance that maximises RF-to-DC efficiency at low input power
- Replace the ideal current source with a swept-power source and plot efficiency against input power
- Add a PCB layout for the rectifier and include its parasitics in the simulation
