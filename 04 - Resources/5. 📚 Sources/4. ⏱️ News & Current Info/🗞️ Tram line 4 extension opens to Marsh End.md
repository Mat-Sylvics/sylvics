---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/Tram line 4 extension opens to Marsh End Cover.jpg]]"
Title: Tram line 4 extension opens to Marsh End
Favorite: false
Source: Port Vellan Courier
Date_Published: 2025-03-03
tags:
  - Local
  - Transport
Impact_Level: Medium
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
Extracted_Notes: []
Quick_Jots: |-
  - **Fictional local news**, from a paper that does not exist about a city that does not either.
  - From Monday 3 March, line 4 no longer turns round at Greywater Docks. It carries on for three more stops into Marsh End.
  - The new terminus is outside the old tram shed. The old tram shed is now [[🏋️ Chalkline Climbing]]. A tram line has been extended to a building that used to be where trams slept, and nobody at [[🏢 Vellan Transit]] seems to have found this as funny as I do.
  - The Courier gave it the front page and a photograph of a councillor holding a very large pair of scissors.
  - Read on the 08:10 itself, on the day the second load test went green. A good Monday by the standards of that winter.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: Line 4 now runs past Greywater Docks to a new terminus in Marsh End, with trams every ten minutes in the daytime. For me it replaces a tram, a bus and a wet walk on Saturday mornings with one seat.
So_What: |-
  **Saturdays.** From [[🚉 Lindgate Street tram stop]], ninety metres from our door, to the door of [[🏋️ Chalkline Climbing]] without changing. I timed the first run on 8 March: thirty-three minutes, against fifty on a bad day by bus. Caleb, who cycles, is unmoved.

  **The vet.** [[🏥 Marsh End Veterinary Practice]] is two stops before the end. Pallet in her carrier on a single tram is a different proposition from Pallet in her carrier on a bus.

  **Work, slightly.** Half the people I know at [[☕ Quay House]] live along this line. The extension moves the last stop from our office to somewhere else, so the 08:10 is no longer guaranteed empty when it reaches Fennick. I got a seat today. I am not counting on it.

  **What I would ask [[🏢 Vellan Transit]].** The article gives the opening-day frequency and no figure for reliability. Show me Tuesday.
syl-icon: 🚋
Dashboard_Prefix: NEWS
created: 2025-03-03
updated: 2025-03-08
demo: true
---

```sylvics-view
EntityDashboardHero
```
