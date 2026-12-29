# Input: review of the existing product

Written on 29 December 2026 at commit `f4bdafa`, by Claude; brought up to date the same day at commit `1d02344`. Tags: **observed** (a file, a run or a stored result shows it), **owner** (the owner wrote it), **reported** (another Claude says the owner said it), **assumed** (Claude chose it; the owner has not said it), **inferred** (Claude's reading of the facts).

The owner's words come from private chats. This repository is public, so it gives only the date, the sense and a number (W-1 to W-16). The quotes and links are in the private file `job-radar/owner-words.md` of the project.

## 1. The idea in one paragraph

Code, not AI, reads the public offers of thousands of companies every day, and keeps those that fit the owner's search (owner, 26 November 2026, W-1). It is meant as a full solution, not a demonstration (owner, 26 November, W-2). Two later additions: an archive of every offer from every industry, loaded once and then only with the changes of each day (owner, 27 November, W-11), and a list of companies that could become clients for Power BI work, with a brief for each (owner, 30 November, W-12).

## 2. Who it is for, and which problem it solves

* One person, the owner, who wants thousands of companies searched without a person or an AI opening each page (owner, W-1).
* What it must find first today: work on a B2B contract beside a current one, and companies that could want Power BI consulting (owner, 29 December, W-13).
* A second search, for laboratory work in one area with daytime hours, was asked for by the owner (27 November, W-9).

## 3. What was found

The sections "Files" to "Faults" below, from the repository, its runs and its issues. In short: it reads 14 recruiting sites and 10 job boards, and the last run of 29 December read 456,278 offers and kept 177 ([run](https://github.com/rutkala-company/job-radar/actions/runs/52621990887), observed). The archive and two job boards wait for keys, and nothing runs the client part. Research on the market and on other products has not started; it is step 2.3.

## 4. Considered and rejected

* Reading each offer with AI: too wasteful (owner, W-1). That the daily run uses no AI at all is Claude's reading of this (assumed).
* Reading LinkedIn by program: its terms forbid it. The owner chose e-mail alerts instead, outside this product (owner, 27 November, W-4).
* A private repository: the owner wants it public (27 November and 29 December, W-10).
* Finding clients only by signals such as job offers: the owner wants the whole segment, companies of 50 to 1,000 people, Europe first and then the world (30 November, W-12).
* Sources that forbid automated reading and addresses closed by robots.txt. This closed SmartRecruiters, which gave 9 to 11 fitting offers a run (assumed: Claude decided it on 29 December, the owner has not commented).

## 5. Open questions

* The keys of Adzuna and Jooble and the storage for the archive. The owner agreed to the archive (W-11) and asked for more sources (W-3); none was ever set up (F-5). They need new access, so only the owner can do it.

Whether the client part stays here or becomes its own product is for Claude to propose in the specification.

## 6. Constraints

* Public repository (owner, W-10). So no client names, contacts, applications, rates or personal notes in it (assumed: a rule of Claude in `AGENTS.md`).
* Offers in Polish and English only (owner, 23 October, W-8).
* Every source is read politely and only where the site allows it (assumed, `radar/http.py`).
* Keys exist only as GitHub secrets (assumed, `AGENTS.md`).
* The whole lifecycle, with no step left out (owner, 29 December, W-14). Until it has caught up, no new features, only repairs of faults (reported).
* Claude takes the decisions it recommends, and the owner checks the product in use, not the texts before (owner, 29 December, W-16). Money above the limits, new access, permanent deleting, contacting people and facts only the owner knows stay with the owner (W-16).

## 7. What "done" means

The owner has given no measure. What the words above ask for: thousands of companies read every day by code (W-1), as many sources as possible (W-3), the full solution (W-2). How many fitting offers may be missed, and how many shown may be unfit, is open; the specification has to propose it.

## Decisions by Claude

Taken on the basis of W-16. The owner has not reviewed them; each can be turned back.

* **D-1, 29 December 2026: both lists stay, parallel work comes first** in the report. Reason: the goals of 29 December name parallel work (W-13), those of 10 December name main roles too (W-15). Done in pull request 19.
* **D-2, 29 December 2026: the laboratory search is switched off** until Polish job boards are covered. Reason: nothing found in 33 reports (F-6). Settings and tests stay; `enabled = true` in `profiles/lab.toml` switches it back on. Done in pull request 20.

## The search profile against the owner's words

`profile.toml` came into this repository on 6 December 2026 without a source. Compared on 29 December:

| Setting | Stand | Source or gap |
|---|---|---|
| Roles: product owner, BI lead, consultant, pre-sales, trainer, AI adoption | owner | 26 November, W-5 |
| Role: fractional or interim | owner | "if possible", 26 November, W-15 |
| Role: business analyst | assumed | not in the owner's list |
| Hands-on Power BI work gets few points | owner | wanted only as additional work, 26 November, W-6. On 10 December the owner also named a senior developer role (W-15); the profile does not follow that |
| Second list with seven kinds of parallel work | owner | 27 November, W-7 |
| Languages Polish and English | owner | 23 October, W-8 |
| Places: Poland, or remote in Europe | owner | 10 December, W-15 |
| Offers tied to the United Kingdom or the United States are dropped | assumed | the owner named clients in both as wanted (W-15); the profile lets in few of them |
| Contract type gives 5 points only | assumed | the owner wants B2B only (W-15); offers of employment are shown without a warning |
| Points of each role and word, lowest score 45 | assumed | never shown to the owner as a choice |
| Extra points for HR analytics | assumed | taken from the owner's experience, not from a wish |
| Limits of 14 and 120 days | assumed | |
| `profiles/lab.toml`: kind of work, area, no shifts | owner | 27 November, W-9 |
| `profiles/lab.toml`: points, lowest score 60, 21 and 90 days | assumed | |

Of the market part, the size of the companies, the world as the market and a brief for each come from the owner (W-12). The points for industry and country and the four steps of maturity are assumed.

## Read, and not read in full

* Read in full: all code, tests, workflows, settings, both search profiles, the README, AGENTS.md and the descriptions of the pull requests.
* Not read in full: the company lists, the stored states and the offers in `data/`, and the reports. Of these, scripts counted entries and compared days; Claude looked at samples.
* The history in this repository starts on 6 December 2026; an earlier copy lived in another repository and was not reviewed. The owner's messages about the product, from 23 October to 29 December, were searched in the private chats, and those about the product were read.
* Not checked: whether single offers were judged rightly, and the terms of use of each source. Only their robots.txt files were read, on 29 December.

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
- profiles/lab.toml | A second search profile: on-site laboratory work in one commuting area; switched off (D-2)
- tests | Five offline test files: reading of formats, matching, archive, market part, robots.txt, report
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

No open issues on 29 December 2026. Three were filed that day and closed by their repairs: issue 10 (F-2), issue 11 (F-3) and issue 14 (F-14). The other pull requests, 1 to 9 and 16, are about safety, rules, robots.txt, tests and this lifecycle; 17 to 22 bring this review, the first specification and the decisions D-1 and D-2; 23 and 24 are the repairs of F-17 and F-18.

## Modules and what they do today

All observed.

1. **Company directory.** Once a week new companies are added. Nothing is ever removed; a company that failed three times is asked again once a month.
2. **Offer collection.** Two runs a day. Each site gets 30 minutes; companies read longest ago come first.
3. **Reading rules.** One named program, few requests at a time, a pause when a site asks for it, robots.txt before every address. When 15 companies in use refuse in a row, the site is left alone for that run.
4. **Matching.** By patterns, without AI: role in the title, topic, place, language, legal limits, extra points, lowest score. A second set of rules finds work that fits beside a current contract.
5. **Offer memory.** An offer is new the first time it is seen, and leaves the list 14 days after it was last seen.
6. **Report.** Markdown tables for each profile: new, still open, and what was read.
7. **Offer archive.** Built and tested offline. Switched off in the runs, because no storage keys are set.
8. **Operation.** Runs on GitHub's schedule and saves results straight to the main branch.
9. **Market radar.** Company ranking, maturity reading and brief exist as separate commands. No schedule runs them, and nothing collects the evidence they need.

## Rules and decisions found

- No AI in the daily run (`README.md`; see heading 4).
- LinkedIn and boards without a public list are left out (`README.md`; LinkedIn: owner, W-4; the boards: assumed).
- Sources that forbid automated reading are not added, and closed addresses are not read (`AGENTS.md`, `radar/http.py`; assumed).
- Lists of possible clients, contacts and briefs never go into this public repository (`README.md`, `market/universe.py`; assumed, the owner was told on 30 November and has not chosen the private place).
- Keys exist only as GitHub secrets (`AGENTS.md`; assumed).

## Faults

Observed, each with its proof. F-2, F-3 and F-14 are repaired; the others go through the specification and the design.

- **F-1 The largest corporate source stopped on 2 December.** Until 1 December Workday gave 7 to 15 matches a day. In all 28 reports since, it was "asked to slow down 40 times", and one company was read in total. 1,250 of its 6,443 known companies were never read.
- **F-2 Most fitting roles are not shown. Repaired on 29 December (issue 10, pull request 12).** The list "still open" stops at 100 and its heading counts only what is shown. On 29 December 215 roles fitted, so 113 were left out without a word (`radar/run.py`, `[:100]`).
- **F-3 "New today" means new in the last run. Repaired on 29 December (issue 11, pull request 13).** The second run of a day overwrites the report. On 29 December the first run had 5 new roles and the second 2; the first five were no longer marked as new.
- **F-4 "Still open" can be gone.** 81 of 274 offers in the list were not seen on the last day, some for two weeks. The report does not say so.
- **F-5 The archive does not exist.** The README describes it as working. The run says "job lake skipped: no R2 keys". The owner agreed to it on 27 November (W-11); the storage and the keys were never set up. Adzuna and Jooble are skipped for the same reason.
- **F-6 The second profile has found nothing; switched off since (D-2).** 0 matches in all 33 reports. Its own setting of 21 days is ignored; the 14 days of the main profile hold for all (`radar/run.py`).
- **F-7 Only first pages are read.** Traffit 100 offers for a company, SmartRecruiters 100 until it was closed, Workday 20 for each search word. More are missed without a note.
- **F-8 Some sources give no date.** For six sources the code passes none on (Arbeitnow, Himalayas, We Work Remotely, BambooHR, Pinpoint, Freelancer.com), so the age limit does not work for them. Greenhouse gives the day of the last change, not of publishing.
- **F-9 Failed searches are silent.** For Adzuna and Jooble a failed request is skipped and counted nowhere (`radar/feeds.py`).
- **F-10 The README is out of date.** It says six job boards, there are ten; Freelancer.com is missing; it says no secrets are used; it still lists SmartRecruiters as a source. `market/universe.py` points to a file that does not exist.
- **F-11 Two runs can collide.** The daily run and the weekly search save to the same branch and do not wait for each other; the later save can be refused (inferred from the workflows, not seen).
- **F-12 A failed run tells nobody by itself.** On 18 December a run failed because GitHub could not be reached. No part of the product reports this.
- **F-13 The checks cannot be required.** The runs push to the main branch without a pull request, so a required check would refuse them (inferred, not tried).
- **F-14 A block was taken for companies that left. Repaired on 29 December (issue 14, pull request 15).** Since robots.txt is asked first, the site of each Teamtailor company got twice the requests. In the last run of 29 December, 639 of 1,315 Teamtailor companies were stored as gone; six tried by hand answered normally. That the site refused because of the number of requests is inferred. Now the site is left alone after 15 such answers in a row, and is asked more slowly. The next scheduled runs have to show whether the slower pace is enough.
- **F-15 Fewer companies are read in one run.** Compared with the midday run of 29 December, before robots.txt was asked: BambooHR 6,669 instead of 9,781, Personio 2,268 instead of 4,353, Recruitee 457 instead of 717. The extra question takes time from the 30 minutes of each site (inferred). The rest is read in the following runs.
- **F-16 The search profile differs from the owner's words** in the contract type, in clients from the United Kingdom and the United States, and in senior developer roles; see the table above.

- **F-17 A Jooble key would search the wrong country. Repaired on 29 December (pull request 23).** The code asked `jooble.org`. Jooble says that each country address needs its own key and that one of `jooble.org` returns offers of the United States only ([its help page](https://jooblehelpcenter.freshdesk.com/en/support/solutions/articles/60001448238-rest-api-documentation), read on 29 December). Now the code asks `pl.jooble.org`, and the key has to come from there. A real answer is not tested, because no key is set.
- **F-18 Offers from Adzuna carried no label. Repaired on 29 December (pull request 24).** Its [terms](https://developer.adzuna.com/docs/terms_of_service) ask for its name with a link at each offer shown. No key is set, so none was ever shown without it.

## Wishes

All from the owner, and not or only partly met today:

- As many sources as possible (27 November, W-3); every industry (27 November, W-11).
- The archive of all offers with daily changes (27 November, W-11).
- Facts, situation, contact and a brief for every possible client (30 November, W-12).
