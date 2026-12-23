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
  *Paraphrase, not quotation: [[🔬 The ASA Statement on p-Values]], the statement and its short commentary.*

  In 2016 the American Statistical Association did something it had not done before: it issued a formal statement on how one specific tool should be used. The tool was the p-value, and the reason was that a generation of researchers had turned a threshold of 0.05 into a machine for deciding what is true.

  The statement is six principles. A p-value says how **incompatible the data are with a stated model**. It is **not** the probability that the hypothesis is true, or that chance produced the result. Decisions should **not rest on whether it crosses a line**. Honest inference needs **everything that was tried** to be reported. It does not measure the **size or importance** of an effect. And alone, it is **weak evidence**.

  One thing it is, and five warnings about what it is not. Nothing in it is new. That is what makes it damning.
Permanent_Links:
  - "[[💎 A significant result is not the same as a true one]]"
Top_Highlights:
  - highlight: A p-value measures how surprising the data would be if a particular model, usually *no effect*, were correct.
    notes: Principle 1. The only positive definition in the document.
  - highlight: It is not the probability that the hypothesis is true.
    notes: Principle 2. The misreading I held, confidently, until this spring.
  - highlight: A conclusion should not turn on whether p falls on one side of a threshold.
    notes: Principle 3. 0.049 and 0.051 are the same evidence.
  - highlight: Reporting only the analyses that passed makes the reported p-values uninterpretable.
    notes: Principle 4. If I looked at twelve metrics I must say twelve.
  - highlight: A tiny p-value can come with a trivial effect, and a large one with an important effect measured badly.
    notes: Principle 5. Significance is not size.
  - highlight: On its own, a p-value near 0.05 is only weak evidence against the null.
    notes: Principle 6. Read with Ioannidis, this is the arithmetic of last week's table.
Source:
  - "[[🔬 The ASA Statement on p-Values]]"
syl-icon: 🔢
Dashboard_Prefix: LITERATURE NOTE
created: 2025-05-11
updated: 2025-10-06
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> ## Read twice
>
> Once yesterday, once this morning with a pencil. It is short, careful and oddly tense: a committee document in which every sentence has clearly been fought over.
>
> ## The six, as I would say them at work
>
> 1. **What it is.** A measure of how badly the data fit the assumption that nothing is going on.
> 2. **Not the chance I am right.** It is computed *assuming* the null. It cannot also be the probability of the null.
> 3. **Not a verdict.** A line at 0.05 is a convention, and a business decision needs costs, context and prior knowledge as well.
> 4. **Not valid if I went fishing.** Every comparison I ran, every end date I tried, belongs in the report.
> 5. **Not a size.** Enough data makes anything significant.
> 6. **Not enough.** Give the estimate, the interval, and the reasoning.
>
> My own three-line version is at [[🔤 p-value]].
>
> ## Where 0.05 came from
>
> [[🏛️ Ronald Fisher]] suggested one in twenty in the 1920s as a convenient level at which a result deserved a second look. A rule of thumb for an experimenter deciding whether to repeat a trial. It was never meant as the gate between true and false, and the statement is largely an attempt to return it to that modest job.
>
> ## What the statement does not do
>
> > [!note] It tells me what to stop and not what to start
> > The six principles are five prohibitions and a definition. The closing section lists alternatives in one paragraph (intervals, Bayesian methods, and others) and endorses none. I understand why a society of statisticians could not agree on a replacement. As a practitioner I am left holding a tool I have been told not to lean on, and a result I still have to report on Thursday.
>
> My working answer, for now: report the **estimate and its interval** first, mention the p-value if asked, and say out loud how many things I looked at. That is principles 3 to 6 in one habit.
>
> - It is also written for researchers. *Business or policy decisions* appear in principle 3 and nowhere else. The pressures on a product team (ship or not, this quarter) are different from the pressure to publish, though they bend the same way.
>
> ## With last week's reading
>
> [[📖 Ioannidis on false findings]] gives the mechanism: why a significant result can be probably false. This gives the grammar: what the number means in the first place. Between them I could finally finish [[💎 A significant result is not the same as a true one]], this afternoon.
>
> *Added 6 October:* handed in [[📌 Statistics II - Reading response - What a p-value is not]]. Writing 600 words on it five months later was harder than writing this note, which says something about how much I had kept.
>
> ## Related notes
>
> - [[🔤 p-value]]
> - [[🏛️ Ronald Fisher]]
> - [[📌 Statistics II - Reading response - What a p-value is not]]
> - [[📖 Ioannidis on false findings]]
>
> ## Reading record
>
> - **Times read:** twice

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *The ASA Statement on p-Values: Context, Process, and Purpose* (2016)
> - Wasserstein and Lazar, for the association, argue that : the p-value is a narrow and widely misused measure, and that scientific and practical conclusions should not be reduced to whether it passes a threshold
> - by stating that : it measures the incompatibility of data with a model and nothing more: not the truth of a hypothesis, not the size of an effect, and not, alone, good evidence
