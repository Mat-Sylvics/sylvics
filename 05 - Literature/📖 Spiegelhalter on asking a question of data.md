---
AreaType:
  - Personal Growth
ContentType: Literature
tags:
  - Science
  - Logic
  - Society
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
  *Paraphrase, not quotation: the introduction and chapter 1 of [[📕 The Art of Statistics]].*

  Spiegelhalter opens with a murder case, not a formula: a family doctor who killed patients for years. The questions are human ones. How many? Could it have been spotted sooner? Neither can be answered by calculation until someone has decided **what to count and what to compare it with**.

  That is his point about the whole subject. Statistics is a cycle of five stages, which he borrows from school teaching in New Zealand: **problem, plan, data, analysis, conclusion**. The arithmetic everyone fears is the fourth. Most of what goes wrong goes wrong in the first three: a vague question, a careless measure, data collected for another purpose.

  Chapter 1 adds that the same finding can be **framed** to alarm or to soothe. A survival rate and a death rate are one number.

  The evidence against the doctor was a comparison: his patients against other doctors' patients.
Permanent_Links:
  - "[[💎 Evidence persuades when it compares]]"
Top_Highlights:
  - highlight: The cycle is problem, plan, data, analysis, conclusion, and then usually back to a better problem.
    notes: PPDAC. I have been starting at D for ten years.
  - highlight: Turning the world into data means deciding what counts as one of the thing, and that decision is a judgement.
    notes: "His tree-counting example: first define a tree. Ours: first define an exception."
  - highlight: A death rate of 2 percent and a survival rate of 98 percent are the same fact and do not feel like it.
    notes: Chapter 1. Every status report I write chooses a frame.
  - highlight: The doctor's guilt showed in data only when his patients' deaths were set beside those of comparable practices, by time of day.
    notes: Other doctors' patients died at all hours. His died in the early afternoon. A comparison did that, not a total.
  - highlight: Data are almost always an imperfect measure of what we care about.
    notes: The gap between *tickets closed* and *problems solved*, again.
Source:
  - "[[📕 The Art of Statistics]]"
syl-icon: 🔄
Dashboard_Prefix: LITERATURE NOTE
created: 2025-06-01
updated: 2025-06-10
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Why the first chapter gets a note of its own
>
> I started the book on Tuesday as revision and expected to skim to the chapters on intervals. I have been stuck on the first thirty pages all week, because they describe the part of the work I skip.
>
> ## The cycle
>
> 1. **Problem.** What do we actually want to know, and for what decision?
> 2. **Plan.** What would we need to measure, on whom, and how?
> 3. **Data.** Collect it, clean it, find out how it was really gathered.
> 4. **Analysis.** Tables, charts, models.
> 5. **Conclusion.** What it means, how sure we are, what we do next.
>
> He uses the cycle to organise case after case. The murders. Children's heart surgery at an English hospital in the 1990s, where the question *was this unit worse* turned on which operations to count and which hospitals to compare with.
>
> ## My own record, held against it
>
> | Stage | What I usually do |
> |---|---|
> | Problem | *Can we get the numbers on triage* |
> | Plan | None |
> | Data | Whatever Bao can export by Thursday |
> | Analysis | A chart |
> | Conclusion | The one I had on Monday |
>
> That is unfair to Bao and fair to me.
>
> ## The comparison is the evidence
>
> The thread through his opening cases is that a number on its own says nothing. The doctor's death certificates were unremarkable one at a time. The pattern appeared when they were laid against other doctors'. The heart unit's results meant something only next to other units'.
>
> This is what [[Adaeze Nwosu|Adaeze]] keeps saying about [[🏛️ Florence Nightingale]]: the diagrams of army deaths worked because they put disease **beside** wounds, month by month, and the difference in area did the persuading. Adaeze has told me to read Snow on cholera next for the same reason.
>
> > [!note] One reservation
> > PPDAC is drawn as a neat loop. In my job the *problem* is handed over already phrased by someone senior, and re-opening it costs political capital the diagram does not show. He is writing as a statistician who gets consulted. I would like the version for someone who is told the conclusion first.
>
> ## For the exam
>
> [[📌 Statistics I - Final exam]] is on the 10th. Hale's long questions all have this shape: a scenario, some data, *what would you conclude*. I am going to write P, P, D, A, C down the margin before touching a calculation.
>
> ## What it produced
>
> [[💎 Evidence persuades when it compares]] is not written yet. I have the claim and one example. I want a second before I commit. *Added 7 June:* Snow supplied it.
>
> *Added 10 June:* wrote the five letters in the margin of the long question before touching the numbers. It took a minute and it was worth it.
>
> ## Questions it left me with
>
> - What is the **problem** behind the Carrier-level numbers people keep asking me for? I have never asked.
> - If the comparison is the evidence, what is the fair comparison for the Exceptions Inbox: last year, or customers without it?
> - How do I re-open a question that arrived as a conclusion without it sounding like a refusal?
>
> ## People in this note
>
> - [[Adaeze Nwosu]]
> - [[🏛️ Florence Nightingale]]

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *The Art of Statistics*, introduction and chapter 1
> - Spiegelhalter argues that : statistical work is a cycle that starts from a problem, and that the stages before the analysis decide whether the analysis can mean anything
> - by stating that : definitions, measurement and the choice of comparison are judgements made before any calculation, and that the same result can be framed to opposite effect
