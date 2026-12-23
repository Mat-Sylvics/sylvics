---
sylvics-fullscreen: true
sylvics-up: "[[2. Cognitive Processing]]"
tags:
  - processing
Type: Journaling
Date: 2025-02-12
Breakthrough: true
Mood_Before: 3
Mood_After: 5
Trigger: |-
  [[☕ Launch go or no-go]], 15:00, eleven people round a table built for eight. Yesterday the load test fell over at **a third of expected volume**, so when it came to me I said no: not the 18th, three more weeks.

  Joachim Adler asked whether I understood what I was doing to his quarter. I said yes. Then there was a silence in which [[Dov Almasi]] looked at his notebook, and it lasted long enough for me to count the people who were not looking at me. He backed me in the end. Late, but he did.

  It is now gone midnight, the memo for [[📜 Slip the launch from 18 February to 11 March]] is sent, and I have not eaten anything that was not a biscuit. Filed against [[2025-02-12-Wednesday]].
Thoughts: |-
  In the order they arrived, on the tram and afterwards:

  - I have just cost the company a quarter and everyone will remember who said it.
  - Dov's silence was his real opinion. The backing was politeness.
  - A better product manager would have seen this in January, when Nadia Rahimi said the test was too gentle and I let a compromise stand.
  - Joachim will never trust an estimate of mine again, and he will be right.
  - *I should have said it more softly.* Followed immediately by: *I should have said it a week ago.*

  The stomach arrived before any of the sentences did.
Reframe: |-
  What I actually know, as opposed to what I felt at 15:20.

  1. **The test failed. I did not fail it.** The number was on the screen before I opened my mouth. All I added was the conclusion, which nobody else wanted to be the one to say.
  2. Dov's silence was Dov. He leaves decisions a day too long and this one he left a few minutes too long. That is a habit of his, not a verdict on me.
  3. The January compromise is a fair hit. I let *too gentle* stand because arguing was tiring. That one is mine and it goes in the decision note as a lesson, not here as a charge.
  4. Joachim was angry at the date, and I was the person holding the date.

  > [!note] The thing to keep
  > Saying it took about nine seconds. Everything that hurt came after, and would have come anyway on the 18th, only with customers watching.

  This is what [[🧭 Candour]] costs on the day. I would still rather pay it in a meeting room than in a status page.
Action_Items:
  - text: Send the slip memo before I sleep
    completed: true
  - text: Ask Dov on Wednesday what the silence was, in those words
    completed: true
  - text: Sit down with Nadia and let her write the second load test her way
    completed: true
  - text: Walk tomorrow, before any screen, whatever the inbox says
    completed: false
syl-icon: 🚦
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
created: 2025-02-12
updated: 2025-02-27
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
