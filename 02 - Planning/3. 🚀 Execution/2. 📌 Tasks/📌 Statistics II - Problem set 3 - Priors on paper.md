---
Priority: 🟢 P3
Energy: 🔋 Charging
TimeEstimate: ⏱️ 45m
scheduled-date: 2025-10-28
due-date: 2025-11-04
completed-date: 2025-11-03
Related_Projects:
Related_Goals:
Related_Course: "[[00. Statistics for Product Decisions II Hub]]"
Weight: 0
Format: 🧩 Problem Set
Grade:
notes: |-
  **Formative, not counted.** Complete or incomplete.

  Three updates worked by hand with [[📐 Bayes' rule]], no calculator beyond long division:

  1. A mild [[🔤 Prior]] and strong evidence. The evidence wins at once.
  2. A mild prior and weak evidence. Almost nothing moves, which is correct and unsatisfying.
  3. A **deliberately stubborn prior**: 99 to 1 against, then the same strong evidence three times in a row. It takes all three before the belief crosses halfway.

  The third one is a portrait of a person in a meeting. I did not write that on the sheet.

  Set after the quiz in [[🎓 Lecture 15 - Priors in practice]], where I had dropped three marks on precisely this, so I did it that week while I was still annoyed.

  *Handed in on Monday 3 November, a day early.* I am recording that because it is rare.
Subtasks:
  - text: "Mild prior, strong evidence: work the update by hand"
    completed: true
  - text: "Mild prior, weak evidence: the same, and accept that almost nothing moves"
    completed: true
  - text: Stubborn prior at 99 to 1, the same strong evidence three times running
    completed: true
  - text: Check each conditional points the right way round, after the quiz
    completed: true
  - text: Hand it in on Monday 3 November, a day early
    completed: true
tags:
  - assignment
  - task
Dashboard_Prefix: ASSIGNMENT
Header_Schema:
  - color: "#3b82f6"
    icon: 🚦
    label: Status
    key: Task_Status
    type: select
    options:
      - 📥 Inbox
      - 🗃️ Latent
      - 📋 Queued
      - 📅 Scheduled
      - ⚡ Active
      - ⏸️ Paused
      - 🤝 Delegated
      - ⏳ Waiting
      - ✅ Completed
      - 🛑 Archived
    formula: ""
    subFormula: "const m = window.moment; const day = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const today = window.SylvicsToday ? window.SylvicsToday() : m().format('YYYY-MM-DD'); const st = String(p.Task_Status || ''); const due = day(p['due-date']), fin = day(p['completed-date']); const f = d => m(d, 'YYYY-MM-DD').format(d.slice(0, 4) === today.slice(0, 4) ? 'D MMM' : 'D MMM YYYY'); const n = k => k + (k === 1 ? ' day' : ' days'); if (/complet|done|graded|taken/i.test(st)) { if (!fin) return 'Done'; let s = 'Done ' + f(fin); if (due) { const g = m(fin).diff(m(due), 'days'); s += g > 0 ? ' · ' + n(g) + ' late' : (g < 0 ? ' · ' + n(-g) + ' early' : ' · on the day'); } return s; } if (/cancel|archiv/i.test(st)) return ''; if (!due) return 'No due date'; const left = m(due).diff(m(today), 'days'); return left < 0 ? n(-left) + ' late' : (left === 0 ? 'Due today' : 'Due in ' + n(left));"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🔺
    label: Priority
    key: Priority
    type: select
    options:
      - 🔴 P1
      - 🟠 P2
      - 🟢 P3
    formula: ""
    subFormula: "const parts = []; if (p.Energy) parts.push(String(p.Energy)); const e = String(p.TimeEstimate || ''); const mm = e.match(/^(\\d+):(\\d{2})$/); if (mm) { const h = +mm[1], mi = +mm[2]; parts.push(h && mi ? h + 'h ' + mi + 'm' : (h ? h + 'h' : mi + 'm')); } else if (e) parts.push(e); if (p.Recurrence) parts.push(String(p.Recurrence)); return parts.join(' · ') || 'Energy, estimate, repeat';"
    subTitle: Energy, estimate and repeat
    subFields:
      - key: Energy
        label: What it takes out of you
        type: select
        options:
          - "🔋 Charging"
          - "⚖️ Neutral"
          - "🪫 Draining"
      - key: TimeEstimate
        label: How long it should take
        type: duration
      - key: Recurrence
        label: Does it repeat?
        type: select
        options:
          - "📅 Daily"
          - "📆 Weekly"
          - "🗓️ Monthly"
          - "🗓️ Yearly"
    folder: ""
    hideZero: false
  - color: "#0891b2"
    icon: ⏳
    label: Due
    key: ""
    type: formula
    options: []
    formula: "const m = window.moment; const s = String(p['due-date'] && p['due-date'].toISODate ? p['due-date'].toISODate() : (p['due-date'] || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m ? m(s, 'YYYY-MM-DD').format('D MMM YYYY') : 'No due date';"
    subFormula: "const m = window.moment; const s = String(p['scheduled-date'] && p['scheduled-date'].toISODate ? p['scheduled-date'].toISODate() : (p['scheduled-date'] || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m ? 'Scheduled ' + m(s, 'YYYY-MM-DD').format('D MMM') : 'Not scheduled';"
    subTitle: Dates
    subFields:
      - key: due-date
        label: Due
        type: date
      - key: scheduled-date
        label: Scheduled for
        type: date
      - key: completed-date
        label: Done on (set when the task is completed)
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
  - color: "#0891b2"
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
  - color: "#0891b2"
    icon: 📝
    label: NOTES
    key: notes
    type: textarea
    autoHeight: true
    placeholder: "What this task is about, and once it is done, what happened."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#0891b2"
    icon: ☑️
    label: STEPS
    key: Subtasks
    type: action_items
    hideProgress: true
    itemName: step
    itemNames: steps
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#0891b2"
    icon: 📍
    label: CONTEXT
    key: Context
    type: textarea
    autoHeight: true
    placeholder: "Where and with what: the place, the tool, the moment it fits."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#0891b2"
    icon: ⌛
    label: WAITING ON
    key: Waiting_On
    type: textarea
    autoHeight: true
    placeholder: "Who or what this is waiting on, and since when."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#0891b2"
    icon: 📂
    label: PROJECT
    key: Related_Projects
    type: link_list
    slim: true
    folder: 02 - Planning/3. 🚀 Execution/1. 📂 Projects
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#0891b2"
    icon: 🎯
    label: GOAL
    key: Related_Goals
    type: link_list
    slim: true
    folder: 02 - Planning/2. ♟️ Strategy/1. 🎯 Goals
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#0891b2"
    icon: ⛔
    label: BLOCKED BY
    key: Dependencies
    type: link_list
    slim: true
    folder: 02 - Planning/3. 🚀 Execution/2. 📌 Tasks
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: true
  - color: "#0891b2"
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
  - color: "#0891b2"
    icon: ⏭️
    label: TASKS WAITING ON THIS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=02 - Planning/3. 🚀 Execution/2. 📌 Tasks"
      - "skip=Masterpage"
      - "via=Dependencies"
      - "column=Task:file"
      - "column=Status:Task_Status"
      - "column=Due:due-date"
      - "sort=due-date"
      - "done=Task_Status"
      - "limit=20"
      - "empty=No task is waiting on this one."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#0891b2"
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
  - color: "#0891b2"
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
  - color: "#0891b2"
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
Dashboard_Prefix_Color: "#3b82f6"
cover: ""
Dashboard_Background: ""
cssclasses:
  - dashboard
sylvics-fullscreen: true
sylvics-up: "[[📌 0. Tasks Masterpage]]"
Related_Links:
  - "[[📂 Statistics for Product Decisions]]"
  - "[[🎓 Lecture 15 - Priors in practice]]"
  - "[[🔤 Prior]]"
  - "[[📐 Bayes' rule]]"
Submission_Files:
  - "[[🔤 Prior]]"
Feedback: |-
  **Complete.** Back the following Tuesday with a single tick from Petra Novak on each of the three updates and no corrections, which has not happened to me before on one of these.

  Beside the stubborn one she had written, in green: *and how many more would it take at 999 to 1?* I worked it out on the tram home. **One more.** That is less than I guessed, and the guess is the point: I keep expecting a stubborn [[🔤 Prior]] to need a mountain of evidence when it needs a steady trickle of the same kind.

  No mark, as with all the formative sets; it does not count towards the module mark.
Dashboard_Header_Color: "#3b82f6"
syl-icon: 🧮
Task_Status: ✅ Completed
Related_Links_Urls: []
created: 2025-10-28
updated: 2025-11-11
demo: true
---

```sylvics-view
EntityDashboardHero
```
