---
tags:
  - project
Area: "[[0. Career Masterpage]]"
Project_Status: 🏆 Achieved
syl-icon: 📥
Progress: 100
scheduled-date: 2025-01-06
due-date: 2025-02-18
completed-date: 2025-03-28
Related_Goals:
  - "[[🎯 Launch the Exceptions Inbox to every customer]]"
Related_Skills:
  - "[[♦️ Product discovery]]"
  - "[[♦️ Hard conversations]]"
  - "[[♦️ Statistics for decisions]]"
notes: |-
  **People:** [[Priya Raman]] (engineering counterpart), Nadia Rahimi (QA), Yuki Tanaka (release notes), [[Amara Diallo]] (support), [[Hélène Marchand]] (customers), [[Bao Nguyen]] (metrics), [[Dov Almasi]] (sponsor). Run from the third floor of [[☕ Quay House]].

  **The story in dates**

  1. 12 February: go or no-go. I recommended the slip, against Sales: [[📜 Slip the launch from 18 February to 11 March]].
  2. 3 March: second load test green. 5 March dry run, 10 March pre-mortem.
  3. 11 March, 21:00: launch.
  4. 12 March, 02:40: auto-triage rolled back after duplicates from 23:40. All clear at 03:15.
  5. 20 March: auto-triage restored on rules rewritten from support data.
  6. 28 March: closed.

  After closing, three more tasks hung off it because they had nowhere better to live: the triage A-B test, its readout on 8 May, and Stellan Berg's twelve points. Fifteen tasks in all.

  The discovery work that fed it came from the pilot and is the best use of [[♦️ Product discovery]] I made all year: one morning on a dispatch floor.

  **Related:** [[📜 Roll back auto-triage on launch night]] · [[☕ Launch retrospective]] · [[📂 Exceptions Inbox pilot with Kestrel Cargo]] · [[💎 My launch estimates ignore every launch I have seen]] · [[Launch metrics dashboard]]
Confidence: 6
Ease: 3
Financial_Profile:
Impact: 9
constraints: ""
outcome: |-
  Take the Exceptions Inbox from one pilot customer to **every customer of [[🏢 Halden Freight Systems]]**, with auto-triage on, so that a dispatcher opens a list short enough to read.

  Planned for 18 February. Launched 11 March. Stable and closed on 28 March. **Achieved, late**, and the lateness is part of the record.
progress_feedback: ""
success_criteria: |-
  - [x] Readiness checklist signed by every owner
  - [x] Load test green at full expected volume (3 March, at the second attempt)
  - [x] Support trained before launch day ([[📌 Record the support training session]])
  - [x] Sales know which plans include it ([[📌 Draft the packaging note for Sales]])
  - [x] Release notes a customer would actually read ([[📌 Write the release notes with Yuki]])
  - [x] Live for every customer
  - [x] Auto-triage on and stable for a week (restored 20 March)
risks: |-
  - **The load test is too gentle.** Nadia Rahimi said so in January and I let a compromise stand. It failed at a third of expected volume on 11 February.
  - **Sales has promised February** to five customers by name.
  - Auto-triage is new code on an old event stream.
  - One staff engineer who understands all of it. If [[Priya Raman]] is ill on launch night, there is no launch night.
  - My own estimate, which I trusted more than I had any reason to.
Tracking_Start:
Total_Time: 21.5
Time_Logs:
  - date: 2025-03-28
    hours: 1.5
    text: "Closing note written. The first line is about the estimate, not the incident"
  - date: 2025-03-19
    hours: 0
    text: "Blameless retrospective, ninety minutes, five changes agreed"
  - date: 2025-03-18
    hours: 3
    text: "Incident write-up with Priya"
  - date: 2025-03-12
    hours: 0
    text: "Rolled back in four minutes because Priya had already written down how"
  - date: 2025-03-11
    hours: 6.5
    text: "Launch night, 21:00 to the all clear"
  - date: 2025-02-21
    hours: 0
    text: "All five customers called. None lost"
  - date: 2025-02-19
    hours: 2.5
    text: "Replan for 11 March"
  - date: 2025-02-12
    hours: 4
    text: "Slip memo, until midnight"
  - date: 2025-01-30
    hours: 2
    text: "Three launch metrics agreed with Bao"
  - date: 2025-01-10
    hours: 2
    text: "Readiness checklist, final read-through"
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
Finances: 📈 Generating
Dashboard_Prefix: PROJECT
Dashboard_Prefix_Color: "#c084fc"
Practice_Hours: 21.5
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Project - Exceptions Inbox general availability Banner.png]]"
created: 2025-01-06
ICE_Score: 6.0
updated: 2025-05-08
demo: true
---

```sylvics-view
EntityDashboardHero
```
