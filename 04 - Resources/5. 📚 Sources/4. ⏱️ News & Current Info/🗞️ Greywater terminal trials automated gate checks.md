---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/Greywater terminal trials automated gate checks Cover.jpg]]"
Title: Greywater terminal trials automated gate checks
Favorite: false
Source: Port Vellan Courier
Date_Published: 2025-04-28
tags:
  - Local
  - Business
  - Technology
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
Extracted_Notes:
  - "[[🧩 Bottleneck]]"
Quick_Jots: |-
  - **Fictional local news**, with a work angle. Business page of the Courier, Monday 28 April.
  - [[🏢 Port Vellan Port Authority]] is trialling cameras and automatic checks on two of the lanes at the main gate of the Greywater terminal for three months. The lorry's plate, the container number and the seal are read as it rolls up, and matched against the booking before the driver reaches the barrier.
  - The number in the headline is **truck turn time**: how long a lorry spends between arriving at the gate and leaving with its box. The authority wants it down by a quarter on the trial lanes.
  - A hauliers' spokesman is quoted as cautiously pleased and wants to know who is liable when the camera misreads a seal.
  - I asked [[Hana Kobayashi]] about it on Saturday between problems. She smiled the smile of someone who has seen the pilot data and said the interesting part is not the average.
  - It never is.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: The port is testing automated checks on two gate lanes at Greywater for three months, aiming to cut the time lorries spend getting in and out. Results are promised for the summer, as an average.
So_What: |-
  **In April** I read this as neighbourhood news that happened to be about freight. The Exceptions Inbox sees gate delays only as a late collection with no cause attached.

  **In September** I came back to it, the week [[📂 Carrier Scorecards discovery]] opened, and it read differently. A carrier's on-time figure for anything leaving Greywater includes however long its driver sat at that gate. The carrier does not control the gate. A scorecard that cannot tell *queued at the terminal* from *left the depot late* will mark down the wrong party, every time the port has a bad morning.

  **So:** turn time is somebody else's delay sitting inside the number we want to score, and the port is about to start measuring it properly, lane by lane. Whether that data would ever be shared is a question for people above me and above Hana. It is on the discovery list as a question, not a plan.

  **And the usual request:** a quarter off the average tells me little. I would like to see the slowest tenth of lorries, before and after.

  **Where it connects.** Turn time is [[🔤 Dwell time]] measured at one gate, which is the only reason I could read the article without a glossary. [[Hana Kobayashi]] works on the pilot numbers at [[🏢 Port Vellan Port Authority]]. The two trial lanes can be seen from the gallery of [[🏛️ Port Authority Visitor Centre]], if somebody tells you which barriers to look at.
syl-icon: 🚛
Dashboard_Prefix: NEWS
created: 2025-04-28
updated: 2025-09-10
demo: true
---

```sylvics-view
EntityDashboardHero
```
