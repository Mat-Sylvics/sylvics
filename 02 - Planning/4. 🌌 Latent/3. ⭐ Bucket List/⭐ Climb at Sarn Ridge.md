---
cover: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Bucket - Climb at Sarn Ridge Banner.png]]"
cover-focus: "64%"
tags:
  - bucket-list
BucketList_Status: 🏆 Achieved
date: 2023-06-11
Location: Sarn Ridge, two hours north-east of Port Vellan
Idea: "Climb on real rock at [[🏞️ Sarn Ridge]]: the sandstone edge every climber at Chalkline talks about on Monday. Not a grade. Just to top out on something that was not bolted to a wall by a man called Dario."
Inspiration: |-
  **Wished for since 11 June 2023**, a year into [[🪁 Bouldering]], when [[Caleb Ostrow]] came back from a weekend there with ruined fingertips and could not stop describing the texture.

  I said *next year* that summer, and the summer after. In 2025 it became a real plan, and then in March I hurt a finger and it became a question again.
Vision: Hands on rock that has no colour code. Nobody watching. A view from the top that I got to without stairs. Then tea from Caleb's flask and his opinion of the tea I brought.
Execution: "The planning is in [[📂 First outdoor climbing weekend at Sarn Ridge]]."
Memory: |-
  **Saturday 20 September 2025.** We left at half past seven.

  I topped out on the lower tier on a grade I would be embarrassed by indoors, and it was the best climb of the year. Sandstone is nothing like plastic. There is no tape telling you where the next hold is, and your feet have to decide. Six months of slabs and open hands, which I had resented every Saturday since March, turned out to be exactly the training for it.

  At the top: grass under my hands, then standing up into wind. Caleb handed me the flask and said nothing, which from a physics teacher is high praise.

  Eleven problems tried over the two days, six done. The group named every one of them. The whole weekend is in [[✈️ Sarn Ridge climbing weekend]].

  The finger held. No tape on Sunday.
