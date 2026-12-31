# Mechatronics

Import [Mechatronics.apkg](release/Mechatronics.apkg) with **File → Import**. The package includes the note type and 16 original charts and 38 schematics or input traces. Install it before using the [editable Anki TSV](release/Mechatronics.tsv). [Coverage by skill](release/coverage.csv) · [Authoring cards](cards.tsv) · [Skill inventory](outline.csv)

**2,585 cards in 17 domains.** The 412 inventory rows mix topics and worked examples. The 102 introductory topics are the starting point. For a first pass, suspend the calculation drills with `tag:practice::model` and bring them back one domain at a time.

| Practice | Cards | Browse |
| --- | ---: | --- |
| Fundamentals including 16 plots | 426 | `deck:Mechatronics -tag:practice::*` for text only, `tag:practice::trace` for plots |
| 191 quantitative models | 1,490 | `tag:practice::model` |
| 41 conceptual and diagnostic labs | 205 | `tag:practice::lab` |
| Circuits, ladder diagrams and scan histories | 194 | `tag:practice::schematic` |
| C byte fields and timer programming | 66 | `tag:practice::code` |
| Ten two-state systems | 60 | `tag:practice::state` |
| 18 connected design problems | 144 | `tag:practice::integration` |

Model drills deliberately revisit the same relationship from several directions. Try `tag:task::find1` for inverse problems, `tag:task::limit` for bounds and `tag:task::uncertainty` for first-order propagation. Use positive continuous inputs and the stated idealizations. Round only at the end and allow for rounded givens. [NIST TN 1297 Appendix A](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty) explains the independent-input assumption. Separate worst-case limits from standard uncertainty.

**Upgrading from the 426-card preview** — import the new package with note updates enabled. All original IDs are retained. The preview omitted chart files from the package. Check that `tag:practice::trace` shows images, and use the new TSV to refresh those prompts if needed.

**Try the motor curve.** What mechanical power is available at the middle speed point?

<img src="media/mech_M09_dcdrive.png" width="480" alt="From 0 to 200 radians per second in steps of 50, torque decreases from 4 to 0 newton metres in steps of 1.">

<details><summary>Show the calculation</summary>

At 100 rad/s the torque is 2 N·m. Their product is **200 W**. At either end of this operating line, one of those factors is zero.

</details>

## Curriculum

The domain choices draw on [ABET’s mechatronics and robotics criteria](https://www.abet.org/wp-content/uploads/2026/12/2027-2028_EAC_Criteria.pdf) and [MIT 2.737](https://ocw.mit.edu/courses/2-737-mechatronics-fall-2014/pages/syllabus/). The breakdown below is an editorial curriculum. There is no single exam assumed here. Search `tag:domain::M13` for a domain or `tag:objective::M13.pid` for an individual skill.

| Domain | Practice |
| --- | --- |
| M01 · Mathematics | Units, vectors, rates, matrices, transforms, uncertainty |
| M02 · Mechanics | Equilibrium, forces, inertia, energy, damping, resonance |
| M03 · Materials and manufacturing | Stress, bending, failure, tolerances, fabrication, CAD |
| M04 · Machine elements | Gears, belts, screws, bearings, joints, linkages |
| M05 · Circuits | DC, networks, loading, energy storage, transients, AC |
| M06 · Electronics | Semiconductors, amplifiers, conditioning, logic, binary, interference |
| M07 · Instrumentation | Calibration, encoders, temperature, strain, inertial sensing, ranging |
| M08 · Signals | ADCs, sampling, filters, spectra, noise |
| M09 · Drives | Motor equations, switching, converters, machine types, motion, sizing |
| M10 · Fluids and heat | Hydraulics, pneumatics, valves, flow, heat transfer, energy budgets |
| M11 · Embedded computing | Memory, GPIO, timers, concurrency, deadlines, firmware |
| M12 · Automation | Serial interfaces, field networks, PLCs, sequences, HMI and SCADA |
| M13 · Feedback | Models, loops, step response, PID, stability, compensation |
| M14 · Digital and state control | Discretization, timing, state space, rank, estimation, identification |
| M15 · Robotics | Frames, kinematics, Jacobians, trajectories, mobile bases, vision |
| M16 · Integration | Requirements, test design, trace interpretation, current loops, faults, budgets |
| M17 · Safety and reliability | Risk, isolation, guarding, safety functions, reliability, maintenance |

## From recall to design

For a paper or simulated capstone, specify a 100 mm/s stage with a 5 mm/rev screw, a 2:1 speed reducer and a 1,000-count motor encoder. Predict the motor speed, nominal travel per count and travel during 40 ms of latency. Then halve the screw lead. Explain which quantities change and list the additional load, friction, inertia, thermal and stopping data needed to evaluate a real design.

<details><summary>Check your model</summary>

The screw turns at 20 rev/s. The motor turns at 2,400 rpm. Each count represents 2.5 µm, and latency accounts for 4 mm before any braking. Halving lead doubles required speed, halves the distance per count and leaves travel during the same delay unchanged at the same linear speed. Resolution alone says little about backlash or positioning accuracy.

</details>

Use [OpenStax University Physics](https://openstax.org/details/books/university-physics-volume-1), [All About Circuits](https://www.allaboutcircuits.com/textbook/), [Feedback Systems](https://fbsbook.org/), [Modern Robotics](https://modernrobotics.northwestern.edu/nu-gm-book-resource/), [NASA’s systems engineering handbook](https://www.nasa.gov/reference/2-0-fundamentals-of-systems-engineering/) and the cited standards or device manuals for deeper work. The mapped skills describe study coverage. Laboratory proficiency, full proofs, vendor-specific commissioning and formal safety validation require further work. The US safety examples refer to [OSHA 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147) and [1910.212](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212). Use applicable local rules, approved site procedures and qualified supervision for real machinery.

## Rebuild

From this folder with Python, uv and just, run `just test` to verify the shipped package. Use `just figures` to regenerate artwork with [plots.py](plots.py) and [schematics.py](schematics.py). Then use `just build release-2` and `just test release-2` with a new directory. Keep the IDs in [components.csv](components.csv) stable when revising. The [media manifest](figures.tsv) includes a text description of each dataset.
