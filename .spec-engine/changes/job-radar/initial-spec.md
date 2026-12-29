# Initial specification

Written on 29 December 2026 from `input.md` alone. It names the modules and what each does, not how. Nobody approves it; it shows what to research. F-numbers are the faults and W-numbers the owner's words in the input, and D-numbers the decisions Claude took there. What has no W-number here is observed in the product or proposed by Claude.

- **Built** describes what the product does today.
- **To settle** is what the full specification has to answer. Research comes first; only what it leaves open becomes a question to the owner.

**Purpose:** code reads the public offers of thousands of companies every day and shows the owner those that fit their search (W-1), first of all work beside a current contract (W-7, W-13); it keeps every offer and its daily changes (W-11); and it finds companies that could become clients (W-12). Proposed by Claude, not said by the owner: that the list is short, says what it leaves out, and is read only where a site allows it.

Core: company directory, offer collection, reading rules, matching, offer memory, report, operation. Further modules: offer archive, market radar.

## Module: Company directory
Source: existing radar/discover.py, existing data/companies
Built: knows which companies publish their offers on which recruiting site; adds new ones every week; accepts companies added by hand.
To settle: when a company leaves the directory; how the directory shows how much of the market it covers.

## Module: Offer collection
Source: existing radar/sources.py, existing radar/feeds.py
Built: reads the public offers of each known company and of ten job boards, and brings them into one form with title, place, link, date and text.
To settle: what happens when a source stops for weeks (F-1); reading every page of a long list (F-7); offers without a date (F-8); which sources to add, since the owner wants as many as possible (W-3) and every industry (W-11); the keys that two boards wait for (F-5) and the right address for Jooble (F-17); how to read all companies in time now that robots.txt is asked first (F-15); whether the slower pace for Teamtailor is enough (F-14).

## Module: Reading rules
Source: existing radar/http.py, existing AGENTS.md
Built: names itself, sends few requests at a time, waits when asked, leaves a site alone when it keeps refusing, and does not read what a site closes. Exceptions are listed with their reason.
To settle: the terms of use of each source, not only its robots.txt; who may decide an exception.

## Module: Matching
Source: existing radar/match.py, existing profile.toml, existing profiles/lab.toml
Built: decides by written rules whether an offer fits by role, topic, place, language and legal limits, and gives it a score. A second set of rules finds work that fits beside a current contract. More than one profile can be used, and each further one can be switched off; the laboratory search is off (D-2).
To settle: where the profile differs from the owner's words: contract type, clients from the United Kingdom and the United States, senior developer roles (F-16); the points and limits that Claude chose; how well it judges, measured on offers a person has marked; when the laboratory search (W-9) comes back, which waits for Polish job boards (D-2); settings that belong to one profile only (F-6).

## Module: Offer memory
Source: existing data/matches.json, existing radar/run.py
Built: remembers when an offer was first and last seen, calls it new for the whole first day, and joins the same offer from two sources.
To settle: when an offer counts as gone (F-4); whether the person can mark an offer as seen, unfit or applied for, and where such private marks could be kept, since this repository is public.

## Module: Report
Source: existing radar/run.py, existing reports
Built: one list for each profile with all new and open offers, parallel work first (D-1), the score, warnings, and a table of what was read.
To settle: how a list of about 200 offers stays easy to read; a warning when a source gives nothing (F-1, F-9); how the report reaches the person, who has to open it on GitHub today; its look on a phone.

## Module: Operation
Source: existing .github, existing trigger, existing radar/run.py
Built: runs twice a day and searches for companies once a week, saves the results, and tests every change.
To settle: telling somebody when a run fails (F-12); two runs at once (F-11); saving results so that the checks on the main branch can be required (F-13); how long reports and results are kept in a public repository.

## Module: Offer archive
Source: existing radar/lake.py
Built, but switched off: keeps every offer read and its changes over time.
To settle: the owner wants it (W-11); open are the storage and its keys, the cost, and the questions it has to answer (F-5).

## Module: Market radar
Source: existing market
Built as separate commands, run by hand: ranks companies from an open dataset, estimates how mature their Power BI use is, and drafts a brief for a person to check.
To settle: the owner wants all companies of 50 to 1,000 people, with facts, situation, contact and a brief for each (W-12); open are whether it belongs to this product or is its own, where its evidence comes from, the points Claude chose, and what the rules on personal data ask for when contacts are kept.
