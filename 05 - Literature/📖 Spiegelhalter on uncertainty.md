---
AreaType:
  - Personal Growth
ContentType: Literature
tags:
  - Science
  - Logic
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
  *Paraphrase, not quotation: chapters 7 to 9 of [[📕 The Art of Statistics]], with a look back at chapter 13.*

  Any number computed from a sample is one of many numbers we could have got. Spiegelhalter's question is how to say **how far off it might be**, and he answers it twice. The modern way is the **bootstrap**: treat the sample as a stand-in for the population, draw from it again and again with replacement, recompute the statistic each time, and see how much it wobbles. The spread of those results is the uncertainty, with no formula required. The older way reaches the same place through probability theory and the bell curve.

  Either route gives an **interval**. He is strict about what it means: the method captures the truth in 95 of 100 uses, which is not the same as a 95 percent chance for this one.

  And an interval only covers the luck of sampling. A biased sample gives a confident wrong answer.
Permanent_Links:
  - "[[💎 An interval is more honest than a point]]"
Top_Highlights:
  - highlight: Resample your own data with replacement many times; the variation between resamples estimates the variation between samples you never took.
    notes: Chapter 7. The first explanation of the bootstrap I could repeat to Bao without notes.
  - highlight: A margin of error belongs to every published estimate, and for small changes it is often larger than the change.
    notes: His example is a headline about unemployment falling by a few thousand when the margin was many times that. Most of my weekly movements are this.
  - highlight: A 95 percent interval describes how often the procedure is right over many uses, not the probability that this particular interval contains the truth.
    notes: The wrong sentence I used to say, now crossed out in the definition note.
  - highlight: Sampling error is the part we can calculate. Systematic error from who was asked and how is usually bigger and has no formula.
    notes: He suggests real polls err by roughly double their stated margin. Humbling for a dashboard.
  - highlight: Uncertainty should be communicated plainly and confidently, as part of the finding and not as an apology for it.
    notes: The thing I did by accident on 8 May.
Source:
  - "[[📕 The Art of Statistics]]"
syl-icon: 🎯
Dashboard_Prefix: LITERATURE NOTE
created: 2025-06-14
updated: 2025-11-30
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## The week I wrote this
>
> Exam on Tuesday. I finished the book last night, four days too late to be revision and exactly on time to understand what I had been doing in the exam. This morning I fitted the lamp in the office and wrote this at the new desk, which is the first note written there.
>
> ## Three chapters in plain terms
>
> **Chapter 7: how sure can we be.** Start with one survey sample. Pretend it is the whole population. Draw a new sample from it of the same size, putting each person back after drawing, so that some appear twice and some not at all. Compute the average. Repeat a thousand times. The thousand averages form a distribution, and the middle 95 percent of it is an interval. *Nothing in that paragraph needed a Greek letter.*
>
> **Chapter 8: probability.** The language for what might have happened. He admits it is hard and unintuitive, which I found consoling after a spring of Tuesdays.
>
> **Chapter 9: putting them together.** With probability theory, the same interval can be had from a formula: the estimate, plus or minus about two standard errors. The standard error shrinks with the square root of the sample size, so four times the data buys only half the width.
>
> ## What an interval is
>
> See [[🔤 Confidence interval]] for my wording. The short version:
>
> - Correct: *if we repeated this, 95 of 100 intervals built this way would contain the true value.*
> - Wrong, and what I said for years: *there is a 95 percent chance the true value is in here.*
>
> The difference sounded like pedantry until I had to explain a result to Hélène. The first sentence is a claim about my method. The second is a claim about the world that the method does not license.
>
> ## At work, before I had the words
>
> On 8 May I presented the triage test as a range and not as a single uplift. I did it because the point estimate looked too good and I did not trust it. The meeting was shorter and calmer than any result I have presented. Nobody asked *is it significant*. They asked what would narrow it.
>
> > [!note] Where I would press him
> > He is persuasive that intervals are more honest. He is quieter on what happens when the audience wants a number to put in a plan. The range I showed was heard by one person as its top end and by another as its bottom. An interval tells the truth and still needs a sentence from me about what to do with it. I think the honest order is: range first, then the middle, then what I would decide.
>
> ## What it produced
>
> [[💎 An interval is more honest than a point]].
>
> *Added 30 November:* a month of [[🧪 Report every metric with a range for a month]]. Every number in my weekly update has had a range. Two people have started asking for it when it is missing. Still running.
>
> ## Related notes
>
> - [[🔤 Confidence interval]]
> - [[🧪 Report every metric with a range for a month]]
> - [[📖 Spiegelhalter on asking a question of data]]
>
> ## Reading record
>
> - **Section read:** Chapters 7 to 9

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *The Art of Statistics*, chapters 7 to 9
> - Spiegelhalter argues that : every estimate from data should travel with a statement of how uncertain it is, and that this can be found by resampling as well as by theory
> - by stating that : bootstrap resampling shows how much a statistic would vary between samples, that a confidence interval is a claim about the procedure, and that calculated margins leave out systematic error
