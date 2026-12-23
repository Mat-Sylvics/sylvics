---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/Total lunar eclipse on 14 March 2025 Cover.jpg]]"
Title: Total lunar eclipse on 14 March 2025
Favorite: false
Source: Several outlets
Date_Published: 2025-03-14
tags:
  - Science
  - World
Impact_Level: Low
News_Status: 🗂️ Library
URL: https://en.wikipedia.org/wiki/March_2025_lunar_eclipse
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
  - "[[💬 In the morning when thou risest]]"
Quick_Jots: |-
  - A real event, on my birthday. I took it personally.
  - Alarm at 05:40. The astronomy society had announced a dawn watch, one of the [[🎳 Castle Mound Observatory nights]] held at the wrong end of the night for once.
  - **Cloud.** A flat grey lid from the estuary to the mound, with one brighter patch low in the west where the Moon presumably was.
  - Even with a clear sky it would have been a short show. From this part of Europe the Moon was setting just as the Earth's shadow began to cross it. The full red eclipse belonged to the Americas.
  - Then the estuary loop in the half dark, and deadlifts at seven. Thirty-four.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: A total lunar eclipse on the morning of Friday 14 March 2025, seen in full from the Americas. From here only the first bite of the partial phase could be seen before moonset, and not even that through cloud.
So_What: |-
  **What I saw:** cloud, from our third-floor balcony, at 05:55.

  Nothing changes, which is the pleasure of astronomy news. But I notice what I did with it: three days after a launch and a 02:40 rollback, **I set an alarm for something I could not influence at all** and felt better for getting up.

  The red Moon I did not see was the first thing anyone asked about at [[🗓️ Birthday dinner at Salt & Ember]] the next evening. Emil said cloud is the house special.

  There is a second chance this year, in the evening and the right way up for Europe: [[🗞️ Total lunar eclipse on 7 September 2025]].

  Marcus has a line for people who would sooner stay under the blanket, [[💬 In the morning when thou risest]]. He meant work and not astronomy, but it got me as far as the balcony.
syl-icon: 🌒
Dashboard_Prefix: NEWS
created: 2025-03-14
updated: 2025-03-16
demo: true
---

```sylvics-view
EntityDashboardHero
```
