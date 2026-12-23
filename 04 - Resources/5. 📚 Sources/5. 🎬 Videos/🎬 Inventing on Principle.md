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
Title: Inventing on Principle
Creator: Bret Victor
URL: https://vimeo.com/906418692
Tags:
  - talk
  - rewatch
  - principles
Rating: ⭐⭐⭐⭐
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/5. 🎬 Videos/Inventing on Principle Cover.jpg]]"
Topics:
  - technology
  - design
  - philosophy
Last Reviewed: 2025-01-18
Duration: 00:54
cssclasses:
  - sylvics-dashboard
  - preserve-scroll
Favorite: true
Quick_Jots: |-
  A conference talk from 2012. I have watched it **every January since 2021**, the way other people rewatch a film at Christmas. This year on Saturday the 18th, after climbing, with Jonas sawing a shelf for the cat in the next room.

  Two talks in one:

  - **The first half is demos.** His claim is that people who make things need to *see what they are doing while they do it*. He changes a number in some code and the picture of a tree changes as he drags. He scrubs backwards through time in a small game. He shows an algorithm with its values written beside each line. None of it is about programming, really. It is about the gap between making a change and finding out what it did.
  - **The second half is the reason I come back.** He says he works this way because he holds a *principle*, something specific enough to tell him what is wrong with the world and what to do on a Monday, and that a life can be organised around one. He is careful to say it is a choice and not the only one.

  > [!note] This year's answer
  > Mine, if I am made to say it: **a hard thing should be made plain without being made false.** That is [[🎭 The Clear Explainer]], and it is also the newsletter, and most of what I do in a spec.

  What I argue with every year: a principle is easier to hold when you choose your own problems. Most of mine arrive in a planning meeting. That argument finally became a note in September: [[💎 Important problems are chosen and not assigned]].

  **Times watched:** 5

  **Concepts & Permanent Notes:** [[💎 Writing is how I find out whether I understand]] · [[⚓ Say the plain thing]] · [[🧭 Craft]]
vid_lit_notes:
  - "[[📖 Hamming on important problems]]"
  - "[[📖 Bush on the memex]]"
Linked_Skill: ""
sylvics-up: "[[🎬 0. Videos Masterpage]]"
syl-icon: 🌲
Dashboard_Prefix: VIDEO
Cover_Alignment: Right
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-01-18
updated: 2025-09-27
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> My notes, not a transcript. Times rounded, from the fifth viewing.
>
> - **[2:00](https://vimeo.com/906418692#t=120s)** The principle, stated once and plainly: makers need an immediate connection to what they make
> - **[4:00](https://vimeo.com/906418692#t=240s)** The tree. Change the code, the picture changes. Then he drags a number like a slider and *finds* an effect he would never have typed
> - **[11:00](https://vimeo.com/906418692#t=660s)** The game: time as something you can rewind, with the character's whole future path drawn on screen
> - **[17:00](https://vimeo.com/906418692#t=1020s)** An algorithm with every value shown as it runs. I do not write code and I followed it, which is his point
> - **[23:00](https://vimeo.com/906418692#t=1380s)** A circuit, drawn so that you can see the current
> - **[29:00](https://vimeo.com/906418692#t=1740s)** Animation by moving the thing with your hand instead of setting keyframes
> - **[35:00](https://vimeo.com/906418692#t=2100s)** The turn: this is not about tools, it is about having something you believe is *wrong* and feeling responsible for it
> - **[40:00](https://vimeo.com/906418692#t=2400s)** Other people who lived by one idea, each for decades. He is not asking for mine to be noble
> - **[50:00](https://vimeo.com/906418692#t=3000s)** The three ways to spend a working life as he sees them: a craft, a problem, or a principle
>
> **Each January I write one line here.**
>
> - 2023: *I do not have one.*
> - 2024: *Something about systems. Not a principle, a topic.*
> - 2025: *Make it plain without making it false.*

```sylvics-view
EntityDashboardHero | {section: 1}
```
