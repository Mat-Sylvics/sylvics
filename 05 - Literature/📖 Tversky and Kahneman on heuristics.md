---
ContentType: Literature
tags:
  - Psychology
  - Logic
  - Science
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
sylvics-fullscreen: true
sylvics-up: "[[📖 0. Literature Masterpage]]"
Dashboard_Theme: Literature
Header_Schema:
  - color: "#c026d3"
    icon: 🚦
    label: Status
    key: Literature_Status
    type: select
    options:
      - 📥 Inbox
      - 🟡 Processing
      - 🟢 Processed
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Topics
    key: tags
    type: multi_select
    options:
      - Philosophy
      - Psychology
      - Technology
      - Productivity
      - Business
      - Science
      - History
      - Art
      - Literature
      - Society
      - Logic
      - Design
    formula: ""
    folder: ""
    hideZero: false
  - color: '#a78bfa'
    icon: 🧭
    label: Life areas
    key: AreaType
    type: multi_select
    options:
    - Health
    - Relationships & Social
    - Business & Career
    - Finances
    - Home & Environment
    - Personal Growth
    - Recreation
    - Spirituality & Meaning
    formula: ''
    folder: ''
    hideZero: false
  - color: "#e5e7eb"
    icon: 💎
    label: Permanent Notes
    key: Became
    type: formula
    options: []
    formula: |
      if (!dv || !p || !p.file) return '--';
      let seen = {};
      let n = 0;
      try {
        let own = Array.isArray(p.Permanent_Links) ? p.Permanent_Links : (p.Permanent_Links ? [p.Permanent_Links] : []);
        for (let l of own) {
          let name = String((l && l.path) ? l.path : l).replace(/\[\[|\]\]/g, "").split("|")[0].split("/").pop().replace(/\.md$/, "");
          if (name && !seen[name]) { seen[name] = true; n++; }
        }
        let cited = dv.pages('"06 - Permanent"').where(x => String(x.Source || "").includes(p.file.name));
        for (let x of cited) {
          let name = x.file.name;
          if (name && !seen[name]) { seen[name] = true; n++; }
        }
      } catch (e) {}
      if (n === 0) return { html: "None yet", color: "#f59e0b" };
      return n === 1 ? "1 note" : n + " notes";
    folder: ""
    hideZero: false
Dashboard_Layout:
- color: '#c026d3'
  icon: 📋
  label: Overview
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 📚
  label: SOURCE
  key: Source
  type: vault_links
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 💎
  label: PERMANENT NOTES
  key: Permanent_Links
  type: link_list
  folder: 06 - Permanent
  options: []
  options2: []
  width: 50%
  hideZero: true
  allowCreate: true
  addLabel: + Link a permanent note
- color: '#c026d3'
  icon: 🧵
  label: SYNTHESIS
  key: Synthesis
  type: textarea
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  autoHeight: true
- color: '#c026d3'
  icon: ✨
  label: KEY IDEAS
  key: Top_Highlights
  type: sylvics_highlights
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🔗
  label: Links
  key: ''
  type: tab_marker
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🕸️
  label: CONNECTIONS
  key: ''
  type: neural_network
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🔗
  label: LINKED FROM
  key: ''
  type: linked_from
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  notInText: true
- color: '#c026d3'
  icon: ⏹️
  label: END OF TABS
  key: ''
  type: end_tabs
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 📝
  label: READING NOTES
  key: Literature_Notes
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
- color: '#c026d3'
  icon: 🗣️
  label: IN SHORT
  key: In_Short
  type: canvas_break
  folder: ''
  options: []
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
Literature_Status: 🟢 Processed
Synthesis: |-
  *Paraphrase, not quotation: the whole paper, [[🔬 Judgment under Uncertainty - Heuristics and Biases]].*

  The paper says that people judge probability with a few mental shortcuts, which work well enough most of the time and fail in predictable directions. It names three.

  **Representativeness**: we judge how likely something is by how much it *resembles* our picture of the category. This makes us ignore how common the category is, treat small samples as if they were large, and expect chance to look tidy.

  **Availability**: we judge frequency by how easily examples come to mind, so the recent, the vivid and the personal count for too much.

  **Anchoring**: we start from whatever number is present, relevant or not, and adjust too little.

  The sting is at the end. Trained people show the same biases when they reason intuitively, and nobody notices, because no one keeps score of their own probability judgements.
