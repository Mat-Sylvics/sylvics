---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/The Bear Cover.jpg]]"
Title: The Bear
Dashboard_Subtitle: ""
Movies_Status: ⏳ Consuming
Rating: ⭐⭐⭐⭐
Platform: Streaming
Date_Watched: 2025-07-18
Favorite: false
Synopsis: A series, not a film. A young chef from the top end of fine dining comes home to Chicago to run his late brother's sandwich shop, which is in debt, behind on everything and staffed by people who liked it the way it was. He tries to install a system. The kitchen has opinions.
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
Genre: Drama
Director: Christopher Storer (creator)
Review_Notes: |-
  Started on a Friday in the flat part of July, the evening [[Jonas Reuter]] came home early for once. We watched the first two series over nearly three weeks, usually two episodes and then bed, and finished on 6 August.

  [[Emil Reuter]] says it is **accurate and he cannot watch it**. He got through twenty minutes, recognised the ticket machine, and went to stand on his balcony. I believe both halves of that review.

  Why it worked on me in a month when little did:

  - It is about **a system being installed in a team that did not ask for one**. The brigade, the stations, the calling back of every order. I have run that rollout. Mine had fewer knives.
  - The best episode of the first series is close to a single unbroken shot of a service going wrong, about twenty minutes, and I held my breath in my own living room.
  - The quiet ones are better than the loud ones. One man spends a week polishing forks in a far better restaurant and comes back standing differently.

  It made me want to cook, which is the opposite of what a kitchen in crisis should do. [[🪁 Cooking]] has a line from that week about salting earlier.

  What I did not love: everybody shouts, a lot, and the series sometimes mistakes that for depth. A kitchen that loud has a planning problem.

  **Finished:** 6 August
Timestamps: |-
  - **Series one, the one-shot service.** Watch it with nothing else to do.
  - **Series two, the forks.** The best argument for doing a small thing properly since Jiro's egg.
  - **Series two, the Christmas dinner.** Long, crowded and hard to sit through. We paused it once to breathe.
syl-icon: 🔪
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-07-18
updated: 2025-08-07
demo: true
---

```sylvics-view
EntityDashboardHero
```
