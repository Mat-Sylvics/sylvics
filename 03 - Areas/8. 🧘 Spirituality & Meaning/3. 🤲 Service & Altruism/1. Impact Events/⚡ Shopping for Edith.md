---
syl-icon: 🛍️
Type: Volunteer
Impact_Level: Low
Date: 2025-11-10
Duration_Hours: 1
Core_Value: "[[🧭 Kinship]]"
Volunteer_Action: |-
  [[Edith Brouwer]] fell on the stairs on Sunday. Nothing broken, pride excepted. On Monday I did her shop at lunch and carried it up to [[🏡 Edith's flat on the second floor]].

  The list, in her handwriting, capitals, like a telegram:

  - rye, the dark one
  - herring, *not the sweet kind*
  - butter
  - six eggs
  - the newspaper, and the other newspaper
  - no flowers
Volunteer_Reflection: |-
  She has fed my cat and watered my basil for three years without being asked twice, so this is not altruism. It is a very small repayment on a large account.

  She would not let me put anything away. I was permitted to stand in the kitchen and be told about a radio room in 1964.

  The actual useful thing is the bulb on her landing, which has been dim since the spring and which nobody, including me, reported: [[🔄 Stairwell light]].

  **That week**

  - *9 November.* The fall. She was sitting on the fourth step, cross, when we got down to her.
  - *10 November.* First shop at lunch. No flowers, as instructed.
  - *13 November.* Second, smaller shop. The list said bread and nothing else.
  - *17 November.* She did her own shop, and told me so on the stairs before I could ask.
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
Project_Supported: ""
Contribution_Description: ""
Contribution_Skills: ""
Creation_Asset: ""
Creation_Value: ""
Dashboard_Prefix: IMPACT EVENT
Dashboard_Prefix_Color: "#fde68a"
created: 2025-11-10
updated: 2025-11-17
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
