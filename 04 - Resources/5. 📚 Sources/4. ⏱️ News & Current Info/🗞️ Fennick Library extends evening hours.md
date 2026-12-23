---
cssclasses:
  - sylvics-dashboard
sylvics-fullscreen: true
sylvics-up: "[[🗞️ 0. News Masterpage]]"
Dashboard_Theme: News
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Newsstand.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/4. ⏱️ News & Current Info/Fennick Library extends evening hours Cover.jpg]]"
Title: Fennick Library extends evening hours
Favorite: true
Source: Port Vellan Courier
Date_Published: 2025-09-08
tags:
  - Local
  - Education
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
  - "[[💬 Never suffer an exception to occur]]"
  - "[[💡 The median time to form a habit in one study was 66 days]]"
  - "[[🧩 Minimum viable habit]]"
Quick_Jots: |-
  - **Fictional local news**, and the best of the year.
  - From Monday 8 September [[🏛️ Fennick Library]] stays open until **22:00 on weekdays**. It used to shut at 19:00, and at 17:00 on Thursdays, which was the subject of a long local campaign and a petition I signed twice by accident.
  - The council has funded two evening staff for a year as a trial. The Courier photographed the reading room with every lamp on.
  - Edith had the news before the paper did. She had it from the woman on the lending desk in August and told me on the stairs.
  - Mum, a school librarian all her working life, asked on Wednesday whether they were paying the evening staff properly. I did not know. She said to find out.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
TLDR: The branch library in Fennick is open until 22:00 on weekdays from 8 September, on a one-year trial with two extra staff. The reading room stays open the whole time.
So_What: |-
  **The autumn module starts on the 16th**, and this gives it somewhere to live.

  [[🔹 Statistics practice, 25 minutes]] is scheduled for Monday, Thursday and Sunday in term time. In the spring it ran at about two days in three, and nearly every miss was a Thursday: home from the office at half past six, dinner, and then a desk four metres from the sofa.

  [[☕ Fennick Library reading room]] is six minutes from the door, has no sofa, and until this week was shut by the time I had eaten. Now it is not. The plan, written the same evening:

  - **Thursday:** straight from the tram to the reading room, twenty-five minutes, then home.
  - **Monday:** after dinner, same table if it is free. The one under the second window.
  - **Sunday:** stays at home. The library is shut and I am not moving the weekly review.

  It is a change of place and not a change of intention, which is the only kind of change to a habit that has ever worked for me.

  **The first weeks.**

  - *Monday 8 September.* Open late from tonight. Read the article at breakfast, which the no-news-before-noon experiment had started forbidding that same morning.
  - *Thursday 18th.* First practice of the term. Straight from the tram. Regression to the mean, under lamps as good as the photograph.
  - *Monday 22nd.* After dinner, with forearms still sore from Sarn Ridge. A man asleep over a chess book, otherwise empty.
  - *Thursday 25th.* Twenty-five minutes, then stayed another twenty because nobody was waiting for the table.
  - *Monday 29th.* Did not go. The case went in on Friday and I had nothing left for a regression line. One miss, noted.

  One miss in four. James would object, see [[💬 Never suffer an exception to occur]]. The study behind [[💡 The median time to form a habit in one study was 66 days]] found that a single miss does not move the curve, and I am going with the study.
syl-icon: 📚
Dashboard_Prefix: NEWS
created: 2025-09-08
updated: 2025-09-29
demo: true
---

```sylvics-view
EntityDashboardHero
```