sylvics-fullscreen: true
Dashboard_Prefix: BUCKET LIST
Header_Schema:
  - color: "#2474f5"
    icon: 🚦
    label: Status
    key: BucketList_Status
    type: select
    options:
      - 📥 Dream
      - 🗺️ Planning
      - ✈️ In Progress
      - 🏆 Achieved
      - 🛑 Archived
    formula: ""
    subFormula: "const arr = v => !v ? [] : (Array.isArray(v) ? v : (typeof v.array === 'function' ? v.array() : [v])); const st = String(p.BucketList_Status || ''); if (/achiev/i.test(st)) return String(p.Memory || '').trim() ? 'Memory written' : 'Memory still to write'; if (/archiv/i.test(st)) return 'Let go'; const s = arr(p.Steps).filter(x => x && typeof x === 'object'); return s.length ? s.filter(x => x.completed === true).length + ' of ' + s.length + ' steps done' : 'No step yet';"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📍
    label: Location
    key: Location
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Dreamed since
    key: ""
    type: formula
    options: []
    formula: "const m = window.moment; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const ach = /achiev/i.test(String(p.BucketList_Status || '')); const v = ach ? d(p['completed-date']) : (d(p.date) || d(p.created)); return v && m ? m(v, 'YYYY-MM-DD').format('D MMM YYYY') : 'Not dated';"
    subFormula: "const m = window.moment; if (!m) return ''; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const ach = /achiev/i.test(String(p.BucketList_Status || '')); const s = d(p.date) || d(p.created); const e = ach ? d(p['completed-date']) : (window.SylvicsToday ? window.SylvicsToday() : m().format('YYYY-MM-DD')); if (ach && !e) return 'Click to date it'; if (!s || !e || s > e) return ach ? 'Achieved' : ''; const a = m(s, 'YYYY-MM-DD'), b = m(e, 'YYYY-MM-DD'); const y = b.diff(a, 'years'), mo = b.diff(a, 'months'), dd = b.diff(a, 'days'); const yr = n => n + (n === 1 ? ' year' : ' years'), mn = n => n + (n === 1 ? ' month' : ' months'), r = mo % 12; const t = y >= 3 ? yr(y) : (y >= 1 ? yr(y) + (r ? ', ' + mn(r) : '') : (mo >= 1 ? mn(mo) : dd + (dd === 1 ? ' day' : ' days'))); return 'On the list for ' + t;"
    subEdit: completed-date|date
    whenLabel:
      key: BucketList_Status
      match: achiev
      label: Done
      icon: 🏆
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#2474f5"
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
  - color: "#2474f5"
    icon: ⭐
    label: DREAM
    key: Idea
    type: textarea
    autoHeight: true
    placeholder: "The dream in a line or two: what, where, with whom."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 💙
    label: WHY I WANT IT
    key: Inspiration
    type: textarea
    autoHeight: true
    placeholder: "The moment it started, and why it has stayed."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 🔭
    label: WHAT IT LOOKS LIKE
    key: Vision
    type: textarea
    autoHeight: true
    placeholder: "The day itself, as if it were happening: what you see, do, hear."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 🗺️
    label: HOW TO GET THERE
    key: Steps
    type: action_items
    noStretch: true
    hideProgress: true
    itemName: step
    itemNames: steps
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 🧭
    label: WHERE IT STANDS
    key: Execution
    type: textarea
    noStretch: true
    autoHeight: true
    placeholder: "What is in the way, what already exists, what you are waiting for."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 🖼️
    label: PHOTOS
    key: Photos
    type: gallery
    slimEmpty: true
    emptyText: "Add a photo: the place, or the day itself"
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 📸
    label: Memory
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 📸
    label: MEMORY
    key: Memory
    type: textarea
    autoHeight: true
    placeholder: "Once it happens: the day, who was there, what it was really like."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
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
  - color: "#2474f5"
    icon: 🌳
    label: BECAME
    key: Became
    type: link_list
    slim: true
    emptyText: "Not yet. Link what it turns into: a goal, a project, a trip"
    folder: "*"
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: false
  - color: "#2474f5"
    icon: 📍
    label: PEOPLE & PLACES
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=04 - Resources/3. 🌐 Entities"
      - "in=03 - Areas/8. 🧘 Spirituality & Meaning/3. 🤲 Service & Altruism/3. Mentorship Hub"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Name:file"
      - "column=Kind:folder"
      - "sort=name"
      - "limit=20"
      - "empty=No person or place is linked yet."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    slimEmpty: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    slimEmpty: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#2474f5"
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
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Prefix_Color: "#f59e0b"
Dashboard_Background: ""
Dashboard_Header_Color: "#2474f5"
sylvics-up: "[[⭐ 0. Bucket List Masterpage]]"
syl-icon: 🧗
Steps:
  - text: "Stop saying next year"
    completed: true
  - text: "The outdoor intro evening at Chalkline"
    completed: true
  - text: "Borrowed shoes, resoled in time"
    completed: true
  - text: "**Ilse's finger test**, passed on 12 September, eight days before"
    completed: true
  - text: "A dry weekend, eight people, two cars"
    completed: true
completed-date: 2025-09-20
Became:
  - "[[📂 First outdoor climbing weekend at Sarn Ridge]]"
Photos:
  - "99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Sarn Ridge climbing weekend - Photo 1.jpg"
  - "99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Sarn Ridge climbing weekend - Photo 2.jpg"
  - "99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Sarn Ridge climbing weekend - Photo 3.jpg"
  - "99 - Meta/4. Attachments/2. My Files/04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/3. ✈️ Travel & Logistics/1. Travels/Sarn Ridge climbing weekend - Photo 4.jpg"
created: 2025-01-19
updated: 2025-09-23
demo: true
---

```sylvics-view
EntityDashboardHero
```
