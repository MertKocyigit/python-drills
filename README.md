# Python drills · 120 exercises

Solve each problem using the [shared inputs](fixtures.py), then reveal the answer in the worksheet. Each solution has a matching pytest check. The final exercises use daily traffic reports from İzmir.

| Track | Exercises | Checks |
| --- | --- | --- |
| [NumPy](numpy.md) | 60 · slicing, shapes, axes, broadcasting, linear algebra and vectorization | [Solutions](test_numpy.py) |
| [pandas](pandas.md) | 60 · missing data, aggregation, pivot tables, joins and calendar operations | [Solutions](test_pandas.py) |

**Warm-up.** Design a typed class for a day's totals. Reject impossible counts, handle an empty day, and write tests for both paths. [Worked solution and five additional checks](test_foundations.py).

## Run locally

Use Python 3.12 or 3.13 from the repository root.

```bash
python -m venv .venv
# PowerShell: .\.venv\Scripts\Activate.ps1
# macOS and Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

To work interactively, run `python -i fixtures.py`. Try `a.sum(axis=0)`, then predict how changing the axis affects the shape. Run `python -m pytest test_pandas.py -k task_49` to isolate one example.

## Loop vs vectorization

[benchmark.py](benchmark.py) subtracts a threshold of 12, clips negative values to zero and multiplies by 1.5. Both functions operate on the same float64 array and allocate their output. The script checks equality before timing seven batches of ten calls. Values below are median milliseconds per call from one Windows run. Ratios use unrounded times.

| Values | Loop (ms) | NumPy (ms) | Ratio |
| ---: | ---: | ---: | ---: |
| 1,000 | 0.2121 | 0.0035 | 59.9× |
| 10,000 | 2.4729 | 0.0078 | 315.8× |
| 100,000 | 24.0787 | 0.3617 | 66.6× |

Small timings are sensitive to scheduling and cache effects. The loop crosses the Python boundary for each element. NumPy applies compiled array operations but also allocates intermediate arrays. Run `python benchmark.py` to compare on another machine.

## Data and attribution

[Daily counts](data/daily.csv) are an aggregation of the [İzmir Metropolitan Municipality incident data](https://acikveri.bizizmir.com/dataset/izmir-ili-arizali-kazali-arac-verileri) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Derived independently from the 11 July 2026 snapshot in the [İzmir EDA](https://github.com/MertKocyigit/eda-izmir-traffic-incidents). Updates to the municipal file may change the counts. The city does not endorse this analysis.

The 1,670 observed dates span December 2021 through June 2026. Unobserved dates are omitted. Each row gives total incidents, interventions with a clock time (`recorded`), events at 16:00–17:59 (`peak`), breakdowns, property damage incidents and median recorded delay in minutes. A blank median means no recorded clock pair. A count measures reports, not exposure-adjusted risk.

To rebuild from the matching cleaned P1 Parquet file, install `pyarrow` and run `python data/aggregate.py path/to/incidents_clean.parquet`. The committed CSV is enough for normal use.
