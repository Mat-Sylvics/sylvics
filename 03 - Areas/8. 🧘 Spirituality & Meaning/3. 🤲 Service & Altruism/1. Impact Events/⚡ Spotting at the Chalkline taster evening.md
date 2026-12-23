---
syl-icon: 🧗
Type: Volunteer
Impact_Level: Low
Date: 2024-10-12
Duration_Hours: 2
Core_Value: "[[🧭 Stay curious]]"
Volunteer_Action: |-
  A free beginners' evening at [[🏋️ Chalkline Climbing]] last October. [[Caleb Ostrow]] had volunteered us both before mentioning it.

  Two hours of:

  - holding the corner of a mat
  - pointing at a foothold
  - saying ***breathe***
  - saying it again
Volunteer_Reflection: |-
  I am not a good enough climber to teach anyone. It turns out a first evening does not need a good climber. It needs someone who remembers being frightened at two metres, and I remember it clearly, because it was 2022.

  A man in his fifties got to the top of the yellow slab on his fourth go and came down looking as though he had been told a secret. That is the whole of [[🪁 Bouldering]] in one face.

  Caleb, who climbs a grade harder than I do and never says so, spent the evening on the easiest wall being patient. I noticed that.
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
created: 2025-01-18
updated: 2025-01-18
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
