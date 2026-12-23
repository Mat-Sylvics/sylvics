---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/The Dawn Wall Cover.jpg]]"
Title: The Dawn Wall
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐
Platform: Streaming
Date_Watched: 2025-09-13
Favorite: false
Synopsis: In January 2015 Tommy Caldwell and Kevin Jorgeson spend nineteen days living on the blankest face of El Capitan, trying to free climb a line most people thought had no holds on it. The film goes back through Caldwell's life to explain why this wall and why him. Then one of them gets stuck on a single pitch, and the question changes.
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
Release_Year: "2017"
Genre: Documentary
Director: Josh Lowell and Peter Mortimer
Review_Notes: |-
  Group viewing for [[📂 First outdoor climbing weekend at Sarn Ridge]], a week before we go. Eight of us, one projector, a wall that was not quite white. I had bought a chalk bag that morning and borrowed [[Caleb Ostrow]]'s spare helmet, so I arrived dressed as somebody who climbs outside.

  I watched it as **a film about a finger**. Caldwell lost most of his left index finger to a table saw years before the climb and was told his career was over. He retrained his whole grip around nine fingers. Mine was discharged the day before, after six months, and for a ring finger that only complained. I kept quiet about the comparison and felt it anyway.

  The part everybody talks about is the right one:

  - Jorgeson falls off the same traverse for days, skin gone, taping his fingertips at night.
  - Caldwell is past it and could finish alone.
  - He waits.

  Caleb, who teaches physics, paused it twice to explain the forces in a sideways fall and was told to stop by five people at once.

  > [!note] What I took to Sarn Ridge
  > Not the heroics. The **waiting**. On the Saturday there, when I was the slowest person on every problem, nobody hurried me, and I noticed it because of this film.

  **Watched With:** [[Hana Kobayashi]]
Timestamps: |-
  - **The table saw**, told plainly and without music.
  - **Pitch 15**, the traverse. The middle third of the film lives here.
  - **The portaledge at night**: two men, a phone, and sandpaper for their fingertips.
syl-icon: 🌄
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-09-13
updated: 2025-09-22
demo: true
---

```sylvics-view
EntityDashboardHero
```
