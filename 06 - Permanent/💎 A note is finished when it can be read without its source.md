---
AreaType:
  - Personal Growth
Cluster:
  - Knowledge
  - Communication
Topics:
  - Literature
  - Productivity
Status: 🌳 Mature
sylvics-up: "[[💎 0. Permanent Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - cards
  - sylvics-dashboard
  - preserve-scroll
Dashboard_Theme: Permanent
Header_Schema:
- color: '#06b6d4'
  icon: 🚦
  label: Status
  key: Status
  type: select
  options:
  - 🌰 Seed
  - 🌱 Developing
  - 🌳 Mature
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🪐
  label: Cluster
  key: Cluster
  type: multi_select
  options:
  - Law
  - Politics
  - Economics
  - Business
  - Technology
  - Science
  - Philosophy
  - Religion
  - Psychology
  - Sociology
  - History
  - Education
  - Personal Development
  - Health
  - Relationships
  - Communication
  - Strategy
  - Systems
  - Culture
  - Knowledge
  formula: ''
  folder: ''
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
- color: '#e5e7eb'
  icon: 🏷️
  label: Topics
  key: Topics
  type: multi_select
  options:
  - Productivity
  - Art
  - Literature
  - Society
  - Logic
  - Design
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🔗
  label: Connections
  key: Gravity
  type: formula
  options: []
  formula: "let inlinks = p.file?.inlinks?.length || 0;\nlet outlinks = p.file?.outlinks?.length || 0;\nlet score = inlinks + outlinks;\nlet color = \"#e5e7eb\";\nlet label = \"linked\";\nif (score < 2) { color = \"#ef4444\"; label = \"orphan\"; }\nelse if (score < 5) { color = \"#f59e0b\"; label = \"few links\"; }\nelse if (score >= 15) { label = \"hub\"; }\nelse if (score >= 10) { label = \"well linked\"; }\nlet html = `<div style=\"display: flex; flex-direction: column; align-items: center; justify-content: center; width: 100%; text-align: center; line-height: 1.1; margin-top: 4px;\">\n  <span style=\"font-size: 2.8em; font-weight: 900; color: ${color};\">${score}</span>\n  <span style=\"font-size: 0.55em; color: ${color}; opacity: 0.8; text-transform: uppercase; letter-spacing: 1px;\">${label}</span>\n</div>`;\nreturn { html, color };\n"
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📅
  label: Reviewed
  key: Last Opened
  type: date
  options: []
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
  - color: "#06b6d4"
    icon: 💎
    label: CORE ARGUMENT
    key: Synthesis
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🧱
    label: BUILT FROM
    key: Source
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🌍
    label: WHY IT MATTERS
    key: Implications
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🧭
    label: COMPASS
    key: ""
    type: compass
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🕸️
    label: CONNECTIONS
    key: ""
    type: neural_network
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
North_Upstream_Files:
  - "[[📖 Ahrens on notes that outlive projects]]"
  - "[[📖 Matuschak on evergreen notes]]"
West_Similar_Files:
  - "[[💎 Notes should be written for the person who has forgotten everything]]"
  - "[[💎 A system I keep rebuilding is a system I am not using]]"
Center_Mechanism: A note that leans on its source **borrows its meaning**, and the loan is called in when the source is forgotten. Writing it to stand alone forces me to state the claim and the reason, which is the same act as understanding it. The standing alone is the proof that I did.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[🧩 Literature and permanent notes]]"
  - "[[🕰️ My father's repair notebooks]]"
Last Opened: 2025-10-12
Implications: I write a permanent note **only when I can state the claim with the book shut**. If I cannot, it stays a literature note, which is an honest thing to be. On Sundays I read one old note cold and either finish it or demote it.
Source:
  - "[[📖 Ahrens on notes that outlive projects]]"
  - "[[📖 Matuschak on evergreen notes]]"
North_Upstream: "[[📖 Ahrens on notes that outlive projects]] for the idea that a note should outlive the project it came from. [[📖 Matuschak on evergreen notes]] for the properties that make one last: one idea, a claim for a title, written to be read cold."
West_Similar: "[[💎 Notes should be written for the person who has forgotten everything]] names the stranger, who is me. [[💎 A system I keep rebuilding is a system I am not using]] is what I did for six years in place of applying this test."
East_Opposite: "Not every note deserves it. A phone number, a quotation, the page where the good diagram is: these are pointers and should stay pointers. Finishing everything would be its own way of never finishing anything."
South_Downstream: "The working distinction in this vault is [[🧩 Literature and permanent notes]]. The original, and still the best example I own, is [[🕰️ My father's repair notebooks]]."
Action_Items:
  - text: Re-read one permanent note cold each Sunday
    completed: true
  - text: Demote the notes from system three that are only pointers
    completed: false
  - text: Photograph the 1998 notebook before it goes back to Mum
    completed: true
syl-icon: 📓
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-11
updated: 2025-05-04
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A note is done when someone who has never seen the source can read it and lose nothing. Until then it is a bookmark with opinions.
>
> Most of what I wrote in systems one to three fails this. *Good point about delays, see ch. 2.* Which point? Good for what? The note assumed a reader who still had the book open and the afternoon fresh. That reader existed for about a week.
>
> The test is easy to state and unpleasant to apply:
>
> 1. Close the source.
> 2. Read the note as a stranger would.
> 3. Ask whether it makes a claim, gives a reason, and stands up.
>
> If I have to reopen the book to understand my own sentence, the note recorded that I read something. What I understood is not in it.
>
> **My father's repair notebooks pass.** I read them again in May while clearing the spare room. Each entry has the date, the fault, the part, and what he would do differently next time. He was writing about a crane he could see from where he stood, and still he wrote every entry as if the reader had never met it. Twenty years on, the reader had not. I know nothing about slew bearings and I could follow every page.
>
> That is the standard, and it has little to do with length. His entries are four lines. They are finished because nothing in them points outside the page for its meaning.
>
> A consequence I did not expect: a finished note is harder to write and much easier to use. The cost moves to the front, where I still have the context to pay it.
>
> **Where I might be wrong.** The test rewards notes that sound complete, and I am good at sounding complete. A paragraph can read cleanly without its source and still be wrong about what the source said. Standing alone and being accurate are separate things.
>
> Dad's notebooks may also be a kinder example than they look. A fault and a part are concrete. Most of what I take notes on is argument, and an argument cut loose from its source loses its evidence along with its context.

```sylvics-view
EntityDashboardHero | {section: 1}
```
