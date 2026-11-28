# Bike Repair Dispatch Review Lab

A course-inspired practice demo about comparing candidate decisions under a shared constraint. This independently prepared example uses a made-up bike shop, new code and synthetic inputs. It is not the original coursework, course data, submission, or a report of results from it.

## Why use a reviewer?

The shop has an hour for repairs. One planner picks the job with the most points first; another sorts by points per minute. A separate reviewer checks each plan's time budget, rejects duplicate or unknown jobs, and picks the feasible plan with the higher total value (then the shorter total time). The two heuristics each win a scenario, so choosing one rule forever would lose value on this small example.

| Synthetic scenario | Highest value first | Value per minute first | Review choice |
|---|---:|---:|---:|
| Varied repairs, 60 min | 10 | 17 | 17 |
| One high-priority repair, 45 min | 11 | 6 | 11 |
| Last-minute slot, 35 min | 11 | 11 | 11 |

## Run it

Python 3.9+; standard library only. No network, models, or keys.

```sh
python3 -B dispatch.py
python3 -B -m unittest -v
```

Scores are points assigned by the example, not estimates for a real shop. The reviewer chooses between two candidates; it does not prove either planner found the globally optimal schedule.
