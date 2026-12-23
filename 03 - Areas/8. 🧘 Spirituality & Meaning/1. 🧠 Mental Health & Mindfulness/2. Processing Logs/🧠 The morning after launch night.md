---
sylvics-fullscreen: true
sylvics-up: "[[2. Cognitive Processing]]"
tags:
  - processing
Type: Journaling
Date: 2025-03-12
Breakthrough: false
Mood_Before: 4
Mood_After: 6
Trigger: |-
  11:00, four hours of sleep, second coffee. For the record, because by Friday I will have tidied this into a story:

  - 21:00 launch of [[📂 Exceptions Inbox general availability]]
  - 23:40 the first duplicate exceptions
  - 02:10 Oskar Petrov finds the bug
  - 02:40 [[Priya Raman]] proposes rolling auto-triage back; I agree in four minutes
  - 03:15 all clear

  The decision is in [[📜 Roll back auto-triage on launch night]]. This note is only for the part that is not a decision. Day: [[2025-03-12-Wednesday]].
Thoughts: |-
  - We launched a product without its headline feature. That is what people will say.
  - Three weeks of slip bought us *this*.
  - I agreed too fast. Four minutes is not thinking, it is relief at being handed an exit.
  - Everyone is being kind to me this morning, which means it looks worse than I think.
Reframe: |-
  Tired thoughts, mostly. Sorted:

  The slip bought a launch where the **only** thing that broke could be switched off in the night by five people who knew exactly where the switch was. That is what the three weeks were for.

  Four minutes was fast because Priya had already done the thinking and laid it out in three sentences. Agreeing quickly with a good argument is not the same as panicking. I checked one thing (does the inbox still work without triage, yes) and then said yes.

  People are being kind because it was a long night. I will take the kindness at face value until I have slept.

  Mood is anxious rather than bad. It is the feeling of a job that is *not finished* being mistaken for a job that went wrong.
Action_Items:
  - text: Sleep before forming any opinion about how it looked
    completed: false
  - text: Thank Priya and Oskar by name in the launch channel, with the times
    completed: true
  - text: Write the 02:40 decision up while I still remember the four minutes
    completed: true
  - text: Ask for a blameless retro next week
    completed: false
syl-icon: 🌙
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
Title_Tag_Key: Breakthrough
Title_Tag_Label: Breakthrough
Check_On: ""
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
    subFormula: "const tf = p.file && p.file.path ? app.vault.getAbstractFileByPath(p.file.path) : null; const fm = tf ? ((app.metadataCache.getFileCache(tf) || {}).frontmatter || {}) : {}; const d = fm.Check_On; if (!d) return \"\"; const m = window.moment(String(d)); if (!m.isValid()) return \"\"; if (!/open/i.test(String(fm.Status || \"\"))) return \"log settled\"; const n = m.clone().startOf(\"day\").diff(clock.moment().startOf(\"day\"), \"days\"); return n < 0 ? `<span style=\"color:#fbbf24\">${-n} days past, still open</span>` : n === 0 ? `<span style=\"color:#fbbf24\">today</span>` : `in ${n} days`;"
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
created: 2025-03-12
updated: 2025-03-12
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
