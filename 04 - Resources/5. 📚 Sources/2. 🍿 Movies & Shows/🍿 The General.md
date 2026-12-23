---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/The General Cover.jpg]]"
Title: The General
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐
Platform: Cinema
Date_Watched: 2025-01-12
Favorite: false
Synopsis: A railway engineer in the American Civil War has two loves, his locomotive and a girl called Annabelle. Spies steal the first with the second on board, and he goes after both, alone, on foot, on a handcar, on a bicycle and finally on another engine. Then he has to bring it all back the way he came.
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
Release_Year: "1926"
Genre: Silent
Director: Buster Keaton and Clyde Bruckman
Review_Notes: |-
  Sunday matinee at [[🪩 The Tannery Cinema]] with [[Jonas Reuter]], first film of the year, about forty people and a radiator that ticked through the quiet parts.

  Jonas says it is a film about trains. I say it is a film about **logistics**: one track, two engines, a fixed amount of firewood, and every joke is a scheduling problem. The pursuit north and the pursuit south are the same route run in opposite directions, so each obstacle he clears on the way out comes back as one he can use on the way home. That is a return leg planned properly, which I see about twice a year at work.

  - Keaton does the stunts himself and never asks to be admired for it. He sits on the coupling rod of a moving engine looking mildly disappointed.
  - The cannon on the flat wagon is a perfect small disaster: the plan is fine, the track curves.
  - The bridge scene used a real locomotive and a real bridge. You can tell, because nothing about it is tidy.

  We argued about trains versus logistics all the way to the tram stop. He drew the track layout on the back of the ticket, to scale, and lost.
Timestamps: |-
  - **The recruiting office**: turned away because he is worth more driving an engine, and nobody thinks to tell him so.
  - **The coupling rod.** He sits down on it to be miserable and the engine carries him off, up and down, into the shed.
  - **The sleeper on the track**: riding the front of the engine, he knocks one loose timber off the rails with another. One take, no trick.
  - **The cannon**, loaded, aimed and then pointed straight at him by a bend in the line.
  - **Under the table** at the enemy headquarters, hearing the whole plan because he came in out of the rain.
  - **The bridge.** A real engine goes into a real river.
  - **The sword** in the last battle, whose blade leaves the handle every time he draws it.
syl-icon: 🚂
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-01-12
updated: 2025-01-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
