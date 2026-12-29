# Input: review of the existing product

Reviewed on 29 December 2026 at commit `f4bdafa`, by Claude. Tags: **observed** (a file, a run or a stored result shows it), **inferred** (Claude's reading), **confirmed** (the owner's words; none so far).

## Read, and not read in full

- Read in full: all code, tests, workflows, settings, both search profiles, the README, AGENTS.md and the descriptions of the earlier pull requests.
- Not read in full: the company lists, the stored states and the offers in `data/`, and the reports. Of these, scripts counted entries and compared days; Claude looked at samples.
- Not reviewed: anything before 6 December 2026. The history in this repository starts there; an earlier copy lived in another repository.
- Not checked: whether single offers were judged rightly, and the terms of use of each source. Only their robots.txt files were read, on 29 December.

## What the product is for

Every day it reads the public offers of many companies and job boards, keeps the few that fit a written search profile, and gives one short list with a link to each offer (observed: `README.md`, `reports/latest.md`). It serves one person who looks for new roles and for work beside a current contract (observed: `profile.toml`). A second part turns an open list of companies into possible clients for Power BI work (observed: `market/`).

## Files

- radar/discover.py | Finds which companies use each recruiting site, from two web archives and two public directories
- radar/sources.py | Reads the public offers of one company on 14 recruiting sites
- radar/feeds.py | Reads 10 job boards that publish one list for all their offers; two of them need a key
- radar/http.py | Sends every request: one named program, waits when asked to, obeys robots.txt with three listed exceptions
- radar/text.py | Turns an offer into plain text and one common form
- radar/match.py | Decides whether an offer fits a profile, and its score; recognises the language of the text
- radar/run.py | The daily run: reads, matches, remembers offers and writes the reports
- radar/lake.py | Archive of every offer read, as daily changes, in cloud storage
- radar/__init__.py | Empty
- market | Ranks companies from an open dataset, reads their Power BI maturity from text, drafts a brief; run by hand only
- profile.toml | The main search profile: roles, words, places, languages, signals of parallel work, points
- profiles/lab.toml | A second search profile: on-site laboratory work in one commuting area
- tests | Four offline test files: reading of formats, matching, archive, market part, robots.txt
- data/companies | Known companies of each recruiting site, 70,074 lines
- data/state | For each company the day it was last read and its failures in a row
- data/matches.json | The offers that fit, with the first and the last day each was seen
- reports | One report a day for each profile, and the latest one
- trigger | Two small files; a push that changes one starts a run with its settings
- requirements.txt | The one package used: the robots.txt helper of the lab, at a fixed commit
- README.md | Description for people
- AGENTS.md | Rules for AI agents
- CLAUDE.md | Loads AGENTS.md
- .github | Workflows (daily run, weekly company search, tests, safety, gates, branch cleanup), Dependabot, security policy
- .gitignore | Leaves out Python caches and the local archive folder
- .gitleaks.toml | One exception for company ids that look like keys

## Issues

No open issues on 29 December 2026, and none was ever filed. The pull requests 1 to 6 are about safety, rules, robots.txt, tests and this lifecycle.

## Modules and what they do today

All observed.

1. **Company directory.** Once a week new companies are added. Nothing is ever removed; a company that failed three times is asked again once a month.
2. **Offer collection.** Two runs a day. Each site gets 30 minutes; companies read longest ago come first.
3. **Reading rules.** One named program, few requests at a time, a pause when a site asks for it, robots.txt before every address.
4. **Matching.** By patterns, without AI: role in the title, topic, place, language, legal limits, extra points, lowest score. A second set of rules finds work that fits beside a current contract.
5. **Offer memory.** An offer is new the first time it is seen, and leaves the list 14 days after it was last seen.
6. **Report.** Markdown tables for each profile: new, still open, and what was read.
7. **Offer archive.** Built and tested offline. Switched off in the runs, because no storage keys are set.
8. **Operation.** Runs on GitHub's schedule and saves results straight to the main branch.
9. **Market radar.** Company ranking, maturity reading and brief exist as separate commands. No schedule runs them, and nothing collects the evidence they need.

## Rules and decisions found

- No AI in the daily run (observed: `README.md`).
- LinkedIn and boards without a public list are left out (observed: `README.md`).
- Sources that forbid automated reading are not added, and closed addresses are not read (observed: `AGENTS.md`, `radar/http.py`). SmartRecruiters is closed since 29 December 2026; it gave 9 to 11 matches a run before. This was Claude's decision; the owner has not commented on it.
- Lists of possible clients, contacts and briefs never go into this public repository (observed: `README.md`, `market/universe.py`).
- Keys exist only as GitHub secrets (observed: `AGENTS.md`).

## Faults

Observed, each with its proof. None is repaired here.

- **F-1 The largest corporate source stopped on 2 December.** Until 1 December Workday gave 7 to 15 matches a day. In all 28 reports since, it was "asked to slow down 40 times", and one company was read in total. 1,250 of its 6,443 known companies were never read.
- **F-2 Most fitting roles are not shown.** The list "still open" stops at 100 and its heading counts only what is shown. On 29 December 215 roles fitted, so 113 were left out without a word (`radar/run.py`, `[:100]`).
- **F-3 "New today" means new in the last run.** The second run of a day overwrites the report. On 29 December the first run had 5 new roles and the second 2; the first five were no longer marked as new.
- **F-4 "Still open" can be gone.** 81 of 274 offers in the list were not seen on the last day, some for two weeks. The report does not say so.
- **F-5 The archive does not exist.** The README describes it as working. The run says "job lake skipped: no R2 keys". Adzuna and Jooble are skipped for the same reason.
- **F-6 The second profile has found nothing.** 0 matches in all 33 reports. Its own setting of 21 days is ignored; the 14 days of the main profile hold for all (`radar/run.py`).
- **F-7 Only first pages are read.** Traffit 100 offers for a company, SmartRecruiters 100 until it was closed, Workday 20 for each search word. More are missed without a note.
- **F-8 Some sources give no date.** For six sources the code passes none on (Arbeitnow, Himalayas, We Work Remotely, BambooHR, Pinpoint, Freelancer.com), so the age limit does not work for them. Greenhouse gives the day of the last change, not of publishing.
- **F-9 Failed searches are silent.** For Adzuna and Jooble a failed request is skipped and counted nowhere (`radar/feeds.py`).
- **F-10 The README is out of date.** It says six job boards, there are ten; Freelancer.com is missing; it says no secrets are used; it still lists SmartRecruiters as a source. `market/universe.py` points to a file that does not exist.
- **F-11 Two runs can collide.** The daily run and the weekly search save to the same branch and do not wait for each other; the later save can be refused (inferred from the workflows, not seen).
- **F-12 A failed run tells nobody by itself.** On 18 December a run failed because GitHub could not be reached. No part of the product reports this.
- **F-13 The checks cannot be required.** The runs push to the main branch without a pull request, so a required check would refuse them (inferred, not tried).

## Wishes

None is written down in the repository.

## What this review leaves open

- Who uses the second profile, and is it still wanted (F-6)?
- Is the archive wanted (F-5)? It needs a storage account and keys.
- Is the market radar part of this product or a product of its own?

These are not asked yet. The research comes first, and only what it does not answer becomes a question.
