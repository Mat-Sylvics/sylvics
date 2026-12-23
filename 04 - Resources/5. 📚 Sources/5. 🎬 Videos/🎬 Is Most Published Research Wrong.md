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
Title: Is Most Published Research Wrong
Creator: Derek Muller (Veritasium)
URL: https://www.youtube.com/watch?v=42QuXLucH3Q
Tags:
  - explainer
  - p-values
  - replication
  - course
Rating: ⭐⭐⭐⭐
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/5. 🎬 Videos/Is Most Published Research Wrong Cover.jpg]]"
Topics:
  - science
  - statistics
  - psychology
Last Reviewed: 2025-07-03
Duration: 00:13
cssclasses:
  - sylvics-dashboard
  - preserve-scroll
Favorite: false
Quick_Jots: |-
  The full title ends in a question mark, which my file system will not have. Thirteen minutes from a science channel in 2016. I watched it on Sunday 4 May straight after finishing the note on [[🔬 Why Most Published Research Findings Are False]], to check that I had understood a paper whose arithmetic I had followed with one finger.

  I had, mostly. The video does the sum with dots:

  - Imagine **1,000 hypotheses**, of which 100 are really true.
  - Tests with decent power find 80 of the 100.
  - Of the 900 false ones, 5 percent pass anyway by chance: **45**.
  - So 125 results get announced and **45 of them are wrong**, more than a third, before anybody has done anything dishonest.

  Then he adds the dishonest part, or the human part: journals prefer surprising positives, so the nulls stay in drawers; and a researcher who tries enough outcomes, cut-offs and subgroups will find *something* under the line. His example is a deliberately silly study showing that chocolate helps people lose weight, run for real, analysed until it gave an answer and reported round the world.

  **For the course:** this is [[🎓 Lecture 8 - Hypothesis tests and what p means]] with pictures. Hale's version used biscuits. Same sum.

  **For work:** we run small experiments all year and celebrate the ones that *win*. I have never once asked how many of the winners would win twice.

  He ends fairly: for all of this, checking each other in public is still the best method anyone has. I agree, and I notice it is also the least comfortable part. Filed under [[00. Statistics for Product Decisions I Hub]].

  **Concepts It Touches:** [[🔤 p-value]] · [[🔤 Statistical power]] · [[🧩 Randomisation]] · [[💎 A significant result is not the same as a true one]] · [[📝 Issue 43 - Significant is not the same as true]] · [[🧪 Report every metric with a range for a month]]
vid_lit_notes:
  - "[[📖 Ioannidis on false findings]]"
  - "[[📖 Wasserstein and Lazar on p-values]]"
Linked_Skill: "[[♦️ Statistics for decisions]]"
sylvics-up: "[[🎬 0. Videos Masterpage]]"
syl-icon: 🍫
Dashboard_Prefix: VIDEO
Cover_Alignment: Right
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-05-04
updated: 2025-07-03
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> My notes, not a transcript. Times rounded.
>
> - **[1:00](https://www.youtube.com/watch?v=42QuXLucH3Q&t=60s)** A respectable journal publishes a study that seems to show people sensing the future. The methods were the normal ones. That is the problem
> - **[3:00](https://www.youtube.com/watch?v=42QuXLucH3Q&t=180s)** What the 5 percent line does and does not promise
> - **[4:00](https://www.youtube.com/watch?v=42QuXLucH3Q&t=240s)** The thousand dots
> - **[6:00](https://www.youtube.com/watch?v=42QuXLucH3Q&t=360s)** Trying things until something passes. The chocolate
> - **[8:00](https://www.youtube.com/watch?v=42QuXLucH3Q&t=480s)** A particle that several labs found and then did not
> - **[9:00](https://www.youtube.com/watch?v=42QuXLucH3Q&t=540s)** The large effort to repeat a hundred psychology studies: about a third held up
> - **[11:00](https://www.youtube.com/watch?v=42QuXLucH3Q&t=660s)** Why nobody is paid to repeat anything
> - **[12:00](https://www.youtube.com/watch?v=42QuXLucH3Q&t=720s)** The ending
>
> > [!note] One correction to my own notes
> > I had written *a p-value of 0.05 means a 5 percent chance the result is false.* It does not. The share of announced results that are false depends on how many true ideas were in the pile to begin with, which is a [[🔤 Base rate]] and nowhere in the p-value. Fixed in [[🔤 p-value]] on 4 May.
>
> 3 July: this note and the paper became issue 43.

```sylvics-view
EntityDashboardHero | {section: 1}
```
