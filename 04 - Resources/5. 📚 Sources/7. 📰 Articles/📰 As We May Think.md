---
ContentType: Media
Type: Article
Article_Status: ✅ Finished
Author: Vannevar Bush
URL: https://en.wikipedia.org/wiki/As_We_May_Think
Rating: ⭐⭐⭐⭐
Favorite: false
cssclasses:
  - preserve-scroll
  - sylvics-fullscreen
  - sylvics-up
  - sylvics-dashboard
Created: 2025-01-24
Tags:
  - technology
  - history
  - note-taking
Published: 1945-07
Cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/5. 📚 Sources/7. 📰 Articles/As We May Think Cover.jpg]]"
Quick_Jots: |-
  - Read on Friday 24 January, the evening I finished Meadows, and finished on Saturday morning. Long for an essay: most of an hour.
  - Published in July 1945 by the man who had run American wartime research. He is asking what scientists should do with themselves now.
  - Every linked-notes tool I have used and abandoned quotes this essay on its website. I had never read it. Four rebuilt systems, and I had not read the founding document.
  - The first half is a tour of gadgets that did not happen, in loving detail: dry photography, a camera worn on the forehead, a machine that types what you say. The second half is the one that mattered.
  - He imagined the links. He did not imagine that I would spend three years arranging them and not writing.
  - Read beside [[🏛️ Ada Lovelace]], who was a century ahead of him on what a machine can and cannot do for thought: [[💬 The Analytical Engine has no pretensions]]. The memex originates nothing either. It keeps the trail, and the person at the desk still has to think.
Core_Thesis: The record of what people know is growing faster than anyone's ability to find things in it, and the reason is how we file. An index puts each item in one place under one heading. **The mind does not work by headings but by association**, one thought calling up the next. So build a device that stores everything a person reads and writes and lets them tie any two items together into a trail that can be followed, kept and handed to someone else.
Linked_Skill: ""
sylvics-fullscreen: true
sylvics-up: "[[📰 0. Articles Masterpage]]"
Dashboard_Theme: Article
Header_Schema:
  - color: "#06b6d4"
    icon: 🚦
    label: Status
    key: Article_Status
    type: select
    options:
      - 📥 Inbox
      - ⏳ In Progress
      - ✅ Finished
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ✍️
    label: Author
    key: Author
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏷️
    label: Topics
    key: Tags
    type: multi_select
    options:
      - clipping
      - technology
      - science
      - business
      - politics
      - health
      - culture
      - philosophy
      - economics
      - society
      - history
      - self-improvement
      - career
      - estimation
      - note-taking
      - productivity
      - reading
      - statistics
      - stoicism
      - systems
      - writing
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
    label: Published
    key: Published
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🌐
    label: Read Online
    key: URL
    type: url
    options: []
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
  - color: "#06b6d4"
    icon: 📋
    label: Overview
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🎯
    label: CORE THESIS
    key: Core_Thesis
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#06b6d4"
    icon: ⚡
    label: QUICK JOTS
    key: Quick_Jots
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
  - color: "#06b6d4"
    icon: 🔗
    label: Links
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 💬
    label: QUOTES
    key: Quotes_list
    type: link_list
    folder: 04 - Resources/4. 🧠 Micro-Knowledge/1. 💬 Quotes
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a quote
  - color: "#06b6d4"
    icon: 🧩
    label: KEY CONCEPTS
    key: Concepts_list
    type: link_list
    folder: 04 - Resources/4. 🧠 Micro-Knowledge/5. 🧩 Concepts
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a concept
  - color: "#06b6d4"
    icon: 📖
    label: LITERATURE NOTES
    key: Lit_Notes_list
    type: link_list
    folder: 05 - Literature
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a literature note
  - color: "#06b6d4"
    icon: 💎
    label: PERMANENT NOTES
    key: Perm_Notes_list
    type: link_list
    folder: 06 - Permanent
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
    addLabel: + Link a permanent note
  - color: "#06b6d4"
    icon: 🏛️
    label: RELATED FIGURES
    key: Related_Figures_list
    type: link_list
    folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/🏛️ Figures
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    addLabel: + Link a figure
  - color: "#06b6d4"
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
  - color: "#06b6d4"
    icon: ⏹️
    label: END OF TABS
    key: ""
    type: end_tabs
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 💡
    label: TAKEAWAYS
    key: action_takeaway_sec
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 📰
    label: ARTICLE NOTES
    key: content_sec
    type: canvas_break
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Dashboard_Background: 99 - Meta/4. Attachments/3. Sylvics Art/Banners/Futuristic SciFi Library.png
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Cover_Alignment: Right
Inherit_Blueprint: ""
Quotes_list:
  - "[[💬 The Analytical Engine has no pretensions]]"
Concepts_list:
  - "[[🧩 Literature and permanent notes]]"
Lit_Notes_list:
  - "[[📖 Bush on the memex]]"
Perm_Notes_list:
  - "[[💎 An idea is found by what it connects to and not by where it is filed]]"
Related_Figures_list:
  - "[[🏛️ Ada Lovelace]]"
syl-icon: 🗄️
Dashboard_Prefix: ARTICLE
updated: 2025-01-25
demo: true
---

```sylvics-view
EntityDashboardHero | {section: 0}
```

> [!syl-hidden]
> - Stop asking where a note belongs. Ask what it should be next to. This is [[💎 An idea is found by what it connects to and not by where it is filed]], and it is also why system two, the one with the deep folders, ended with 600 deleted notes.
> - A trail is something you build by using it. A map made in advance is filing with extra steps.
> - The tool in the essay is a desk. It is finished, and its owner sits down at it and works. I noticed that.

```sylvics-view
EntityDashboardHero | {section: 1}
```

> [!syl-hidden]
> **The problem.** Research had become so specialised that a finding could be lost for a generation simply because nobody who needed it could find it. His example is Mendel. The bottleneck is no longer discovery but retrieval.
>
> **The gadgets.** A long middle section extrapolating from the technology of 1945, mostly microfilm. It is charming and almost entirely wrong in its particulars, which is a useful thing to see a very clever person be.
>
> **The memex.** A desk with screens, a keyboard and levers, holding a private library on film. The owner can call up any two items side by side and join them, and a chain of such joins is a trail with a name. He imagines trails being inherited, and a new profession of people who make them for others.
>
> **What followed.** The next day I watched the highlights of [[🎬 The Mother of All Demos]], in which Engelbart, who read this essay as a young man, shows a working version twenty-three years later. Then I filed both under [[04. 🗃️ Notes & Writing]], which did not exist yet in any useful sense and had four links in it.
>
> Notes: [[📖 Bush on the memex]].

```sylvics-view
EntityDashboardHero | {section: 2}
```
