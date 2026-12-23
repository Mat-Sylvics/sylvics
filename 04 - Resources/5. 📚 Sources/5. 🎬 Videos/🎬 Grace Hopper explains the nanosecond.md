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
Video_Status: 📥 Inbox
Title: Grace Hopper explains the nanosecond
Creator: Grace Hopper
URL: ""
Tags:
  - history
  - computing
Rating: ""
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/5. 🎬 Videos/Grace Hopper explains the nanosecond Cover.jpg]]"
Topics:
  - computing
  - history
Last Reviewed: ""
Duration: ""
cssclasses:
  - sylvics-dashboard
  - preserve-scroll
Favorite: false
Quick_Jots: Short clip of her handing out lengths of wire, each the distance light travels in a nanosecond. Saved on 29 December after the fact note about her compiler.
vid_lit_notes: []
Linked_Skill: ""
sylvics-up: "[[🎬 0. Videos Masterpage]]"
syl-icon: ⏱️
Dashboard_Prefix: VIDEO
Cover_Alignment: Right
Minimal_Setup: false
Immersive_Header: Standard
created: 2025-12-29
updated: 2025-12-29
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```
