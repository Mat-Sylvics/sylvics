---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/Free Solo Cover.jpg]]"
Title: Free Solo
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐
Platform: Streaming
Date_Watched: 2025-03-22
Favorite: false
Synopsis: Alex Honnold prepares to climb El Capitan in Yosemite, about 900 metres of granite, with no rope and no partner. The film follows two years of rehearsal on the route, a new relationship that complicates his certainty, and a camera crew of his friends who are not sure they should be filming at all.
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
Release_Year: "2018"
Genre: Documentary
Director: Elizabeth Chai Vasarhelyi and Jimmy Chin
Review_Notes: |-
  Saturday afternoon, the first Saturday in three years with no wall in it. Yesterday's diagnosis: [[🩹 2025-03-15 - Left ring finger A2 pulley strain]]. I did the first ten minutes of rehabilitation on the living-room floor, put the tape back on and watched a man hang from his fingertips above half a mile of air.

  **Mixed feelings, in order:**

  1. *Envy.* Not of the climb. Of having a body that does what it is asked.
  2. *Recognition.* The preparation is the whole film. He writes every move of the hard pitch in a notebook and rehearses it on a rope until it is boring. That is the opposite of recklessness, and it is how I would like to treat [[🪁 Bouldering]] when I am allowed back.
  3. *Unease.* The people who love him are asked to be fine with it, and mostly manage.

  The detail I keep: on his first attempt he turns round partway up and goes home, with cameras pointed at him. Backing off in front of an audience is the hardest move in the film.

  Caleb messaged from Chalkline with a photo of the new set. I did not open it until Sunday.

  **Open Question**

  Is it **courage** if you do not feel the fear? The film shows a brain scan suggesting his alarm system needs far more than most people's to fire. Mine fires at two metres off a mat, and I am starting to think that is information and not a defect.
Timestamps: |-
  - **The notebook**: every hand and foot of the hardest section written out like a recipe.
  - **The scan.** A machine looks for his fear response and finds it very hard to wake.
  - **The first attempt**, in the autumn: he starts in the dark, stops low on the wall and comes down. Nobody on the crew says what they are thinking.
  - **The crux**, about two thirds of the way up: a choice between a jump and a sideways kick to the opposite wall, both rehearsed on a rope dozens of times.
  - **The cameraman who cannot watch** and turns his back on his own lens for the worst of it.
  - **The top**, a little under four hours after he left the ground. He rings his girlfriend and then goes to train.
syl-icon: 🧗
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-03-22
updated: 2025-03-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
