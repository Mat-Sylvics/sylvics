---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/Severance Cover.jpg]]"
Title: Severance
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐
Platform: Streaming
Date_Watched: 2025-02-14
Favorite: false
Synopsis: "A series. At a company called Lumon, some employees have had a procedure that splits their memory in two: the self who works knows nothing of life outside, and the self who goes home knows nothing of the work. One team on one very white floor begins to wonder what exactly they are sorting, and for whom."
Header_Schema:
  - color: "#a855f7"
    icon: 🚦
    label: Status
    key: Movies_Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ Consuming
      - 🗂️ Library
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎬
    label: Director
    key: Director
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎭
    label: Genre
    key: Genre
    type: select
    options:
      - Drama
      - Comedy
      - Documentary
      - Thriller
      - Sci-Fi
      - Action
      - Romance
      - Animation
      - Silent
      - Horror
    formula: ""
    folder: ""
    hideZero: false
  - color: "#f59e0b"
    icon: ⭐
    label: Rating
    key: Rating
    type: stars
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Released
    key: Release_Year
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📺
    label: Seen On
    key: Platform
    type: select
    options:
      - Cinema
      - Streaming
      - Borrowed
      - Owned
      - Festival
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏁
    label: Watched
    key: Date_Watched
    type: date
    options: []
    formula: ""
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
  - color: "#a855f7"
    icon: 📖
    label: SYNOPSIS
    key: Synopsis
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#a855f7"
    icon: 🎞️
    label: BEST MOMENTS
    key: Timestamps
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#a855f7"
    icon: 📝
    label: MY TAKE
    key: Review_Notes
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#a855f7"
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
Release_Year: "2022"
Genre: Sci-Fi
Director: Dan Erickson (creator)
Review_Notes: |-
  [[Jonas Reuter]] put this on with a frozen pizza on the evening of 14 February, at the end of the worst week of the winter, and asked no questions. We watched it on Fridays from then until 21 March, one or two episodes at a time, which makes it the television of the launch.

  The premise is a joke about **work-life balance taken literally**, and I was the ideal audience: that week I would have paid for the procedure. By episode three I had changed my mind. The people on the severed floor never rest. For them every lift door opens straight onto the next working day. What the series understands is that the part of you that does the work also needs to have had the evening.

  - The office is the best thing in it. Jonas wants the corridors. I want the absence of a single cable.
  - The rewards for good work are a finger trap, a caricature portrait and five minutes of music. I have sat in recognition programmes with less self-knowledge.
  - The numbers they sort are never explained. They are grouped by how they *feel*. This is closer to backlog triage than I would like.

  Why only four stars: it withholds answers past the point where withholding is a style, and the last episode stops at the top of a breath.

  The [[💳 Film streaming]] subscription existed for this and nothing else. Once we had finished we never opened it again, which the Sunday money check found out in April.

  **Friday log**

  - **21 March.** Finished. Diagnosis in the morning, finale at night. Jonas talked about the corridors for ten minutes and I let him.
  - **7 March.** Four days to launch. One episode, and I was asleep before the end of it. Jonas says I did not miss the good part, which means I did.
  - **28 February.** Two episodes. I have started saying good morning to Priya in the lift in a flat voice. She has not seen it.
  - **14 February.** Episode one, frozen pizza. People who never take their work home. Nobody mentioned what day it was.
Timestamps: |-
  - **The first morning on the table**: the cleanest opening of anything I saw this year.
  - **The break room.** One apology, read until it is believed.
  - **The last forty minutes of the series**, which should be watched without a phone in reach.
syl-icon: 🏢
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-02-14
updated: 2025-04-06
demo: true
---

```sylvics-view
EntityDashboardHero
```
