---
type: belief
sylvics-up: "[[🧠 0. Beliefs Masterpage]]"
origin: |-
  Written on **16 February**, the Sunday after the slip, when I had spent a week being quoted numbers by people who wanted the launch to be ready. But it had been forming since two earlier moments.

  - **29 January**, [[☕ Pilot review with Kestrel Cargo]]: the list-length numbers landed, and the average was the least interesting thing on the slide.
  - **Rotterdam, 5 February.** Rafael said *show me Tuesday*, so I did, and Tuesday had 214 open exceptions per dispatcher before nine. The weekly mean had been hiding it.

  The course gave me the vocabulary a week or two at a time: [[00. Statistics for Product Decisions I Hub]].
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
  - sylvics-belief
core_premise: |-
  **A number opens the discussion. It does not close it.** Before I let one decide anything I want to know what it was counted from, how often that happens anyway, and how wide the spread is.

  An average without a spread is a rumour. A number without its base rate is a story: [[💎 A number without its base rate is a story]].
daily_application: |-
  - When someone quotes an average, I ask for Tuesday.
  - A result goes on a slide **as an interval**. On 8 May [[Bao Nguyen]] and I presented the triage test that way, and nobody asked whether it had *won*.
  - I say what would change my mind before I look.
  - In the newsletter: one number per issue, with where it came from.
  - At the gym, the logbook is a number I trust because I know exactly how it was produced.

  **Averages in the wild, later in the year:**

  - **10 July.** One-to-one. Asked for a number I did not have, and for once the honest answer was that nobody had counted.
  - **22 October.** Gideon's objection to the scorecard: an on-time percentage punishes the carrier who takes the hard lanes. He is right.
  - **18 November.** My own project. Hana found the confounded variable in the port delay data; my tidy difference was mostly the weather.
would_change_mind: Catching myself using the interval to avoid saying a date more than once a quarter. Then rigour is where I am hiding, and Joachim gets his point.
counter_argument: |-
  A decision still has to be made on a Thursday with the numbers available. *It depends on the interval* can be its own way of not committing, and I have watched careful people use rigour as a place to hide. Joachim was wrong about the launch, but he was right that at some point somebody has to say a date.

  The number is an argument. Somebody still has to win it.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#f472b6"
Header_Schema:
  - color: "#f472b6"
    icon: 🚦
    label: Status
    key: Belief_Status
    type: select
    options:
      - 🟢 Core
      - 🟡 Developing
      - 🟠 Challenged
      - 📦 Overcome / Discarded
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📓
    label: Days Observed
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let c = 0; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) c++; } return c + (c === 1 ? ' day' : ' days');"
    folder: ""
    hideZero: false
  - color: "#f59e0b"
    icon: ⚡
    label: Challenged
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let c = 0, o = 0; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) o++; if (x.paradigms_challenged && String(x.paradigms_challenged).includes(n)) c++; } return c ? c + ' of ' + o + (o === 1 ? ' day' : ' days') : (o ? 'None of ' + o : 'Not yet');"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Last Observed
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let last = ''; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) { const d = String(x.file.name).slice(0, 10); if (d > last) last = d; } } if (!last) return 'Not yet'; const m = window.moment(last, 'YYYY-MM-DD'); return m.isValid() ? m.format('DD MMMM YYYY') : last;"
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#f472b6"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 💡
    label: CORE PREMISE
    key: core_premise
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🌱
    label: WHERE IT CAME FROM
    key: origin
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔄
    label: DAILY APPLICATION
    key: daily_application
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🧪
    label: WHAT WOULD CHANGE MY MIND
    key: would_change_mind
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🗣️
    label: COUNTER-ARGUMENT
    key: counter_argument
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔎
    label: Evidence
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🕰️
    label: MEMORIES
    key: ""
    type: historical_evidence
    folder: 02 - Planning/1. ⚖️ Alignment/1. 🧬 Identity/4. 🕰️ Roots & Memories
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: true
  - color: "#f472b6"
    icon: 📓
    label: DAYS OBSERVED
    key: ""
    type: belief_evidence
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Belief_Status: 🟢 Core
Dashboard_Prefix: BELIEF
Dashboard_Prefix_Color: "#ec4899"
tags:
  - belief
syl-icon: 📊
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Belief - Numbers are an argument, not an answer Banner.png]]"
created: 2025-01-08
updated: 2025-11-18
demo: true
---

```sylvics-view
EntityDashboardHero
```
