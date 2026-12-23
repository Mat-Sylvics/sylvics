---
syl-icon: 📐
Type: Contribution
Impact_Level: Med
Date: 2025-06-08
Duration_Hours: 1
Core_Value: "[[🧭 Craft]]"
Volunteer_Action: ""
Volunteer_Reflection: ""
sylvics-up: "[[0. Service & Altruism Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - sylvics-dashboard
  - transparent-bg
Header_Schema:
  - color: "#F5C842"
    icon: 🏷️
    label: Type
    key: Type
    type: select
    options:
      - Volunteer
      - Contribution
      - Creation
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⚡
    label: Impact
    key: Impact_Level
    type: select
    options:
      - Low
      - Med
      - High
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
    icon: ⏱️
    label: Hours
    key: Duration_Hours
    unit: h
    type: number
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🧭
    label: Value
    key: Core_Value
    type: folder_select
    options: []
    formula: ""
    folder: 02 - Planning/1. ⚖️ Alignment/1. 🧬 Identity/2. 🧭 Values & Virtues
    hideZero: true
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
    icon: 🤲
    label: WHAT I DID
    key: ""
    type: impact_event_log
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
    width: 100%
    hideZero: false
    allowCreate: true
    byName: true
    hideEmpty: true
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
    hideEmpty: true
    fill: true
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
Dashboard_Header_Color: "#F5C842"
Strip_Emojis: true
Inherit_Blueprint: ""
Project_Supported: The Module I final on Tuesday. [[Rasmus Kjær]] asked in the group chat whether anyone could explain confidence intervals *in words*, and [[Adaeze Nwosu]] and Lorenzo Bassi replied with the same request before I had finished reading it.
Contribution_Description: |-
  One hour by video on Sunday afternoon, from Mum's kitchen table in Averley, with her kettle audible throughout.

  The usual trade with Rasmus is that he explains the formula and I explain what it means. This time I tried to do both and found out at once which half I had been borrowing.

  What we covered:

  1. What the interval is a statement **about** (the method, not this one sample).
  2. Why 95 percent is a habit and not a law.
  3. Adaeze's ward data as the worked example, because it has real stakes and small numbers.
  4. The sentence you may not write in the exam, and the one you may.
Contribution_Skills: |-
  [[♦️ Statistics for decisions]], tested in the only honest way, which is explaining it to three people who will notice.

  **I learned more than they did.** Twice Lorenzo asked *but why* and I heard myself reach for the formula as a shield. The second time I stopped and drew it.

  > [!note] 11 June
  > 74\. Rasmus says the interval question was the one he was sure of. Adaeze says she is going to use the explanation on her hospital's dashboard committee, with or without credit.
Creation_Asset: ""
Creation_Value: ""
Dashboard_Prefix: IMPACT EVENT
Dashboard_Prefix_Color: "#fde68a"
created: 2025-06-08
updated: 2025-06-11
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
