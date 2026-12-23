---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/Toy Story Cover.jpg]]"
Title: Toy Story
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐
Platform: Owned
Date_Watched:
Favorite: false
Synopsis: A boy's favourite toy, a cowboy doll, is replaced overnight by a space ranger who does not know he is a toy. Lost outside the house, the two of them have to get home before the family moves.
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
      - Fantasy
      - Adventure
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
Release_Year: "1995"
Genre: Animation
Director: John Lasseter
Timestamps: |-
  - **Buzz's flight**, falling with style.
  - **The neighbour's room**, which still frightens me a little.
Review_Notes: |-
  Pixar's first feature, and the first film made entirely on computers. It looks simple now and was impossible then.

  It is a film about being replaced at work by something newer and shinier, and about what the old thing still knows. I saw it as a child and understood it as an adult.

  [Read about it on Wikipedia](https://en.wikipedia.org/wiki/Toy_Story).
Reference_URL: https://en.wikipedia.org/wiki/Toy_Story
syl-icon: 🤠
Dashboard_Prefix: MOVIE
created: 2025-09-20
updated: 2025-09-20
demo: true
Immersive_Header: Standard
Minimal_Setup: false
---

```sylvics-view
EntityDashboardHero
```
