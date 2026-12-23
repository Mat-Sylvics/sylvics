---
cssclasses:
  - sylvics-dashboard
sylvics-up: "[[🍿 0. Movies & Shows Masterpage]]"
sylvics-fullscreen: true
Dashboard_Theme: Movies
Cover_Alignment: Right
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Cyberpunk Neon Cinema.png
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/2. 🍿 Movies & Shows/Babette's Feast Cover.jpg]]"
Title: Babette's Feast
Dashboard_Subtitle: ""
Movies_Status: 🗂️ Library
Rating: ⭐⭐⭐⭐
Platform: Borrowed
Date_Watched: 2025-12-21
Favorite: false
Synopsis: "Two elderly sisters lead a small, strict congregation in a village on the Danish coast in the nineteenth century. A French refugee arrives at their door and cooks for them for fourteen years, boiled fish and bread soup, without complaint. Then she comes into some money and asks one favour: to cook a real French dinner, once."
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
Release_Year: "1987"
Genre: Drama
Director: Gabriel Axel
Review_Notes: |-
  The pre-Christmas film, on the disc [[Agnes Castellan]] lends us every December and asks after in January. Mum's rule is that you watch it hungry. Jonas cooked, so we were not.

  This year it landed differently, because that morning I had done **the sum** on the back of an envelope and stuck it on the fridge: what the sabbatical fund actually buys. Then I sat down to a film in which a woman spends everything she has on one dinner, for twelve people who have agreed in advance not to enjoy it, and it is *not presented as a mistake*.

  What I noticed on the fifth viewing:

  - The guests keep their vow not to mention the food, and the food wins anyway. Old quarrels are settled over the second glass with nobody saying sorry.
  - Only one person at the table knows what he is eating. Everyone else is changed by it without the vocabulary.
  - Her answer, when the sisters realise what it cost, is the whole film. She does not count herself any poorer, because for one evening she was allowed to do her best work. I have never managed to hear it without looking at the ceiling.

  It is a film about [[🪁 Cooking]] as generosity, and about spending a saved thing on purpose. I took it personally and went to look at the envelope again.

  > [!note] For next year
  > Watch it in Averley, with her, hungry.

  **Tradition:** Sunday before Christmas, every year since 2021
Timestamps: |-
  - **The fourteen years**, done in a few minutes: split cod, bread soup, and the household accounts quietly improving.
  - **The procession from the boat**: a live turtle, quails in a cage, cases of wine. The sisters' faces.
  - **The general's first spoonful.** He is the only guest who knows what he is eating, and he looks round the table for somebody to tell.
  - **The quails in their pastry cases**, which he last ate in a famous restaurant in Paris, cooked by a woman. He does not put the two things together and we do.
  - **The kitchen**, seen from the doorway: she works with one boy to carry, and drinks a glass of the good wine standing up.
  - **Outside afterwards**: the old congregation hand in hand round the well, singing under the stars.
  - **The last conversation**, about what the dinner cost.
syl-icon: 🍷
Dashboard_Prefix: MOVIE
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-12-21
updated: 2025-12-27
demo: true
---

```sylvics-view
EntityDashboardHero
```
