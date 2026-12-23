---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/Heat closes Estuary Lido early for a week Cover.jpg]]"
Title: Heat closes Estuary Lido early for a week
Favorite: false
Source: Port Vellan Courier
Date_Published: 2025-07-11
tags:
  - Local
  - Health
Impact_Level: Low
News_Status: 🗂️ Library
URL: ""
Header_Schema:
  - color: "#f97316"
    icon: 🚦
    label: Status
    key: News_Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ Consuming
      - 🗂️ Library
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📰
    label: Source
    key: Source
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⚡
    label: Impact
    key: Impact_Level
    type: select
    options:
      - High
      - Medium
      - Low
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Topics
    key: tags
    type: multi_select
    options:
      - Politics
      - Economics
      - Finance
      - Technology
      - Health
      - Science
      - Sports
      - Entertainment
      - World
      - Local
      - Business
      - Education
      - Logistics
      - Transport
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Published
    key: Date_Published
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🌐
    label: Read Online
    key: URL
    type: url
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🧩
    label: Connected
    key: Extracted
    type: formula
    options: []
    formula: |
      let v = p.Extracted_Notes;
      let n = Array.isArray(v) ? v.length : (v ? 1 : 0);
      if (n === 0) return "None yet";
      return n === 1 ? "1 note" : n + " notes";
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ❤️
    label: Favorite
    key: Favorite
    type: favorite
    options: []
    formula: ""
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#f97316"
    icon: 🎯
    label: TL;DR
    key: TLDR
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#f97316"
    icon: 🤔
    label: WHY IT MATTERS
    key: So_What
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#f97316"
    icon: ⚡
    label: QUICK JOTS
    key: Quick_Jots
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#f97316"
    icon: 🧩
    label: CONNECTED NOTES
    key: Extracted_Notes
    type: link_list
    folder: 04 - Resources/4. 🧠 Micro-Knowledge
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: false
    addLabel: + Connect a note
  - color: "#f97316"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    notInText: true
Extracted_Notes:
  - "[[🧩 Bottleneck]]"
Quick_Jots: |-
  - **Fictional local news.** Friday 11 July, the fourth day of the heat.
  - [[🏋️ Estuary Lido]] will shut at 15:00 instead of 20:00 until next Friday. Too many people in the water for the lifeguards on shift, two swimmers treated for heat exhaustion on the terraces, and a pump that cannot keep up.
  - So the one place in the city designed for this weather closes in the hottest part of the day because of the weather.
  - Thirty-three degrees outside and thirty-four in the flat. I skipped conditioning this morning and did not argue with myself about it.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: The open-air pool on the north bank is closing at 15:00 for a week because the heat has brought more swimmers than it can safely supervise. Morning sessions carry on as normal.
So_What: |-
  For me, nothing. I had not been once this week. I had not been anywhere.

  I am keeping it as a marker. If I come back to [[🕯️ The flat weeks]] in a year and wonder whether July was really like that, here is a newspaper saying the pool gave up as well.

  One thing I noticed and did nothing with: a service that fails at exactly the moment of peak demand, for reasons that make sense to the people running it. I know that shape. It is a [[🧩 Bottleneck]] with lifeguards in it. I did not have the energy to write it down properly.
syl-icon: 🥵
Dashboard_Prefix: NEWS
created: 2025-07-11
updated: 2025-07-11
demo: true
---

```sylvics-view
EntityDashboardHero
```