Permanent_Links:
  - "[[💎 A number without its base rate is a story]]"
Top_Highlights:
  - highlight: Told that a group is 70 percent lawyers or 70 percent engineers, people use that number correctly, until they are given a personality sketch. Even a worthless sketch makes them drop it.
    notes: "Representativeness. The origin of my [[🔤 Base rate]] note. Information that feels specific switches off information that is merely true."
  - highlight: A small hospital will have far more days with over 60 percent boys than a large one, and most people say the two are about equal.
    notes: Insensitivity to sample size. Our smallest customers always top both ends of every ranking.
  - highlight: People estimated the share of African countries in the United Nations higher or lower depending on a number from a wheel they had just watched spin.
    notes: Anchoring. The first date said aloud in a planning meeting is that wheel.
  - highlight: A long chain of likely steps is judged more probable than it is, and a risk made of many small independent chances is judged less probable than it is.
    notes: This one is the launch. Twelve things that were each 95 percent.
  - highlight: Statistically trained researchers made the same errors on intuitive problems.
    notes: No exemption for the course, then.
Source:
  - "[[🔬 Judgment under Uncertainty - Heuristics and Biases]]"
syl-icon: 🎲
Dashboard_Prefix: LITERATURE NOTE
created: 2025-02-16
updated: 2025-02-24
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Why I am reading a 1974 paper on a Sunday
>
> It is the set reading for the probability lectures, and the response is due on the 25th: [[📌 Statistics I - Reading response - Heuristics and biases]]. It is also the week after I recommended the slip, and I read it with rather more attention than Hale intended.
>
> ## The three heuristics, with what each one costs
>
> **Representativeness**
> - Ignores prior probability (the lawyers and engineers).
> - Ignores sample size (the two hospitals).
> - Misreads chance: after a run of reds, black feels due.
> - Ignores predictability: a glowing description produces a glowing forecast, however unreliable the description.
> - Misses regression: they use the flight instructors here, years before the book.
>
> **Availability**
> - What is easy to retrieve seems frequent.
> - What is easy to imagine seems likely.
> - Things that go together in memory seem to go together in the world.
>
> **Anchoring**
> - Adjustment from a starting number stops too soon.
> - The same people who multiplied from the large end of a sequence guessed far higher than those who started from the small end.
> - Conjunctions are overrated, disjunctions underrated.
>
> ## The one that describes February
>
> > [!note] Conjunctive events
> > The plan for 18 February needed the load test to pass **and** the migration to run **and** support to be trained **and** the release notes signed off **and** several other things. I would have given each of them nine chances in ten or better. I never multiplied. Ten steps at nine in ten is about one in three. The paper says people anchor on the probability of a single step and do not adjust enough for the chain. That is a description of my slide.
>
> ## Where I would push back
>
> - Every experiment is a puzzle designed to trip the heuristic. The paper says the shortcuts are **usually useful** and then shows only the failures. A reader could leave thinking intuition is worthless, which the authors do not claim.
> - The subjects are students answering questions with nothing at stake. I would like to know how much the effects shrink when it is someone's own money or their own shipment.
>
> ## For work
>
> How often does an exception of a given type resolve itself if nobody touches it? That is a base rate, we have the data, and nobody has ever looked. Until we do, every triage rule is a story.
>
> ## What it produced
>
> [[💎 A number without its base rate is a story]], this afternoon.
>
> *Added 24 February:* response handed in a day early. 600 words, and the hospital problem is in it.
>
> ## Reading record
>
> - **Read for:** the course

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Judgment under Uncertainty: Heuristics and Biases* (1974), the whole paper
> - Tversky and Kahneman argue that : people estimate probabilities with a few simple heuristics that are economical and usually adequate, and that produce systematic, predictable errors
> - by stating that : representativeness leads us to neglect base rates and sample size, availability ties frequency to ease of recall, and anchoring biases estimates toward arbitrary starting points, in experts as well as laypeople
