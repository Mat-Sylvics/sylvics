---
sylvics-fullscreen: true
ContentType: Media
Dashboard_Theme: Video
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Retro TV Screen Room.png
Header_Schema:
  - color: "#ef4444"
    icon: 🚦
    label: Status
    key: Video_Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ Consuming
      - 🗂️ Library
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ✍️
    label: Creator
    key: Creator
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⏱️
    label: Duration
    key: Duration
    type: duration
    options: []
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
    icon: 🏷️
    label: Topics
    key: Topics
    type: multi_select
    options:
      - crypto
      - finance
      - economics
      - technology
      - ai
      - politics
      - history
      - philosophy
      - psychology
      - health
      - fitness
      - productivity
      - marketing
      - design
      - communication
      - culture
      - mathematics
      - science
      - statistics
      - systems
      - writing
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎓
    label: Skill
    key: Linked_Skill
    type: folder_select
    options: []
    formula: ""
    folder: 02 - Planning/2. ♟️ Strategy/3. ♦️ Skills
    hideZero: true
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
  - color: "#ef4444"
    icon: ▶️
    label: PLAYER
    key: URL
    type: sylvics_media_player
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: false
  - color: "#ef4444"
    icon: 📝
    label: MY TAKE
    key: Quick_Jots
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#ef4444"
    icon: 📖
    label: LITERATURE NOTES
    key: vid_lit_notes
    type: link_list
    folder: 05 - Literature
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a literature note
  - color: "#ef4444"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    notInText: true
  - color: "#ef4444"
    icon: 📝
    label: NOTES AND TIMESTAMPS
    key: Transcript
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Video_Status: 🗂️ Library
Title: Bayes theorem, the geometry of changing beliefs
Creator: Grant Sanderson (3Blue1Brown)
URL: https://www.youtube.com/watch?v=HZGCoVF3YvM
Tags:
  - explainer
  - bayes
  - course
  - rewatch
Rating: ⭐⭐⭐⭐⭐
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/5. 🎬 Videos/Bayes theorem, the geometry of changing beliefs Cover.jpg]]"
Topics:
  - mathematics
  - statistics
  - psychology
Last Reviewed: 2025-12-08
Duration: 00:15
cssclasses:
  - sylvics-dashboard
  - preserve-scroll
Favorite: true
Quick_Jots: |-
  Tuesday 21 October, home at 21:40 from [[🎓 Lecture 14 - Updating beliefs with Bayes]] with a formula I could copy and not use. Rasmus sent the link on the tram. Fifteen minutes of animation by a mathematician who draws everything in blue and brown. **It stayed.** That was the win for the day and I wrote it down as two words.

  **The picture**

  He takes the old puzzle from [[🔬 Judgment under Uncertainty - Heuristics and Biases]]: a shy, tidy man called Steve, and is he more likely a librarian or a farmer? Everybody says librarian. Then he draws the people.

  - Say there are about twenty farmers for every librarian. Draw **10 librarians and 200 farmers**.
  - Suppose the description fits 40 percent of librarians and 10 percent of farmers. That is **4 librarians and 20 farmers**.
  - So of the 24 people who fit, 4 are librarians. **About one in six.** The description made *librarian* more likely than it was and still left it unlikely.

  Then he turns the people into a square: the width is split by the prior, each strip is filled to the height of its likelihood, and the answer is one shaded area as a share of all the shaded area. The formula in [[📐 Bayes' rule]] is that picture written sideways.

  **What changed in my head**

  - Evidence does not *decide* what I believe. It **moves** what I believed already. If I never wrote down where I started, I cannot say how far I moved.
  - The mistake is nearly always forgetting the wide strip: [[🔤 Base rate]], [[🧩 Base-rate neglect]].
  - He says outright that the point is not to be good at plugging in numbers. It is to remember there was a ratio at all.

  Filed with [[00. Statistics for Product Decisions II Hub]].

  **Rewatched**

  - **8 December.** The night before [[📌 Statistics II - Final exam]]. Drew the square four times from memory with different numbers. It came up in question 3 and I drew it in the margin first.
  - **18 November.** The evening [[Hana Kobayashi]] caught the confounded variable in my port delay project. We ended up drawing the square on the back of the printout to settle a different argument: whether a carrier's one bad month should move its score. It should, a little.
  - **27 October.** Before the Bayes quiz. 7 of 10. The three I lost were arithmetic, not the picture.
  - **21 October.** First time, at the kitchen table with the lecture handout face down.

  **Times watched:** 4

  **Concepts & Permanent Notes:** [[🔤 Prior]] · [[🔭 Bayesian thinking for product bets]] · [[📌 Statistics II - Bayes quiz]] · [[💎 A number without its base rate is a story]]
vid_lit_notes:
  - "[[📖 Tversky and Kahneman on heuristics]]"
  - "[[📖 Spiegelhalter on uncertainty]]"
Linked_Skill: "[[♦️ Statistics for decisions]]"
sylvics-up: "[[🎬 0. Videos Masterpage]]"
syl-icon: 🟦
Dashboard_Prefix: VIDEO
Cover_Alignment: Right
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-10-21
updated: 2025-12-08
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> My notes, not a transcript. Times rounded.
>
> - **[1:00](https://www.youtube.com/watch?v=HZGCoVF3YvM&t=60s)** Why this formula is worth more than its exam marks
> - **[2:00](https://www.youtube.com/watch?v=HZGCoVF3YvM&t=120s)** Steve
> - **[4:00](https://www.youtube.com/watch?v=HZGCoVF3YvM&t=240s)** Counting people instead of multiplying probabilities. The moment it stopped being algebra
> - **[6:00](https://www.youtube.com/watch?v=HZGCoVF3YvM&t=360s)** New evidence should update a belief, not replace it
> - **[8:00](https://www.youtube.com/watch?v=HZGCoVF3YvM&t=480s)** The names: prior, likelihood, posterior. Each one is a piece of the square
> - **[10:00](https://www.youtube.com/watch?v=HZGCoVF3YvM&t=600s)** The square itself
> - **[12:00](https://www.youtube.com/watch?v=HZGCoVF3YvM&t=720s)** When to trust the puzzle: he is fair to the psychologists and to their critics, who ask whether people were ever told the ratio
> - **[14:00](https://www.youtube.com/watch?v=HZGCoVF3YvM&t=840s)** What he hopes you keep
>
> **My own square, for work.** Of exceptions flagged as *customs hold*, most clear by themselves within the day. So a new customs flag on a carrier with a clean record should move me less than the red badge wants it to. This is the argument for [[🔍 Show carrier scores as ranges, not ranks]].

```sylvics-view
EntityDashboardHero | {section: 1}
```
