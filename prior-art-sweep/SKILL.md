---
name: prior-art-sweep
description: Finds existing tools, libraries, services and prior art before anything is built or recommended, by running fixed search sweeps to saturation so a well-known fit is never missed. Use for any "find something that does X", "what are the alternatives to X", "is there a tool for", "prior art" or "compare options" request, and for the prior-art step of any workflow. Not for building, installing or configuring the chosen option, or for questions about one tool already picked.
license: Apache-2.0
compatibility: Works in any agent that reads Agent Skills; needs web search and page fetch for the sweeps, and reports which sweeps could not run without them.
metadata:
  version: "1.0.0"
  author: wlgitdev
---

# prior-art-sweep

A shortlist is only as good as the search behind it. The usual miss is stopping early: one listicle treated as the whole field, or the first good hit ending the search. This skill makes coverage a checklist, not a feeling.

## 1. Write the need before searching
- What it must do, in capabilities, not product names ("polls a tracker and starts an agent unattended", not the name of one product's bot).
- Kill criteria: licence, cost, hosting limits, privacy, anything that rejects a candidate outright.
- What it must fit: the protocols and interfaces the current setup already speaks (an API, a protocol, a file format, a tracker).

## 2. Run every sweep
Each sweep is its own set of queries, at least two phrasings each. Note the queries run.

| # | Sweep | Ask |
|---|---|---|
| a | Direct | The category in plain words, plus synonyms and the jargon names for it. |
| b | Lineage | For each strong fit: its forks, ports, reimplementations, "inspired by X", "alternative to X", other implementations of its spec. Repeat for every new strong fit. |
| c | Curated lists | Awesome-lists, directories, comparison pages. Open them and read the entries; seeing one in results is not reading it. |
| d | Registries | GitHub topics, pkg.go.dev, npm, PyPI, crates.io, Docker Hub, for the capability keywords. |
| e | Popularity | The most-starred or most-used projects in the category. Anything famous gets an explicit verdict, even a rejection. |
| f | Protocol | Tools that speak a standard the current setup already speaks. These fit without glue, even when they never name it. |
| g | Community | Forum and discussion threads: "what do you use for X", "X vs Y". |
| h | Named | Every tool the user or the conversation has mentioned. |

## 3. Stop only at saturation
- All of a to h run, and the last two sweeps added no candidate that passes the kill criteria.
- Never stop at the first good hit; that is when the lineage sweep starts.
- Never shortlist from one list or article. Aggregators are leads, not the field.

## 4. Check each candidate at its source
Read its own repo or docs, never memory or a review site: licence, latest release and its date, each must-have, each kill criterion. A point the source doesn't state is "unconfirmed", not assumed.

## 5. Judge without favourites
Rank only by the user's stated criteria. No preference for any vendor, including the one that built the assistant, unless the criteria justify it, and then say which criterion.

## 6. Report
1. **Shortlist:** a table with licence, fit to each must-have, maturity, verdict.
2. **Rejected:** every other candidate found, one line each with the reason. This shows the field was seen.
3. **Coverage:** which sweeps ran, how many queries, and what could not be checked. Say "complete for these sweeps", never just "complete".

If a sweep can't run (no web search or page fetch available), say which ones and why, and ask the user to run them. Never skip one silently.
