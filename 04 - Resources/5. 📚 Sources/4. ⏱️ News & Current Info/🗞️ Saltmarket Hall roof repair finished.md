---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/Saltmarket Hall roof repair finished Cover.jpg]]"
Title: Saltmarket Hall roof repair finished
Favorite: false
Source: Port Vellan Courier
Date_Published: 2025-05-09
tags:
  - Local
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
  - "[[🧩 Planning fallacy]]"
Quick_Jots: |-
  - **Fictional local news**, page five.
  - The glass roof over the east aisle of [[🛒 Saltmarket Hall]] is finished, seven weeks late. The scaffolding came down on Wednesday.
  - The fish stalls, which have spent the winter under tarpaulins out on [[🏛️ Saltmarket Square]], are back inside from Saturday.
  - The article has one quotation from a fishmonger, and it is about his feet.
  - Seven weeks late on a roof. I read that with professional sympathy.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: The roof repair at the covered market is complete and the fish aisle reopens indoors this weekend. The temporary stalls on the square will be gone by Monday.
So_What: |-
  **The Saturday shop gets shorter.** Since January it has been two queues: vegetables and bread inside, then out across the square in whatever the estuary was throwing, for sardines. Now it is one loop again, and I can do it with a climbing bag and one working hand.

  **The square gets its Saturday back.** The plant stall and the knife-grinder had been pushed up against the railings all winter to make room.

  Checked on the 10th, after slabs: fish back in its place by the east door, ice and all, and the same man, in dry shoes. Bought sardines to mark the occasion.

  **And seven weeks late**, on a job with one roof, no software and no reorganisation. The [[🧩 Planning fallacy]] is not a condition peculiar to product managers, which I found more comforting than I should have.
syl-icon: 🐟
Dashboard_Prefix: NEWS
created: 2025-05-09
updated: 2025-05-10
demo: true
---

```sylvics-view
EntityDashboardHero
```
