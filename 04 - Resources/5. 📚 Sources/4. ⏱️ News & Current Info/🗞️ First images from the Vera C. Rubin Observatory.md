---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/First images from the Vera C. Rubin Observatory Cover.jpg]]"
Title: First images from the Vera C. Rubin Observatory
Favorite: true
Source: Several outlets
Date_Published: 2025-06-23
tags:
  - Science
  - Technology
  - World
Impact_Level: Medium
News_Status: 🗂️ Library
URL: https://en.wikipedia.org/wiki/Vera_C._Rubin_Observatory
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
  - "[[💡 Miller's seven counted chunks, not items]]"
  - "[[🧩 Working memory limits]]"
  - "[[🧩 Exception budget]]"
Quick_Jots: |-
  - A real event: on Monday 23 June 2025 a new observatory on a mountain in Chile showed its first pictures.
  - The pictures are what the coverage led with. Two nebulae in colours I do not believe, and a field of galaxies so crowded that the foreground stars look like faults on the lens.
  - **The numbers are what stayed with me.** A camera of 3,200 megapixels, the largest ever built for astronomy. The whole southern sky photographed every few nights for ten years. About twenty terabytes of data **every night**.
  - From a first handful of hours of test observing: millions of galaxies, and a couple of thousand asteroids nobody had seen before.
  - No person will ever look at most of what it takes. Software compares each new picture with the last and raises an alert when something has moved or changed. Up to millions of alerts a night, they expect.
  - Sent the galaxy field to [[Freya Nilsen]] in Toronto with the message *your plankton, scaled up*. She sent back a voice note from a bus, eleven minutes, mostly about counting things you cannot see.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: The Vera C. Rubin Observatory in Chile released its first images on 23 June 2025, from a telescope built to survey the entire southern sky repeatedly for a decade. It will collect far more data than humans can inspect, and it relies on automatic alerts to say what has changed.
So_What: |-
  This is my product, with better scenery.

  A dispatcher at the pilot customer started a Tuesday with 214 open exceptions. Nobody can look at 214 things. This telescope will produce more changes per night than every dispatcher alive could read in a year, and its designers never imagined that anyone would. **They built the alert first and the archive second.** The stream is filtered by rules that say what counts as worth a human's attention, and everything else is kept without being shown.

  I have been arguing since February that the Exceptions Inbox shows too much. The astronomers skipped the argument. They treated attention as the scarce thing from the first drawing.

  The thought is filed as [[🔍 How much data is too much to look at]]. The uncomfortable half of it: an alert system is only as good as its definition of *interesting*, and somebody had to choose that.

  **What it touches.** [[📂 Exceptions Inbox general availability]] closed in March, and the argument about how much the default list should show did not close with it. In August the same thought got its paper and its claim: [[💎 Working memory holds a handful of things so the list must hold the rest]], with the correction that the limit is counted in chunks, [[💡 Miller's seven counted chunks, not items]]. [[Freya Nilsen]] answered the galaxy field with eleven minutes on counting things you cannot see, which I am counting as a citation.
syl-icon: 🔭
Dashboard_Prefix: NEWS
created: 2025-06-23
updated: 2025-08-03
demo: true
---

```sylvics-view
EntityDashboardHero
```
