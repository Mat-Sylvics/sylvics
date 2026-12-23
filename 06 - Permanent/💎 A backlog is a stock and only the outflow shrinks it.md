---
AreaType:
  - Business & Career
Cluster:
  - Systems
  - Business
Topics:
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
  - color: "#06b6d4"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - 🌰 Seed
      - 🌱 Developing
      - 🌳 Mature
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#a78bfa"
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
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
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🔗
    label: Connections
    key: Gravity
    type: formula
    options: []
    formula: |
      let inlinks = p.file?.inlinks?.length || 0;
      let outlinks = p.file?.outlinks?.length || 0;
      let score = inlinks + outlinks;
      let color = "#e5e7eb";
      let label = "linked";
      if (score < 2) { color = "#ef4444"; label = "orphan"; }
      else if (score < 5) { color = "#f59e0b"; label = "few links"; }
      else if (score >= 15) { label = "hub"; }
      else if (score >= 10) { label = "well linked"; }
      let html = `<div style="display: flex; flex-direction: column; align-items: center; justify-content: center; width: 100%; text-align: center; line-height: 1.1; margin-top: 4px;">
        <span style="font-size: 2.8em; font-weight: 900; color: ${color};">${score}</span>
        <span style="font-size: 0.55em; color: ${color}; opacity: 0.8; text-transform: uppercase; letter-spacing: 1px;">${label}</span>
      </div>`;
      return { html, color };
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Reviewed
    key: Last Opened
    type: date
    options: []
    formula: ""
    folder: ""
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
  - "[[📖 Meadows on stocks, flows and delays]]"
West_Similar_Files:
  - "[[💎 A bottleneck sets the pace for everything upstream of it]]"
  - "[[💎 Working memory holds a handful of things so the list must hold the rest]]"
Center_Mechanism: A stock has a level. Flows change the level; sorting does not. A backlog's only outflows are completion and deletion, so any activity that is neither leaves the load where it found it, however much effort it took.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 42 - Your backlog is a stock, not a list]]"
  - "[[📐 Little's law]]"
  - "[[📂 Merge the Exceptions and Tracking roadmaps]]"
Last Opened: 2025-12-07
Implications: |-
  - In planning I ask for **two numbers before any ranking**: what came in last month and what went out.
  - Every grooming session ends with deletions, or it was a reading group.
  - I stopped calling a sorted backlog *under control*.
Source:
  - "[[📖 Meadows on stocks, flows and delays]]"
North_Upstream: A stock changes only through its flows. Everything here is that sentence applied to a product team.
West_Similar: "[[💎 A bottleneck sets the pace for everything upstream of it]] says where the outflow is throttled. [[💎 Working memory holds a handful of things so the list must hold the rest]] says why a list this long stops being a list at all."
East_Opposite: Order is not nothing. When items differ a hundredfold in value, draining quickly in the wrong order is its own waste, and a good ranking is what makes a small outflow count.
South_Downstream: "It became the issue that travelled, a way to put numbers on the queue with [[📐 Little's law]], and the first rule of the merged roadmap: delete before ranking."
Action_Items:
  - text: Add inflow and outflow counts to the monthly planning page
    completed: true
  - text: Delete everything untouched for twelve months before the merge
    completed: true
  - text: Try the same count on the reading pile
    completed: false
syl-icon: 🛁
Dashboard_Prefix: PERMANENT NOTE
created: 2025-01-13
updated: 2025-08-10
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> A backlog is not a list of things to do. It is a quantity, like water in a bath, and it obeys the rule every quantity of that kind obeys: its level changes only through what flows in and what flows out. **Reordering is not a flow.** A prioritisation session moves items up and down inside the bath and leaves the water exactly where it was.
>
> This explains a feeling I had for years and could not name. The Monday after a careful grooming session, the backlog is better sorted and precisely as heavy. We worked on it for two hours and did nothing to it.
>
> Only two taps matter. One is the inflow, which I rarely control, because customers and colleagues are entitled to ask. The other is the outflow, and it has two outlets: **finishing an item, or deleting it.** Deleting is the one people forget, and it is the cheap one. An item nobody has touched in a year is not waiting. It has already been decided against, and only the record disagrees.
>
> My proof arrived in the summer. When the Exceptions and Tracking teams merged we inherited two backlogs, and the instinct in the room was to interleave them into one well-ordered list. We deleted first and ranked what survived, and the merged list came out lighter than any amount of ranking could have made it.
>
> The same arithmetic runs my reading pile, the itch list and a dispatcher's screen at nine in the morning. If the level bothers me, the question is never *what comes first*. It is *what leaves, and how fast*.
>
> **Where I might be wrong.** Some stocks **should** be high. A long list of ideas costs nothing as long as nobody mistakes it for a promise; my claim is about backlogs people feel as debt.
>
> And the bath has a flaw as a picture: water is all alike, and backlog items are not. One item can be worth the rest together, which is the case a pure flow view cannot see.

```sylvics-view
EntityDashboardHero | {section: 1}
```
