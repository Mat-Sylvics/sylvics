---
sylvics-fullscreen: true
sylvics-up: "[[2. Cognitive Processing]]"
tags:
  - processing
Type: Self-Reflection
Date: 2025-07-13
Breakthrough: false
Mood_Before: 4
Mood_After: 5
Trigger: |-
  Sunday. No single thing. A week of heat, 34 degrees in the flat, [[Jonas Reuter]] at the studio again for the competition, and a one-to-one on Thursday in which [[Katarina Brandl]] asked for numbers I did not have. None of these is a reason. I worked every day and could not tell you on what.

  I am writing this to name it accurately, because I noticed I was about to call it something bigger. [[2025-07-13-Sunday]].

  For the record: flat since **Monday 7 July**.
Thoughts: |-
  - Something is wrong with me.
  - Nothing is wrong, so I have no right to this.
  - This is how it started in 2019.
  - If Jonas were home I would be fine, which is not a fair thing to hang on a man with a deadline.
  - I should be using the empty Sunday. I am not using it.
Reframe: |-
  Checking each one against what I can observe.

  **It is flat, not sad.** I keep looking for sad and it is not there. I sleep. I eat. I laughed at Pallet falling off the window shelf. What is missing is appetite for things, and it has been missing for six days, in a heat wave, in the second week of a new manager.

  **It is not 2019.** That autumn had a cause, and I went to [[🏥 Harbour Counselling Rooms]] six times and it helped. I keep that place in my list so that I remember it is there, and so that I can tell the difference. This is not that. If it is still here in three weeks I will think again. I have written the date down.

  The Jonas thought is true and unfair at once. I can tell him I miss him without making it his fault.

  No lesson. The longer version, if there is one, will go in [[🕯️ The flat weeks]].
Action_Items:
  - text: "Write the date down: if it is still like this on 3 August, think again and ring the counselling rooms"
    completed: true
  - text: Tell Jonas I miss him, as a fact and not as a complaint
    completed: true
  - text: Keep filling in the daily note truthfully, including the days with nothing in them
    completed: true
  - text: Do not invent a lesson for it
    completed: true
syl-icon: 🌫️
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
Title_Tag_Key: Breakthrough
Title_Tag_Label: Breakthrough
Check_On: 2025-08-03
Header_Schema:
  - color: "#F5C842"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Open
      - Settled
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Type
    key: Type
    type: select
    options:
      - Therapy
      - CBT
      - Shadow Work
      - Journaling
      - Psychedelic Integration
      - Parts Work (IFS)
      - EMDR
      - Somatic Experiencing
      - Meditation Insight
      - Self-Reflection
      - Coaching
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Date
    key: Date
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🔔
    label: Check on
    key: Check_On
    hideEmptyWhen:
      key: Status
      match: Settled
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
    emptyText: No check date
    subFormula: 'const tf = p.file && p.file.path ? app.vault.getAbstractFileByPath(p.file.path) : null; const fm = tf ? ((app.metadataCache.getFileCache(tf) || {}).frontmatter || {}) : {}; const d = fm.Check_On; if (!d) return ""; const m = window.moment(String(d)); if (!m.isValid()) return ""; if (!/open/i.test(String(fm.Status || ""))) return "log settled"; const n = m.clone().startOf("day").diff(clock.moment().startOf("day"), "days"); return n < 0 ? `<span style="color:#fbbf24">${-n} days past, still open</span>` : n === 0 ? `<span style="color:#fbbf24">today</span>` : `in ${n} days`;'
Dashboard_Layout:
  - color: "#F5C842"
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
  - color: "#F5C842"
    icon: ⚡
    label: WHAT HAPPENED
    key: Trigger
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 66%
    hideZero: false
    allowCreate: true
    autoHeight: true
    noStretch: true
  - color: "#F5C842"
    icon: ⚖️
    label: MOOD SHIFT
    key: ""
    type: processing_moodshift
    folder: ""
    options: []
    options2: []
    width: 33%
    hideZero: false
    allowCreate: true
    noStretch: true
  - color: "#F5C842"
    icon: 💭
    label: AUTOMATIC THOUGHTS
    key: Thoughts
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    noStretch: true
  - color: "#F5C842"
    icon: 🔄
    label: REFRAME
    key: Reframe
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    noStretch: true
  - color: "#F5C842"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    accentPanel: true
    hideProgress: true
    countWord: done
  - color: "#F5C842"
    icon: 📈
    label: AROUND THIS DAY
    key: Date
    type: around_this_day
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#F5C842"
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
  - color: "#F5C842"
    icon: 🧷
    label: MENTIONED HERE
    key: ""
    type: mentioned_here
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: "#F5C842"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    byName: true
  - color: "#F5C842"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#F5C842"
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
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#F5C842"
Strip_Emojis: true
Status: Settled
Dashboard_Prefix: PROCESSING LOG
Dashboard_Prefix_Color: "#fde68a"
created: 2025-07-13
updated: 2025-07-27
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
