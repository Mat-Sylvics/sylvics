---
AreaType:
  - Business & Career
ContentType: Literature
tags:
  - Literature
  - Society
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
  Orwell's essay makes a claim about cause that runs both ways: language becomes ugly and inexact because our thoughts are careless, and **the slovenliness of the language then makes careless thought easier**. A writer who reaches for a phrase that is already assembled does not have to work out what they mean. The phrase does it for them, and to that extent thinks for them.

  He sorts the ready-made material into kinds. *Dying metaphors*: images so worn that nobody pictures them, used because they save the effort of inventing one. *Padding around the verb*: a simple verb swapped for a phrase built on a general-purpose one, usually in the passive. *Pretentious diction*: the long borrowed word chosen to sound impartial or learned. *Meaningless words*: terms of approval or blame that no longer point at anything.

  Against this he sets a writer who, for each sentence, asks what they are trying to say, what words will express it, what image will make it clearer, and whether the image is fresh enough to work. Then six short rules, the last of which tells you to break the other five sooner than write something ugly.
Permanent_Links:
  - "[[💎 Clutter is a failure of thinking before it is a failure of style]]"
Top_Highlights:
  - highlight: A stock phrase saves you the trouble of thinking, and partly conceals your meaning even from yourself.
    notes: The core. Jargon as an anaesthetic.
  - highlight: Stale metaphors are used without being seen, which is why they get mixed.
    notes: If I cannot picture it, I should not write it.
  - highlight: He rewrites a famous biblical verse in modern committee prose to show what is lost.
    notes: "The best demonstration in the essay: every concrete noun gone."
  - highlight: Prefer the short word, the active verb, the everyday term, and cut what can be cut.
    notes: Rules two to five, compressed and in my words.
  - highlight: He admits that he has probably committed the same faults in the essay itself.
    notes: He has. I count several passives. It makes me like him more.
Source:
  - "[[📰 Politics and the English Language]]"
syl-icon: 🪶
Dashboard_Prefix: LITERATURE NOTE
created: 2025-11-16
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> *Paraphrase, not quotation. First read at university. Reread on 15 and 16 November because Zinsser kept pointing at it. The essay's examples come from the public arguments of 1946. I am keeping only what it says about sentences.*
>
> ## Reading it the week I read it
>
> The promotion answer came on Friday the 14th. The feedback was kind, and it was written in a dialect I know well and partly speak. I am not going to copy any of it here. But I went through my own promotion case afterwards with Orwell's list beside me, and **the worst offender in the file was me**: a paragraph about *driving alignment across stakeholders* that I could not have drawn a picture of.
>
> ## His four kinds, with my own examples
>
> - **Dead metaphor:** *low-hanging fruit*, *moving the needle*. Nobody sees fruit.
> - **Verbal padding:** *make a determination regarding* for *decide*.
> - **Pretentious diction:** *utilise*, *leverage* as a verb, *learnings*.
> - **Words with nothing behind them:** *delight* in a product spec. My oldest grievance, now with a citation.
>
> ## Why it is more than a style guide
>
> Because of the loop. Vague phrasing lets me avoid deciding, and having avoided deciding, I have only vague phrases. That is the same mechanism as [[📖 Zinsser on clutter]], and Orwell adds where the phrases come from: they arrive **prefabricated**, from the room I work in. The two notes together produced [[💎 Clutter is a failure of thinking before it is a failure of style]].
>
> ## Objections
>
> 1. **His history is thin.** He implies English was once clear and has decayed. Every generation has said so.
> 2. **The rules are too absolute** and he breaks them, which he knows. The sixth rule is the honest one.
> 3. **Never use a foreign or technical word** would end my job. *Exception*, *kanban*, *confidence interval* are terms of art and nothing shorter means the same. The test should be whether the reader shares the term.
> 4. A fresh metaphor on every page would be exhausting. Some dead ones are simply words now.
>
> ## Kept as
>
> The axiom [[⚓ Say the plain thing]], written today: clarity as something owed to the reader, not a decoration. And one more line in the strategy of [[♦️ Writing clearly]].
>
> ## Reading record
>
> - **Reading:** Second reading. The first was at university.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> - In : *Politics and the English Language*, George Orwell, 1946
> - Orwell argues that : careless language and careless thought feed each other, and that the cycle can be broken sentence by sentence
> - by stating that : ready-made phrases, worn metaphors, padded verbs and inflated words let a writer avoid deciding what they mean, and that choosing each word and image deliberately restores the thinking
