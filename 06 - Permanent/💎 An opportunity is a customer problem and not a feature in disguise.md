---
AreaType:
  - Business & Career
Cluster:
  - Business
  - Strategy
Topics:
  - Logic
Status: 🌱 Developing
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
  - "[[📖 Torres on opportunity trees]]"
West_Similar_Files:
  - "[[💎 Discovery is cheaper than delivery so do more of it]]"
  - "[[💎 An exception is information about the process and not a nuisance in it]]"
Center_Mechanism: A problem statement leaves the solution space **open** and a feature request closes it. Written as *they need X*, the choice of X has been made without evidence and nobody notices. Asking for three different answers forces the sentence back up a level, to the thing the customer is actually stuck on.
East_Opposite_Files: []
South_Downstream_Files:
  - "[[📝 Issue 46 - Opportunities are not features]]"
  - "[[📌 Draw the opportunity tree for scorecards]]"
Last Opened: 2025-11-06
Implications: |-
  Roadmap items now get written as **a person, a moment and a cost**. If I catch *needs a* followed by a noun we could build, I rewrite the line before it goes to planning. With Sam I ask the three-solutions question out loud. He finds it more annoying than I intended.

  **The test:** could three different solutions answer it?
Source:
  - "[[📖 Torres on opportunity trees]]"
North_Upstream: "[[📖 Torres on opportunity trees]]: outcome at the top, then opportunities, then solutions, then experiments, and the discipline of keeping the middle two layers apart."
West_Similar: "[[💎 Discovery is cheaper than delivery so do more of it]]: discovery aimed at a disguised feature only confirms it. [[💎 An exception is information about the process and not a nuisance in it]]: an exception also arrives looking like a nuisance to be removed, and is really a statement about the process."
East_Opposite: Sales would say, fairly, that a customer who names the feature and will sign for it has done my discovery for me. Sometimes the fastest route to the real problem is to build the thing asked for and watch what they do with it.
South_Downstream: Argued in public in [[📝 Issue 46 - Opportunities are not features]]. Applied, slowly, in [[📌 Draw the opportunity tree for scorecards]].
Action_Items:
  - text: Rewrite the roadmap items for scorecards as a person, a moment and a cost
    completed: true
  - text: Ask the three-solutions question with Sam on each new item
    completed: true
  - text: Finish the opportunity tree before any solution is costed
    completed: false
syl-icon: 🌲
Dashboard_Prefix: PERMANENT NOTE
created: 2025-09-14
updated: 2025-10-06
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> Half the opportunities on any roadmap I have written were features in disguise. *Customers need a dashboard for carrier performance* is not a customer problem. It is a dashboard, and the word *need* has been attached to it.
>
> The disguise matters because of what it closes off. A problem leaves the solution open, and a feature has already chosen it. Once the opportunity is written as *they need X*, every conversation that follows is about how to build X, and nobody asks whether X is the best answer or one of several. The decision has been made by grammar.
>
> My test is short. **Could three genuinely different solutions answer this?** If yes, it is an opportunity. If the only thing that satisfies the sentence is the feature named in it, it is a solution.
>
> - *Dispatchers need an e-mail digest.* One solution. Fails.
> - *A dispatcher cannot tell, before nine, which five of 214 exceptions will cost money today.* A digest would answer it. So would better ranking, or a rule that closes the harmless ones. Passes.
>
> The second sentence is longer and names a person, a moment and a consequence. That is usually how I can tell.
>
> I drew my first real opportunity tree this autumn, for the scorecards work, and the first draft had four branches that were all the same feature seen from different angles. Redrawing it took three days longer than planned, and the extra days were the useful part.
>
> Where it breaks down: some things are just features. A customer who asks for an export to a spreadsheet wants an export to a spreadsheet, and recasting it as an unmet need is a way of wasting her afternoon. The test is for the top of the tree. This note sits in [[05. 📦 Product & Operations]], next to [[💎 An exception is information about the process and not a nuisance in it]]: both refuse to take the first description of a problem at its word.

```sylvics-view
EntityDashboardHero | {section: 1}
```
