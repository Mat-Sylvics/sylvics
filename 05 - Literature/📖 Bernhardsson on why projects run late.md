---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Technology
  - Logic
  - Business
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
  The essay offers a statistical explanation for something everyone in software knows and nobody budgets for. Bernhardsson looks at the **ratio** of actual time to estimated time for a task and observes that it is not spread evenly around one. A task can finish in half the time. It can also take ten times as long. It cannot take less than no time. The distribution of that ratio has a hard floor and a long right tail, and he models it as log-normal.

  The consequence is the insight. In such a distribution the **median and the mean are far apart**. People are, he argues, fairly good at estimating the median: about half of tasks come in under the estimate and half over. But a project is a *sum* of tasks, and sums are governed by the mean. The mean is pulled to the right by the few tasks that blow up. So a project built from individually fair estimates will still overrun, and by more as the uncertainty per task grows.

  He adds a second point: the total is dominated by the tasks with the widest uncertainty. One poorly understood item can outweigh a dozen well-understood ones, so the plan's risk lives where the plan is vaguest.
Permanent_Links:
  - "[[💎 My launch estimates ignore every launch I have seen]]"
  - "[[💎 Late projects are late by a multiple and not by a margin]]"
Top_Highlights:
  - highlight: Overruns are a ratio. A task is late by a factor and never by a fixed amount.
    notes: Changes the unit I think in. I had been padding by days.
  - highlight: An estimate can be right as a median and still far too low as an expectation.
    notes: The sentence that let me stop feeling stupid about February.
  - highlight: Add up skewed tasks and the total drifts towards the tail, because the blow-ups are never cancelled by the early finishes.
    notes: A task finishing in half the time saves little. One taking five times as long costs a great deal.
  - highlight: The few most uncertain tasks decide the project. The well-understood ones barely move it.
    notes: Look for the item nobody can describe.
  - highlight: With moderate uncertainty per task the mean lands well above the median, and it climbs steeply as uncertainty widens.
    notes: His figures. I reran them in a spreadsheet to believe them.
Source:
  - "[[📰 Why software projects take longer than you think]]"
syl-icon: 📐
Dashboard_Prefix: LITERATURE NOTE
created: 2025-02-22
updated: 2025-03-23
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. A blog essay from 2019 with a simulation attached. Read on Friday night and Saturday morning, 21 and 22 February, nine days after I recommended slipping the launch.*
>
> ## Why it mattered that week
>
> On 12 February I told a room that the Exceptions Inbox would not ship on the 18th. The new date was 11 March. I spent the following week asking how I had been so wrong, and the question assumed I had made *an error*, some single thing I should have caught.
>
> This essay reframes it. **My estimate was a decent median.** If we had run that project a hundred times, perhaps half would have made the 18th. I had reported the median as if it were a commitment.
>
> ## The model in three lines
>
> 1. Actual over estimated is skewed: floor at zero, long tail to the right.
> 2. People estimate the middle of that distribution.
> 3. Projects are sums, sums follow the mean, and the mean sits to the right of the middle.
>
> ## What I checked against my own work
>
> - The load test failing at a third of volume was **one item**, and it accounted for most of the slip. That is his second point.
> - I went back through the Halden launches I could find dates for. Every one was late. None was early. A floor and a tail.
> - It fits what Hale said in the lecture on base rates, which I had sat through on the evening of the failed test without connecting the two.
>
> ## Where I push back
>
> 1. **Log-normal is an assumption.** He fits it to a modest set of data and it fits well. That does not make it the law. The qualitative claim, skew with a long tail, is what I rely on.
> 2. **He treats tasks as independent.** Ours were not. When the load test failed, three other items slipped *because of it*. Correlated tasks make the tail fatter than his model says, so the essay if anything understates.
> 3. **It explains and does not prescribe.** Knowing the mean exceeds the median does not tell me what number to give Sales. My working answer: give a range, and say which end is the median.
>
> ## Where it went
>
> - [[📝 Issue 34 - The estimate I gave and the one I should have]], a week late, on this.
> - [[💎 Late projects are late by a multiple and not by a margin]].
> - [[💎 My launch estimates ignore every launch I have seen]], which needed [[📖 Kahneman on the planning fallacy]] a month later to be finished. Bernhardsson says why the inside view comes out low. Kahneman says what to use in its place.
> - Concept note: [[🧩 Planning fallacy]].
>
> ## The arithmetic
>
> My own check, in a spreadsheet on the Saturday. Ten tasks, each estimated at one week, each with the same skew.
>
> - **If overruns were symmetric:** total about ten weeks, give or take.
> - **With a long right tail:** the typical total was nearer fourteen to sixteen, and one run in ten went past twenty.
> - **With one very uncertain task among the ten:** that single task was most of the difference.
>
> Rough, and the exact figures depend on a spread I guessed. The shape did not depend on it.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Why software projects take longer than you think: a statistical model*, Erik Bernhardsson, 2019
> - Bernhardsson argues that : projects overrun because task durations are skewed, so honest per-task estimates add up to a total that is too low
> - by stating that : the ratio of actual to estimated time has a long right tail, people estimate its median, and a sum of such tasks is governed by the larger mean and dominated by the most uncertain items
