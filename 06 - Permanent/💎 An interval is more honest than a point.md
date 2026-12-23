---
AreaType:
  - Personal Growth
Cluster:
  - Science
  - Communication
Topics:
- Design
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
  - "[[📖 Spiegelhalter on uncertainty]]"
West_Similar_Files:
  - "[[💎 A significant result is not the same as a true one]]"
  - "[[💎 A chart is an argument and can be cross-examined]]"
Center_Mechanism: An estimate from a sample is one draw from a spread of values the data are compatible with. The point summarises the centre and hides the spread. Stating the spread lets the listener test the decision against the plausible extremes.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 50 - An interval is a kindness]]"
  - "[[🧪 Report every metric with a range for a month]]"
  - "[[🔍 Show carrier scores as ranges, not ranks]]"
Last Opened: 2025-12-21
Implications: |-
  **Range first, then the middle**, in speech and on slides. If I cannot give a range, I say that the number is a count and not an estimate, or that I do not know how wide it is.

  *Tested on: the triage readout, 8 May.*
Source:
  - "[[📖 Spiegelhalter on uncertainty]]"
North_Upstream: Intervals and resampling explained in plain terms, and the argument that saying what is not known is part of the result.
West_Similar: "An interval is the cure for the false verdict in [[💎 A significant result is not the same as a true one]], and it is one honest answer to the first question in [[💎 A chart is an argument and can be cross-examined]]."
East_Opposite: People act on one number. Hand an executive a range and she will take the middle, or the end she prefers, and I will have added a step without changing the decision.
South_Downstream: An issue, a month-long experiment at work, and the idea that carrier scores should be shown as ranges.
Action_Items:
  - text: Present the triage readout as an interval
    completed: true
  - text: Report every metric with a range through November
    completed: true
  - text: Mock up a scorecard row with a range bar where the rank was
    completed: false
syl-icon: 📏
Dashboard_Prefix: PERMANENT NOTE
created: 2025-05-08
updated: 2025-11-30
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A single number claims more than I know. Suppose I say that triage time fell by 18 percent. It sounds like a measurement. What I have is an estimate from a sample, and the truthful version is something like *between 6 and 30 percent, most likely near 18*. The point is the middle of the range with the range cut off. **Reporting only the point is a small lie of omission**, and it is the listener who pays for it, by deciding as though I were certain.
>
> So the order matters: the range first, then the middle. If I say eighteen and add the caveat, the eighteen is already in the room and the caveat is heard as modesty. If I say six to thirty, people do the right thing unprompted. They ask whether six would still be worth it.
>
> That question is the whole use of an interval. It turns *is it good* into **would the decision change anywhere inside this range**. If not, decide and move on; the uncertainty is real and irrelevant. If so, the width tells me what more data would buy.
>
> I first did this properly on 8 May, presenting the triage test as an interval where the template wanted a win. The discussion that followed was about the decision and not about me.
>
> There is a kindness in it too. A range tells the next person how hard they may lean on my number. A carrier scored on six loads and one scored on six hundred should not appear as two equally confident ranks.
>
> Where it fails: an interval covers sampling error only. It says nothing about a biased sample or the wrong measure, and a tidy range can make a bad number look more trustworthy than it is.

```sylvics-view
EntityDashboardHero | {section: 1}
```
