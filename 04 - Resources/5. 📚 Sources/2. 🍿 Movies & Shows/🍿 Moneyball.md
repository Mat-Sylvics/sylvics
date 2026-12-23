---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/Moneyball Cover.jpg]]"
Title: Moneyball
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐
Platform: Borrowed
Date_Watched: 2025-04-20
Favorite: false
Synopsis: "The 2002 Oakland Athletics have a third of the richest team's budget, so their general manager stops buying players the way scouts like them and starts buying what the numbers say wins games: **getting on base**. Everybody he works with thinks he has lost his mind, and then the team wins twenty in a row."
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
Genre: Drama
Director: Bennett Miller
Review_Notes: |-
  Easter Sunday evening in Averley, on a disc from the library shelf, with [[Jonas Reuter]] and my sister half watching, everyone full of lunch.

  The reason it is here: it is the most entertaining argument I know for what [[00. Statistics for Product Decisions I Hub]] is trying to teach me. The scouts are not stupid. They are **pricing the wrong variable with great confidence**, which is most roadmap meetings.

  - The film is kinder to the numbers than a statistician would be. One season is a small sample, and it knows that only at the very end.
  - I know nothing about baseball and it did not matter.
  - Jonas's verdict: a film about a man who cannot watch his own work. He meant it as a compliment.

  Four stars, one of them for the timing: two weeks after a midterm that told me I price a few things wrongly myself.
Timestamps: |-
  - **The scouts' table**, early on: a room of experienced men judging players by how they look and carry themselves. He keeps asking what problem they are trying to solve, and nobody answers the question he asked.
  - **Teaching a catcher to play first base.** The plan on paper meets a man who is frightened of the ball.
  - **The afternoon of trades**, done on three phones at once. The only action sequence in the film and nobody stands up.
  - **The twentieth game.** An eleven-run lead disappears, and the player nobody else wanted ends it with one swing.
  - **The clip near the end** of a heavy minor-league batter who falls over rounding first base because he has not noticed the ball left the ground. The whole argument in half a minute.
  - **The drive home**, with his daughter's song playing.
syl-icon: ⚾
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-04-20
updated: 2025-04-22
demo: true
---

```sylvics-view
EntityDashboardHero
```
