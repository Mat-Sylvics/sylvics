---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/Partial solar eclipse on 29 March 2025 Cover.jpg]]"
Title: Partial solar eclipse on 29 March 2025
Favorite: true
Source: Several outlets
Date_Published: 2025-03-29
tags:
  - Science
  - World
Impact_Level: Low
News_Status: 🗂️ Library
URL: https://en.wikipedia.org/wiki/Solar_eclipse_of_March_29,_2025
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
  - A real event. A partial solar eclipse on Saturday 29 March, seen across Europe, north-west Africa and the far north-east of North America. Nowhere on Earth saw it total.
  - Late morning into lunchtime here, with the deepest point a little after noon. Roughly a fifth of the Sun gone, by my guess and by the coverage for this latitude.
  - [[Caleb Ostrow]] brought a box of **cardboard eclipse glasses from the physics cupboard at school**, counted out and to be counted back in. We stood on the pavement outside [[🏋️ Chalkline Climbing]] in chalky trousers, passing them round.
  - About fifteen climbers, a delivery driver, two children and a dog called Smear, all looking up. Caleb gave a three-minute lesson nobody had asked for. It was good.
  - Through the glasses: an orange disc with a neat curved piece missing at the top. Without them: a normal bright Saturday. You would never have known.
  - My first slab-only session, fourteen days after the finger. I was glad of a reason to be outside and not looking at the yellow crimp.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: The Moon covered part of the Sun for a couple of hours around midday on 29 March 2025, deepest over north-eastern Canada and Greenland and a modest bite over northern Europe. Watched through borrowed school glasses from a pavement in Marsh End.
So_What: |-
  **Seen from** the pavement outside [[🏋️ Chalkline Climbing]] in Marsh End, from about 11:20 to 13:00, with [[Caleb Ostrow]] and his counted box of glasses.

  **For me:** fourteen days earlier the sky gave me cloud on my birthday. This one was owed.

  **For the notes:** a fifth of the Sun was missing and the daylight did not change at all. The eye adjusts and reports that nothing is happening. I thought about that for the rest of the afternoon, because it is the same fault as a dashboard average: **a large change in the source, and no visible change in the total**. You need the right instrument, and somebody who knows to hand it to you.

  **For Caleb:** he explains falls with physics every Saturday. Today the physics turned up on time and in public. He has not stopped mentioning it.
syl-icon: 🌘
Dashboard_Prefix: NEWS
created: 2025-03-29
updated: 2025-03-29
demo: true
---

```sylvics-view
EntityDashboardHero
```
