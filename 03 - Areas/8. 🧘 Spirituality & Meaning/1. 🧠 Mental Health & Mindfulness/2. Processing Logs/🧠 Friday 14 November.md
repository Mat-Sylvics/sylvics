---
sylvics-fullscreen: true
sylvics-up: "[[2. Cognitive Processing]]"
tags:
  - processing
Type: Journaling
Date: 2025-11-14
Breakthrough: false
Mood_Before: 5
Mood_After: 4
Trigger: |-
  09:30, by video, from the desk in the spare room. [[☕ Promotion result with Katarina]]. **Not this cycle.** [[Greta Holm]] has the role. Two gaps, named clearly. A 4.5 percent raise from January.

  [[Katarina Brandl]] was direct and did not pad it, which I asked her for in July and am now receiving. I listened to the end and thanked her. Then I sat and looked at the cable tray for some time.

  **Before:** shaky since about 06:00. I knew by the way the invitation was worded.
  **After:** lower, but quieter. Not knowing was worse than this for about an hour, and then it was not.

  What was being answered is [[📂 Promotion case for Group Product Manager]], submitted in September. Day: [[2025-11-14-Friday]].
Thoughts: |-
  - Eight years of Greta against five of me. Of course.
  - I asked out loud and the answer was no. That is what asking gets you.
  - The raise is a consolation prize and everyone knows what those mean.
  - I will have to congratulate her and mean it by Monday.
  - Jonas will be kind and I do not want kind.
  - Somewhere under all of it, very small: *what if they are right about the gaps.*
Reframe: |-
  Not much of one today. I am writing down what I can vouch for and leaving the rest.

  - The answer was **not this cycle**, with two specific things to close. That is a different sentence from *no*, and Katarina chose it carefully. I will read it properly when I can.
  - Asking did not cause the answer. Not asking would have produced the same result, with less information.
  - Greta is good. She ships on time. That was true yesterday.
  - I do not have to congratulate anyone today.

  The small thought about the gaps is the only one worth anything and I am too close to look at it. Sunday.

  > [!note] Added Sunday 16 November
  > Looked at it. The longer piece is [[🕯️ After the no]]. This log stays open because I am not done.
Action_Items:
  - text: Do nothing about work until Monday
    completed: true
  - text: Tell Jonas at lunch, in one sentence, and ask him not to fix it
    completed: true
  - text: Write the reflection on Sunday, not before
    completed: true
  - text: Coffee with Greta next week
    completed: true
  - text: Turn the two gaps into a written plan for 2026
    completed: false
syl-icon: 🚪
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
Status: Open
Dashboard_Prefix: PROCESSING LOG
Dashboard_Prefix_Color: "#fde68a"
created: 2025-11-14
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
