---
syl-icon: ☎️
Type: Creation
Impact_Level: Med
Date: 2025-09-27
Duration_Hours: 2
Core_Value: "[[🧭 Stay curious]]"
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
  **Four 30-minute calls** with readers of *Slack in the System*, free, one question each. Offered in a postscript, filled within the day, which I had not expected ([[📂 Slack in the System - 2025 issues]]).

  The first was this Saturday morning before climbing. The other three ran through October and into November.

  | Slot | Who | Their question |
  |---|---|---|
  | 1 | [[Yusuf Demir]], Izmir | Why his planners over-order after every late delivery |
  | 2 | A support lead at a software firm | How to count a backlog nobody will admit to |
  | 3 | A reader in Lisbon | Whether to trust an average her boss loves |
  | 4 | A first-time product manager | How to say *it isn't ready* |

  After each call I sent one page: what I heard, one diagram, one thing to try on Monday.
Creation_Value: |-
  For them, I hope, half an hour with someone who has no stake in their org chart.

  For me, more than I gave. Yusuf's over-ordering planners turned into a thread of papers and then an issue. The fourth caller asked the question I had been asked in a school hall in March, and I answered it better this time.

  **What I would change:** two calls, not four. By the last one I was repeating a line from the second.

  > [!note] Not doing
  > Charging for these. Three people have suggested it. The whole value is that nobody on the call is a customer.
Dashboard_Prefix: IMPACT EVENT
Dashboard_Prefix_Color: "#fde68a"
created: 2025-09-27
updated: 2025-11-08
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
