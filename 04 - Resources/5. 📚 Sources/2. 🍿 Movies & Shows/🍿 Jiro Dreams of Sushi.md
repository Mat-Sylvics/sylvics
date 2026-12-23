---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/Jiro Dreams of Sushi Cover.jpg]]"
Title: Jiro Dreams of Sushi
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐
Platform: Streaming
Date_Watched: 2025-03-16
Favorite: false
Synopsis: A portrait of Jiro Ono, eighty-five when it was filmed, who runs a ten-seat sushi counter in a Tokyo underground station that held three Michelin stars. He has made the same thing for most of a century and is still, by his own account, trying to get it right. His two sons work in his shadow, one of them at the next board.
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
Release_Year: "2011"
Genre: Documentary
Director: David Gelb
Review_Notes: |-
  Watched after lunch on the Sunday, the day after [[🗓️ Birthday dinner at Salt & Ember]], with a taped finger resting on a cushion. Good timing by accident: I had just spent an evening at [[Emil Reuter]]'s counter watching him do one thing at a time.

  What stayed is not the fish. It is the **apprentice and the egg**. He makes the sweet omelette for months, hundreds of attempts, every one rejected, and when one is finally accepted he cries. Nobody in the film thinks this is excessive. The rice supplier will not sell his best rice to a hotel because, he says, they would not know how to cook it.

  This is [[🧭 Craft]] with nothing added: repetition, a standard that does not move, and attention paid to things a customer will never see, such as how long the octopus was massaged.

  It is also nothing like how I work. I ship twelve things a quarter to a tolerable standard and call the tolerance pragmatism.

  > [!note] The part I argue with
  > The eldest son is past fifty and still second at his father's counter. The film is tender about it and I was less so. A standard that leaves no room for anybody else's name is also a cost, and the film only half counts it.

  I told Emil about it on the Thursday. He has seen it four times and said the egg is the truest thing in it.

  **Watched With:** [[Jonas Reuter]]
Timestamps: |-
  - **The egg**, near the middle. The reason to watch.
  - **The fish market at dawn**: every dealer is a specialist in exactly one animal.
  - **The seating plan**: he notes which guests are left-handed and places the sushi accordingly.
  - **The younger son's own restaurant**, a mirror image of his father's because he is left-handed too.
syl-icon: 🍣
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-03-16
updated: 2025-06-29
demo: true
---

```sylvics-view
EntityDashboardHero
```
