---
syl-icon: 🗂️
Type: Creation
Impact_Level: Med
Date: 2024-06-13
Duration_Hours: 3
Core_Value: "[[🧭 Finish]]"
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
Project_Supported: ""
Contribution_Description: ""
Contribution_Skills: ""
Creation_Asset: |-
  The one-page decision log I use at work: date, dilemma, options, decision, what I expect to happen, and a line to fill in later about what did. The format is in [[Decision journal template]].

  I attached it to a June 2024 issue of the newsletter as a plain file, no sign-up wall, no *reply for access* ([[📂 Slack in the System - 2025 issues]] carries the archive). Cleaning it up for strangers took an evening: three hours, most of it deleting columns.
Creation_Value: |-
  - About **140 downloads** in the first month
  - **Six** thank-you replies, two with their own version attached
  - One reader removed the last line, the *what actually happened* one, and I wrote back to argue

  The alternative on the table was to keep it for a paid tier. I do not have a paid tier. I have a recurring idea of one, and this template was going to be its first brick.

  Giving it away settled something. The newsletter is for thinking in public, and a template nobody can see is not doing any thinking.

  > [!note] Filed 5 January
  > Recording this the day I wrote [[📜 Use this system for ninety days without changing it]], in this same format. It is the one thing from four abandoned systems that I still use every week.
Dashboard_Prefix: IMPACT EVENT
Dashboard_Prefix_Color: "#fde68a"
created: 2025-01-05
updated: 2025-01-12
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
