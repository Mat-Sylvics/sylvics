---
sylvics-fullscreen: true
sylvics-up: "[[2. Cognitive Processing]]"
tags:
  - processing
Type: Journaling
Date: 2025-04-29
Breakthrough: false
Mood_Before: 3
Mood_After: 5
Trigger: |-
  [[🎫 All-hands - the reorganisation]], this morning. Value streams from 12 May. Exceptions merges with Tracking. Priya goes to Platform. And on the new chart there is no box with [[Dov Almasi]]'s job in it, which nobody on the stage said out loud.

  I finished the Nordlys backlog in the afternoon because it was there, went to class, and heard about half of it. [[2025-04-29-Tuesday]].
Thoughts: |-
  Angry, mostly for Dov.

  - He hired me. He backed the slip. They have drawn a chart with a hole where he was and called it a structure.
  - They are taking Priya, the one colleague whose judgment I never check.
  - Seven weeks after we shipped the thing, the team that shipped it stops existing.
  - I am next, or I am fine, and I cannot tell which from a slide.

  **What I did not say**

  In the corridor afterwards three people asked what I thought and I said *interesting*. What I thought was that you do not thank a man for five years by leaving his name off a slide.

  I did not say it because it would have been for my benefit, not his. I am still not sure that was the right call.
Reframe: |-
  What is mine in this and what is not.

  **Not mine:** the chart, Dov's role, where Priya sits. I can be angry on his behalf, and I am, but being angry on his behalf is not something he asked for, and it is partly a way of not asking what happens to me.

  **Mine:** how the merged team hears it from me tomorrow, and whether the two roadmaps become one honest list or two lists stapled together.

  The anger is real and not very useful after about six o'clock. Callum Reid, who has survived three of these, said at lunch that the first chart is never the last chart. I am choosing to find that comforting.

  *Added 13 May:* Dov told me the next day that he is leaving. The useful half of this became [[📂 Merge the Exceptions and Tracking roadmaps]].
Action_Items:
  - text: Tell the team tomorrow what I know and what I do not, in that order
    completed: true
  - text: Ask Dov directly what this means for him
    completed: true
  - text: Coffee with Priya before the 12th
    completed: true
  - text: Write down what I want from the new structure before someone asks
    completed: false
syl-icon: 🗂️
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
created: 2025-04-29
updated: 2025-05-13
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
