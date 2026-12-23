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
Title: The best stats you've ever seen
Creator: Hans Rosling
URL: https://www.youtube.com/watch?v=hVimVzgtD6w
Tags:
  - talk
  - charts
  - course
Rating: ⭐⭐⭐⭐
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/5. 🎬 Videos/The best stats you've ever seen Cover.jpg]]"
Topics:
  - economics
  - health
  - history
  - statistics
Last Reviewed: 2025-04-30
Duration: 00:20
cssclasses:
  - sylvics-dashboard
  - preserve-scroll
Favorite: false
Quick_Jots: |-
  [[Hale Winter]] played this in [[🎓 Lecture 2 - Describing data without lying]], standing beside the screen in his cardigan with the remote held like a conductor's baton. A Swedish professor of global health, on a stage in 2006, with twenty minutes and a chart that moves. I watched it again at home the same night with the sound up, which is the right way.

  **What happens in it**

  - He starts with a test he gave his own students, pairs of countries and which has the higher child mortality. They did worse than guessing. His conclusion is not that they knew nothing: it is that they knew something **out of date** and were sure of it.
  - Then the chart. Every country is a bubble, family size along the bottom, life expectancy up the side, and he presses play on forty years. The two clumps everybody carries in their head, *us* and *them*, slide into one.
  - Then he takes one bubble apart. An average for a whole region hides countries as far apart as the regions were. Then a country hides its own richest and poorest fifth.
  - He finishes by asking for publicly funded data to be let out of its databases, searchable and free.

  **What I took**

  - **An average is a place where nobody lives.** I have said *show me Tuesday* at work for a year. This is the same sentence with better graphics.
  - Motion is an argument. The chart does not prove anything a table could not, but nobody has ever gasped at a table.
  - He commentates like a horse race. The delight is doing work: I remembered the numbers.

  It is why [[🧭 Five questions to ask a chart]] has *compared with what* in the middle of it. Filed under [[00. Statistics for Product Decisions I Hub]].

  **Shown by:** Hale Winter, lecture 2
vid_lit_notes:
  - "[[📖 Huff on charts that lie]]"
  - "[[📖 Spiegelhalter on asking a question of data]]"
Linked_Skill: "[[♦️ Statistics for decisions]]"
sylvics-up: "[[🎬 0. Videos Masterpage]]"
syl-icon: 🫧
Dashboard_Prefix: VIDEO
Cover_Alignment: Right
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-01-28
updated: 2025-04-30
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> My notes, not a transcript. Times rounded.
>
> - **[1:00](https://www.youtube.com/watch?v=hVimVzgtD6w&t=60s)** The student test, and the line about the chimpanzees doing better
> - **[4:00](https://www.youtube.com/watch?v=hVimVzgtD6w&t=240s)** First run of the bubbles from the early 1960s. Watch Asia
> - **[8:00](https://www.youtube.com/watch?v=hVimVzgtD6w&t=480s)** Income this time: the shape with two humps that became one
> - **[11:00](https://www.youtube.com/watch?v=hVimVzgtD6w&t=660s)** Splitting a region into its countries. The spread inside is the story
> - **[14:00](https://www.youtube.com/watch?v=hVimVzgtD6w&t=840s)** Splitting a country. Same again
> - **[16:00](https://www.youtube.com/watch?v=hVimVzgtD6w&t=960s)** The plea for open data, and the tool his family built to draw it
>
> > [!note] 30 April
> > Used his trick for the triage numbers: one average, then split by customer, then by day. The average said the Exceptions Inbox was fine. Tuesday said otherwise. It went into the [[Launch metrics dashboard]] as a chart per day and into issue 38, [[📝 Issue 38 - The chart that won the meeting]].
>
> For the course: this is [[🔤 Median]] and spread taught without either word being said.

```sylvics-view
EntityDashboardHero | {section: 1}
```
