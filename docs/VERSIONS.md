# Versions

| Tool | Version | Why |
|---|---|---|
| Python | 3.11, 3.12 or 3.13 | GitHub checks the course on 3.11 and 3.13 |
| numpy | 2.3.5 | See [requirements.txt](../requirements.txt) |
| pytest | 9.2.0 | See [requirements.txt](../requirements.txt) |
| `actions/checkout` | v4.2.2, pinned to a commit | Used by the automatic check on GitHub |
| `actions/setup-python` | v5.6.0, pinned to a commit | Used by the automatic check on GitHub |

**Data:** `data/pets.csv` is the same file as in Python for AI/ML Systems. `data/visits.csv` is made by `data/make_points.py`.

**Memory math:** the 20% working space is a rule of thumb for running a model. Training needs a lot more. Always test.

**Machine prices** in `data/machines.json` are practice prices, not a quote from any company.
