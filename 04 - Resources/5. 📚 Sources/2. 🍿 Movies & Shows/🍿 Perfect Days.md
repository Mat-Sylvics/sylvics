---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/Perfect Days Cover.jpg]]"
Title: Perfect Days
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐⭐
Platform: Cinema
Date_Watched: 2025-07-27
Favorite: true
Synopsis: A man in Tokyo cleans public toilets for a living, and does it properly. He wakes, waters his plants, drives to work with a cassette playing, photographs the light through one tree at lunch, reads at night. Small things interrupt the routine and it holds.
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
Release_Year: "2023"
Genre: Drama
Director: Wim Wenders
Review_Notes: |-
  Sunday matinee at [[🪩 The Tannery Cinema]], thirty-three degrees outside, three weeks into what I had been calling [[🕯️ The flat weeks]].

  I expected a film about humility and got a film about **attention**. He is not resigned to his days; he is *interested* in them. The routine is not a cage he has accepted. It is the thing that lets him notice the tree.

  - The work is shown in full, without irony. Nobody learns a lesson about it.
  - He owns almost nothing and chooses every item of it.
  - The last shot is a face doing several things at once, for a long time. I have no summary of it.

  Walked home the long way. First afternoon in weeks that I did not check how I felt.

  > [!note] What it changed
  > It gave [[🧭 Steadiness]] a picture. I had been treating my routine as scaffolding for the real work; he treats his as the work. It also started the question in [[🏔️ On what deserves attention]].

  **Watched With:** [[Jonas Reuter]]
Timestamps: |-
  - **The morning sequence**, repeated four times and never the same twice.
  - **The lunch bench**: the camera, the tree, the stranger he nods to.
  - **The niece**: an uncle and a niece on bicycles on a bridge, in no hurry about anything.
  - **The drive at the end.**
syl-icon: 🌳
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-07-27
updated: 2025-08-03
demo: true
---

```sylvics-view
EntityDashboardHero
```
