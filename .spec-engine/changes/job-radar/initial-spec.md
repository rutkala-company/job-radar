# Initial specification

Written on 29 December 2026 from `input.md` alone. It names the modules and what each does, not how. Nobody approves it; it shows what to research. F-numbers are the faults in the input.

- **Built** describes what the product does today.
- **To settle** is what the full specification has to answer. Research comes first; only what it leaves open becomes a question to the owner.

**Purpose:** one person sees, every day and on one short list, the open offers that truly fit their written profile, with a link to each, and can trust that the list is complete, current and lawfully read.

Core: company directory, offer collection, reading rules, matching, offer memory, report, operation. Further modules: offer archive, market radar.

## Module: Company directory
Source: existing radar/discover.py, existing data/companies
Built: knows which companies publish their offers on which recruiting site; adds new ones every week; accepts companies added by hand.
To settle: when a company leaves the directory; how the directory shows how much of the market it covers.

## Module: Offer collection
Source: existing radar/sources.py, existing radar/feeds.py
Built: reads the public offers of each known company and of ten job boards, and brings them into one form with title, place, link, date and text.
To settle: what happens when a source stops for weeks (F-1); reading every page of a long list (F-7); offers without a date (F-8); which sources are worth keeping or adding; whether sources that need a key are wanted (F-5).

## Module: Reading rules
Source: existing radar/http.py, existing AGENTS.md
Built: names itself, sends few requests at a time, waits when asked, and does not read what a site closes. Exceptions are listed with their reason.
To settle: the terms of use of each source, not only its robots.txt; who may decide an exception; what to do with a source that keeps refusing.

## Module: Matching
Source: existing radar/match.py, existing profile.toml, existing profiles/lab.toml
Built: decides by written rules whether an offer fits by role, topic, place, language and legal limits, and gives it a score. A second set of rules finds work that fits beside a current contract. More than one profile can be used.
To settle: how well it judges, measured on offers a person has marked; whether the second profile is still wanted, and why it finds nothing (F-6); settings that belong to one profile only (F-6).

## Module: Offer memory
Source: existing data/matches.json, existing radar/run.py
Built: remembers when an offer was first and last seen, and joins the same offer from two sources.
To settle: when an offer counts as new (F-3) and when as gone (F-4); whether the person can mark an offer as seen, unfit or applied for, and where such private marks could be kept, since this repository is public.

## Module: Report
Source: existing radar/run.py, existing reports
Built: one list for each profile with new and open offers, the score, warnings, and a table of what was read.
To settle: showing or at least counting every fitting offer (F-2); a warning when a source gives nothing (F-1, F-9); how the report reaches the person, who has to open it on GitHub today; its look on a phone.

## Module: Operation
Source: existing .github, existing trigger, existing radar/run.py
Built: runs twice a day and searches for companies once a week, saves the results, and tests every change.
To settle: telling somebody when a run fails (F-12); two runs at once (F-11); saving results so that the checks on the main branch can be required (F-13); how long reports and results are kept in a public repository.

## Module: Offer archive
Source: existing radar/lake.py
Built, but switched off: keeps every offer read and its changes over time.
To settle: whether it is wanted, for which questions, and at what cost (F-5).

## Module: Market radar
Source: existing market
Built as separate commands, run by hand: ranks companies from an open dataset, estimates how mature their Power BI use is, and drafts a brief for a person to check.
To settle: whether it belongs to this product or is its own; where its evidence comes from; what the rules on personal data ask for when contacts are kept.
