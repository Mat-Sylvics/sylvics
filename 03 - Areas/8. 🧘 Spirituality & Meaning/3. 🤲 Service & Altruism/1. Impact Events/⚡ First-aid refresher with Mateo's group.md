---
syl-icon: 🩹
Type: Contribution
Impact_Level: Med
Date: 2025-06-15
Duration_Hours: 4
Core_Value: "[[🧭 Steadiness]]"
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
Project_Supported: |-
  A Sunday refresher run by the volunteer first-aid group [[Mateo Varga]] teaches with on his days off. He had been saying since Christmas that anyone who spends Saturdays under people falling off walls ought to do one.

  Ten of us, a church-hall floor, four hours, three plastic torsos and a great deal of tape.
Contribution_Description: |-
  Filed here with some hesitation, because **I received more than I gave.** What I gave was a Sunday, and my body as the practice casualty, twice: once unconscious, once with a pretend ankle.

  What I can now do without looking it up:

  - check, call, then touch, in that order
  - the recovery position, on someone heavier than me
  - compressions to the right depth, for longer than is comfortable
  - **leave a bad fall where it is** and keep the head still

  That last one is the reason I went. At [[🏋️ Chalkline Climbing]] the instinct of every kind person in the room is to help someone sit up.
Contribution_Skills: |-
  None, going in. That was the point.

  Mateo teaches the way he cooks: no hurry, no speech, hands first. He called me *the planner* when I asked for the steps as a numbered list, and then gave me the numbered list.

  The card is in my chalk bag. I hope it stays there.
Creation_Asset: ""
Creation_Value: ""
Dashboard_Prefix: IMPACT EVENT
Dashboard_Prefix_Color: "#fde68a"
created: 2025-06-15
updated: 2025-06-15
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
