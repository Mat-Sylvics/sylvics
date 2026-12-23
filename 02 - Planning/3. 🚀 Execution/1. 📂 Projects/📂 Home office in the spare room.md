---
tags:
  - project
Area: "[[0. Home Masterpage]]"
Project_Status: 🏆 Achieved
syl-icon: 🪑
Progress: 100
scheduled-date: 2025-03-01
due-date: 2025-05-10
completed-date: 2025-06-14
Related_Goals: []
Related_Skills:
  - "[[♦️ Systems thinking]]"
notes: |-
  **No goal attached, on purpose.** Not everything has to ladder up to something. The household twin is [[🛠️ Home office in the spare room]], which has the money and the measurements; this note has the tasks.

  - [[Jonas Reuter]] drew the room to scale, obviously, and was right about the window.
  - The [[📦 Height-adjustable desk]] came second-hand on 5 April, in Farid Mansour's car.
  - The delay was not the desk. It was two boxes of [[🕰️ My father's repair notebooks]], which I read on the floor on a Sunday in May instead of moving them.
  - And then the cable tray: [[✏️ Jot - cable tray is the wrong width]]. Three weeks stalled on a piece of bent steel.

  Pallet has taken the desk. I work around the edge.
Confidence: 8
Ease: 6
Financial_Profile:
Impact: 5
constraints: ""
outcome: |-
  The spare room stops being a box store and becomes **a room I can work in on Mondays and Fridays**: a desk under the window, a door that shuts, nothing on the floor.

  Done 14 June, five weeks after the date I gave it.
progress_feedback: ""
success_criteria: |-
  - [x] Eleven boxes gone or shelved
  - [x] Room measured and drawn ([[📌 Measure the room and draw it with Jonas]])
  - [x] Desk in, at standing height when I want it
  - [x] Shelves on the wall, with permission ([[📌 Ask Henrik about wall shelving]])
  - [x] No cables on the floor
  - [x] A lamp, and the word *finished* said aloud
risks: |-
  - **Rented flat:** nothing goes into a wall without Henrik's yes, and Henrik's yes takes a week.
  - Three floors, no lift, and a desk that weighs what it weighs.
  - The budget. 600 planned, 742 spent.
  - Two of the boxes are Dad's and cannot be sorted like the others.
Tracking_Start:
Total_Time: 16.5
Time_Logs:
  - date: 2025-06-14
    hours: 1
    text: Lamp fitted. Said the word *finished* aloud, to Pallet
  - date: 2025-05-31
    hours: 1
    text: The right cable tray, fitted
  - date: 2025-05-03
    hours: 3
    text: The last boxes shelved, eight weeks late. That was the real delay and it was not about boxes
  - date: 2025-04-05
    hours: 4
    text: Desk collected in Farid's car and carried up three floors
  - date: 2025-03-29
    hours: 2.5
    text: Wall shelving up, with the proper plugs
  - date: 2025-03-21
    hours: 0
    text: Henrik's yes to the shelving, eleven days after I asked. Shelves up on the 29th
  - date: 2025-03-08
    hours: 2
    text: Measured and drawn. The desk goes under the window; I had it against the wall
  - date: 2025-03-01
    hours: 3
    text: First Saturday on the boxes. Dad's two closed again
sylvics-fullscreen: true
sylvics-up: "[[📂 0. Projects Masterpage]]"
cssclasses:
  - dashboard
Header_Schema:
  - color: "#9333ea"
    icon: 🚦
    label: Status
    key: Project_Status
    type: select
    options:
      - 💡 Idea / Brainstorming
      - ⚪ Not Started
      - 📝 Planning
      - 🏃 In Progress
      - ⏳ Waiting / Blocked
      - ⏸️ Paused
      - ❌ Cancelled
      - 🏆 Achieved
      - 🛑 Archived
    formula: ""
    subFormula: "const parts = []; if (p.Finances) parts.push(String(p.Finances)); const ice = parseFloat(p.ICE_Score); if (!isNaN(ice) && ice > 0) parts.push('ICE ' + ice); return parts.join(' · ') || 'Finances';"
    subTitle: Finances
    subFields:
      - key: Finances
        label: What this project does to your money
        type: select
        options:
          - "📈 Generating"
          - "🛡️ Protecting"
          - "💸 Consuming"
          - "⚖️ Neutral"
    folder: ""
    hideZero: false
  - color: "#9333ea"
    icon: 📈
    label: Progress
    key: ""
    type: formula
    options: []
    formula: "const r = window.SylvicsProject ? window.SylvicsProject(p, dv) : null; if (!r) return '--'; return { html: '<span style=\"display:flex;flex-direction:column;width:100%;gap:6px\"><span>' + r.pct + '%</span><span style=\"display:block;height:6px;border-radius:3px;background:rgba(255,255,255,0.1);overflow:hidden\"><span style=\"display:block;height:100%;width:' + r.pct + '%;background:#a855f7\"></span></span></span>' };"
    subFormula: "const r = window.SylvicsProject ? window.SylvicsProject(p, dv) : null; return r ? r.line : '';"
    folder: ""
    hideZero: false
  - color: "#9333ea"
    icon: ⏳
    label: Deadline
    key: ""
    type: formula
    options: []
    formula: "const r = window.SylvicsProject ? window.SylvicsProject(p, dv) : null; const m = window.moment; const d = r ? (r.stage === 'achieved' && r.finished ? r.finished : r.due) : ''; return d && m ? m(d, 'YYYY-MM-DD').format('D MMM YYYY') : 'No deadline';"
    subFormula: "const r = window.SylvicsProject ? window.SylvicsProject(p, dv) : null; if (!r) return ''; const m = window.moment; if (r.stage === 'achieved' && r.finished && r.due && m) return 'Done' + (r.late > 0 ? ' ' + r.late + (r.late === 1 ? ' day' : ' days') + ' late' : (r.late < 0 ? ' ' + (-r.late) + (r.late === -1 ? ' day' : ' days') + ' early' : ' on the day')) + ' · deadline ' + m(r.due, 'YYYY-MM-DD').format('D MMM'); return r.dueLine;"
    subTitle: Dates
    subFields:
      - key: due-date
        label: Deadline
        type: date
      - key: scheduled-date
        label: Started
        type: date
      - key: completed-date
        label: Finished (set when the project is achieved)
        type: date
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🧭
    label: Area
    key: Area
    type: formula_folder_dropdown
    options: []
    formula: "return dv.pages('\"03 - Areas\"').where(p => p.file.name.includes(\"Masterpage\") && p.file.name.startsWith(\"0.\") && p.file.folder.split('/').length === 2);"
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#9333ea"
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
  - color: "#9333ea"
    icon: 📍
    label: WHERE IT STANDS
    key: notes
    type: textarea
    autoHeight: true
    placeholder: "Where the project is today, in a few lines: what is done, what is next, who is on it."
    whenDone:
      key: Project_Status
      match: achiev|archiv|cancel
      label: HOW IT WENT
      icon: 🪞
      placeholder: "How it went, looking back: what worked, what slipped, what you would do again."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 🏁
    label: OUTCOME
    key: outcome
    type: textarea
    autoHeight: true
    placeholder: "What done looks like: the one result this project exists to produce."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 📌
    label: TASKS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=02 - Planning/3. 🚀 Execution/2. 📌 Tasks"
      - "skip=Masterpage"
      - "direction=in"
      - "column=Task:file"
      - "column=Status:Task_Status"
      - "column=Priority:Priority"
      - "column=Due:due-date"
      - "sort=due-date"
      - "done=Task_Status"
      - "limit=30"
      - "empty=No task names this project yet."
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 🎯
    label: GOALS
    key: Related_Goals
    type: link_list
    slim: true
    folder: 02 - Planning/2. ♟️ Strategy/1. 🎯 Goals
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#9333ea"
    icon: ♦️
    label: SKILLS
    key: Related_Skills
    type: link_list
    slim: true
    folder: 02 - Planning/2. ♟️ Strategy/3. ♦️ Skills
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#9333ea"
    icon: 🧭
    label: Plan
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: ✅
    label: SUCCESS CRITERIA
    key: success_criteria
    type: textarea
    autoHeight: true
    placeholder: "How you will know it worked: a short checklist, ticked as each one holds."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: ⚠️
    label: RISKS
    key: risks
    type: textarea
    autoHeight: true
    placeholder: "What could make it fail, and the one you are most worried about."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 🏆
    label: ICE SCORE
    key: ""
    type: ice_score
    compact: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 🗓️
    label: Log
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: ⏱️
    label: TIME LOG
    key: Time_Logs
    type: skill_logger
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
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
  - color: "#9333ea"
    icon: ☕
    label: MEETINGS AND CALLS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=03 - Areas/3. 💼 Business & Career/1. Work"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Meeting or call:file"
      - "column=Date:Date"
      - "column=Type:Type"
      - "sort=Date"
      - "order=desc"
      - "limit=20"
      - "empty=No meeting or call is linked yet."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    slimEmpty: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 📚
    label: SOURCES & NOTES
    key: ""
    type: link_table
    slimEmpty: true
    linkKey: Related_Sources
    linkFolder: 04 - Resources
    folder: ""
    options:
      - "in=04 - Resources"
      - "in=05 - Literature"
      - "in=06 - Permanent"
      - "skip=3. 🌐 Entities"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Note:file"
      - "column=Kind:folder"
      - "sort=name"
      - "limit=20"
      - "empty=No source or note is linked yet."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 👥
    label: PEOPLE & CLIENTS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=04 - Resources/3. 🌐 Entities/1. 👥 People"
      - "in=03 - Areas/8. 🧘 Spirituality & Meaning/3. 🤲 Service & Altruism/3. Mentorship Hub"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Person:file"
      - "column=Kind:folder"
      - "sort=name"
      - "limit=20"
      - "empty=No one is linked yet: a client, a partner, the people doing the work."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    slimEmpty: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#9333ea"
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
Dashboard_Header_Color: "#9333ea"
Finances: 💸 Consuming
Dashboard_Prefix: PROJECT
Dashboard_Prefix_Color: "#c084fc"
Practice_Hours: 16.5
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Project - Home office in the spare room Banner.png]]"
created: 2025-03-01
ICE_Score: 6.3
updated: 2025-06-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
