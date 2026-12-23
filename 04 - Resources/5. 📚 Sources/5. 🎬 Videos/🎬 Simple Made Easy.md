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
Title: Simple Made Easy
Creator: Rich Hickey
URL: https://www.youtube.com/watch?v=SxdOUGdseq4
Tags:
  - talk
  - engineering
  - priya
Rating: ⭐⭐⭐⭐
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/5. 🎬 Videos/Simple Made Easy Cover.jpg]]"
Topics:
  - technology
  - design
Last Reviewed: 2025-03-19
Duration: 01:01
cssclasses:
  - sylvics-dashboard
  - preserve-scroll
Favorite: false
Quick_Jots: |-
  [[Priya Raman]] has sent this talk to every product manager she has worked with, and I was the last to watch it. A conference keynote from 2011, an hour, by a programming-language designer. I watched it on a Saturday afternoon, four days before a go or no-go meeting, **to understand why she keeps saying no to things I think are small.**

  The whole talk hangs on two words that I had been using as one:

  - **Simple** is about the thing itself: one strand, not twisted together with anything else. You can check it by looking.
  - **Easy** is about me: near to hand, familiar, already installed. It depends on who is asking.

  He says we pick easy and call it simple, and that the bill arrives later, when the strands we braided together cannot be changed one at a time. He has an old word for the braiding and I have started using it in my head. The definition is in [[🔤 Simple versus easy]], etymology included.

  **What it explained about Priya**

  - When I asked for the digest to *also* mute an exception, I was asking her to tie two things together because the screen was nearby. Easy for me. Not simple for her.
  - Her question in design review, *what does this know about that it should not*, is the talk in nine words.
  - She is not being slow. She is declining to make next year's change impossible.

  Where I do not follow him: half the examples are about programming constructs I cannot judge. I took the argument and left the list.

  **After Watching**

  - [x] Tell Priya I watched it, and which objection I now understand
  - [x] Split the digest and the mute into two separate asks in the spec
  - [x] Stop writing *simple* in a spec when I mean *quick*
  - [ ] Watch the follow-up talk she recommended

  **Concepts & Permanent Notes:** [[📰 Choose Boring Technology]] · [[💎 The structure of a system explains more than the people in it]] · [[💎 Reality has more detail than any plan can hold]]
vid_lit_notes:
  - "[[📖 Salvatier on the detail in reality]]"
  - "[[📖 Meadows on why systems surprise us]]"
Linked_Skill: ""
sylvics-up: "[[🎬 0. Videos Masterpage]]"
syl-icon: 🪢
Dashboard_Prefix: VIDEO
Cover_Alignment: Right
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-02-07
updated: 2025-03-19
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> My notes, not a transcript. Times are approximate.
>
> - **[3:00](https://www.youtube.com/watch?v=SxdOUGdseq4&t=180s)** The two words and where they come from: one fold, and lying near
> - **[9:00](https://www.youtube.com/watch?v=SxdOUGdseq4&t=540s)** Easy is relative. Simple can be checked by anyone who looks
> - **[15:00](https://www.youtube.com/watch?v=SxdOUGdseq4&t=900s)** We can only keep a few things in our heads at once, so tangled things defeat us quickly. Compare [[🧩 Working memory limits]]
> - **[22:00](https://www.youtube.com/watch?v=SxdOUGdseq4&t=1320s)** His juggler: every extra thing tied to another is one more ball
> - **[31:00](https://www.youtube.com/watch?v=SxdOUGdseq4&t=1860s)** *What* something does, *who* does it, *when*, *where*: keep these apart and you can change one
> - **[44:00](https://www.youtube.com/watch?v=SxdOUGdseq4&t=2640s)** A table of tangled things and their plain alternatives. Mostly beyond me
> - **[52:00](https://www.youtube.com/watch?v=SxdOUGdseq4&t=3120s)** Simplicity is a choice made early and paid for at the start. Ease is paid for later, by somebody else
> - **[58:00](https://www.youtube.com/watch?v=SxdOUGdseq4&t=3480s)** He ends on the claim that reliability starts from simplicity and nothing can be added afterwards to make up for its absence
>
> 19 March, after the blameless retro: I sat through the whole of it with this talk in my head and heard Priya ask her question twice. Nobody said *I told you so*. She did not need to.

```sylvics-view
EntityDashboardHero | {section: 1}
```
