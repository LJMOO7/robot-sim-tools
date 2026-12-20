# Robot sim tools

Helper tools for Team 1208's robot code ([2026CampClaude](https://github.com/LJMOO7/2026CampClaude)). They run against a robot checkout on your computer; the robot doesn't need them to build, deploy or run.

Each tool takes the robot checkout's path. Without one, it looks for `../2026CampClaude` next to this repo.

## Scenario report

Live results of the robot's **Run Scenarios** auto checks in the simulator.

1. Start the simulator from the robot checkout (`./gradlew simulateJava`), choose an auto, enable, and press **Run Scenarios** on the Autonomous tab. The robot writes `logs/scenario-report/data.json`.
2. From this repo: `python3 scenario-report/serve.py ../2026CampClaude` (add a port after the path to change it from 8765).
3. Open http://localhost:8765/. The **Keep running** box writes `logs/scenario-report/control.json`, which the robot reads between passes. Elastic's **Keep Running Scenarios** toggle does the same.

## Route training

Drives batches of generated multi-point routes through the real robot code in the simulator, with a different curve setting for each wave, and criticises the results.

    training/run.sh ../2026CampClaude

It runs the robot's `TrainingShard` tests (`TRAINING=1 ./gradlew test`) and writes trip records, `summary.json` and `criticism.md` to the robot checkout's `training/batch/`. `MAX_WAVES` limits the number of waves and `TRAIN_SHARDS` (default 3) the JVMs at once. Create `training/batch/STOP` in the robot checkout to stop after the current wave. To analyze an existing batch on its own: `python3 training/analyze.py ../2026CampClaude/training/batch`.

## Field Pather deployment regression tests

The Python harness lives here so the robot repository contains Java source only. It exercises the robot’s actual Gradle download task against a local HTTP server, including cache recovery, offline use, invalid archives and timeouts.

With Python 3 and Java 17 selected, run from this repository:

```sh
ROBOT_CHECKOUT=/path/to/2026CampClaude python3 -m unittest discover -s tests -v
```

Without `ROBOT_CHECKOUT`, the harness uses the sibling `../2026CampClaude` checkout. Robot CI checks out a pinned revision of these tools and runs this harness. This repository’s CI also runs it against the robot’s current `main`.

## Source history

Extracted from `LJMOO7/2026CampClaude` (`tools/scenario-report` and `tools/training`), with their history kept.
