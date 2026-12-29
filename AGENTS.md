# Rules for AI agents

What the radar does, its sources and its settings are in [README.md](README.md). This file only holds the rules for working on it.

## Way of working

Follow the shared framework: [LIFECYCLE.md](https://github.com/rutkala-lab/spec-engine-template/blob/main/LIFECYCLE.md) in rutkala-lab/spec-engine-template. Where this file is stricter, this file wins.

The product's documents are in `.spec-engine/changes/job-radar/`, one pull request for each step. The `gates` check runs the framework's step check at the commit named in `.github/workflows/gates.yml`; only its `close` command writes `state.json`. Until the backlog is approved there are no new features, only repairs of real faults.

## Commands

Python 3.12 and one package without dependencies of its own. Run everything from the root of the repository.

```sh
pip install --require-hashes -r requirements.txt

# all tests, offline
PYTHONPATH=. python tests/test_offline.py && PYTHONPATH=. python tests/test_lab.py && PYTHONPATH=. python tests/test_market.py && PYTHONPATH=. python tests/test_robots.py && PYTHONPATH=. python tests/test_report.py

# small trial of the daily run
python -m radar.run --limit 2 --budget-min 2 --no-lake

# small trial of the company search; its source, Common Crawl, may refuse connections from a cloud container
python -m radar.discover --max-pages 1 --sites pinpoint
```

A trial writes to `data/` and `reports/`. Run it in a separate clone, or check `git status` afterwards and restore those files.

Run all tests before every pull request. The trials read real public sites, so keep them small. The `tests` check on GitHub runs all test files again on every pull request, without keys.

## What must not happen by accident

- **A real run.** A push to any branch that changes `trigger/radar.txt` or `trigger/discover.txt` starts one, and so does "Run workflow" on GitHub. A real run saves its results to the branch, and Radar also writes to the job lake. Start one only when the owner asks for it.
- **A write to the job lake.** With the `R2_*` keys set, `radar.run` writes to the real storage. Always pass `--no-lake` in a trial, or `--lake-local` without keys to test the lake in the folder `lake/`.
- **Trial results in a commit.** `data/` and `reports/` are written by the scheduled runs. Leave them out of commits, except companies added by hand in `data/companies/`.
- **Private information in public.** This repository, its reports and its workflow logs are public. Never add client names, contacts, applications, rates or personal notes. The output of `market/` goes to a private folder outside the repository.
- **Too many requests.** Keep the limits in `radar/http.py` and `PACE` in `radar/run.py`. Do not add sources that forbid automated collection.
- **Reading what a site closes.** Every request goes through `get` in `radar/http.py`, which asks the site's robots.txt first. Never go around it. An exception goes into `ROBOTS_ANYWAY` with its reason, only when the site itself offers the address to programs.

## Keys

- Keys exist only as GitHub Actions secrets. The code reads them from environment variables; the names are in the README.
- Never write a key into a file, a commit, a log or a chat, and never print the environment.
- Without keys the radar still works: it skips those sources and the job lake.
- If a key was exposed, tell the owner at once so that it can be replaced. Deleting the commit is not enough.

## Changes

- Work on a branch and open a pull request to `main`. The `safety`, `tests` and `gates` checks must pass. They are not required by a rule of GitHub, because the scheduled runs push to `main` without a pull request.
- Pin every GitHub Action to a full commit SHA with its version in a comment.
- The scheduled runs also push to `main`, so update your branch before merging.
