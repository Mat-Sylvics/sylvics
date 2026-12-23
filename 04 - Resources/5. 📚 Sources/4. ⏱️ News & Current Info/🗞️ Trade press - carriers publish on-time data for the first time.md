---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/Trade press - carriers publish on-time data for the first time Cover.jpg]]"
Title: Trade press - carriers publish on-time data for the first time
Favorite: false
Source: Freight Desk Weekly
Date_Published: 2025-10-01
tags:
  - Business
  - Technology
  - Logistics
Impact_Level: High
News_Status: ⏳ Consuming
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
  - "[[🧩 Regression to the mean]]"
  - "[[🧩 Confounding]]"
Quick_Jots: |-
  - **A fictional trade-press item**, from a weekly that does not exist. It landed on Wednesday 1 October, three weeks into [[📂 Carrier Scorecards discovery]], and three people forwarded it to me before nine.
  - A group of mid-size road carriers has started publishing its own monthly on-time delivery figures, on a shared page, for anyone to read. The piece says it is the first time carriers in this market have done so without being asked by a customer.
  - Each carrier reports **one percentage per month**. No lane, no volume, no definition of *on time* that I could find in the article or behind it.
  - The trade paper treats it as a transparency story. A consultant is quoted saying shippers will finally be able to compare.
  - [[🏢 Stowline]] gets a paragraph: its carrier-management product will apparently import the published figures directly.
  - My first reaction was that someone had shipped our project. My second, about an hour later, was that they had shipped the version we are trying not to build.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: Several carriers have begun publishing a single monthly on-time percentage each, voluntarily and in public. A competitor has said it will pull those figures into its product.
So_What: |-
  **Why it matters for us.** The question of the discovery is whether customers can score their carriers *fairly* on data Halden already holds. This article shows the unfair version arriving first, and free.

  **What is wrong with one self-reported number.**

  - *Who counted.* Each carrier defines on time for itself. Within the hour or within the day is the difference between 97 and 81.
  - *What was carried.* A carrier running short urban lanes and one running cross-border freight are not doing the same job. Comparing their percentages compares their lanes. That is [[🧩 Confounding]], and Hale gave it a whole Tuesday.
  - *How many.* A small carrier's month is a few hundred loads. Its number will jump about from luck alone, and a ranking will read each jump as a change in quality. See [[🧩 Regression to the mean]].

  **What I did with it.** Took it to Thursday's one-to-one and to Zainab Karimi as a gift: a public example of the thing our prototype has to be better than. Our advantage is exactly what the published page lacks. We see every load, with its lane and its timestamps, from the shipper's side.

  **Three weeks later** a carrier-relations manager at one of our design partners made the same points from the other direction, with more force and less statistics: [[📞 Gideon's objection]]. He thinks his small carriers will be the ones punished, and he is probably right about the public page. Whether he is right about ours is the work of November.

  **Position on Stowline.** They will be first, with borrowed numbers. I would sooner be second with ranges.

  **Where it went, by late November.** From 3 November every number I report at work carries its spread, as [[🧪 Report every metric with a range for a month]]. The weighting analysis turned the complaint into a proposal, [[🔍 Show carrier scores as ranges, not ranks]]. And the part that is not statistics at all, what a fair score would owe a small carrier, is being thought about slowly in [[🏔️ On fairness in rankings]].
syl-icon: 📦
Dashboard_Prefix: NEWS
created: 2025-10-01
updated: 2025-11-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
