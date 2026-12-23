---
Priority: 🔴 P1
Energy: 🔋 Charging
TimeEstimate: ⏱️ 2h+
scheduled-date: 2025-04-22
due-date: 2025-05-12
completed-date: 2025-05-13
Related_Projects:
Related_Goals:
Related_Course: "[[00. Statistics for Product Decisions I Hub]]"
Weight: 0.35
Format: 🧩 Problem Set
Grade: 77
notes: |-
  **Brief:** design, size and read one test from start to finish. Hypothesis written before the data, sample size justified, result reported with its uncertainty, and a paragraph on what you would *not* conclude.

  I used the real one: the auto-triage test I had sized in [[📌 Design the triage A-B test]] with [[Bao Nguyen]]. [[🎓 Lecture 9 - A-B tests and their traps]] landed the same evening the test started, which is the only time this year the course and the job have kept the same calendar.

  **What went in**

  - One primary metric, chosen in advance: *time to first triage*.
  - The sizing, with my arithmetic shown, including the first attempt where I forgot that dispatchers are not independent of their depot.
  - The readout as I gave it at work on 8 May: **down 18 percent, somewhere between 9 and 27**.
  - Three things I did not look at until the end, and one I looked at early and should not have.

  > [!note] Late
  > Due on Monday the 12th, the day the new structure started at work. It went in on Tuesday the 13th. One day, no excuse offered and none asked for; the penalty is in the mark.

  The sentence I am proudest of is the dull one: *the interval does not include zero, and it does include an effect half the size we hoped for*.
Subtasks:
  - text: Write the hypothesis and the one primary metric down before any data
    completed: true
  - text: Size the test with Bao and show the arithmetic, wrong first attempt included
    completed: true
  - text: Leave the result alone until the test has run its length
    completed: false
  - text: Report the effect with its interval, as I gave it at work on 8 May
    completed: true
  - text: Write the paragraph on what I would not conclude
    completed: true
  - text: Hand it in, one day late, on Tuesday the 13th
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
  - "[[🎓 Lecture 9 - A-B tests and their traps]]"
  - "[[📌 Design the triage A-B test]]"
  - "[[Bao Nguyen]]"
  - "[[🔤 p-value]]"
Submission_Files:
  - "[[📌 Design the triage A-B test]]"
Feedback: |-
  **77 / 100**, after the late deduction. [[Hale Winter]]:

  - *This is what the course is for.* A real decision, sized before it was run.
  - Lost marks on the depot clustering: I noticed it, said so, and then analysed as if I had not.
  - He liked the list of things I refused to conclude.
  - Petra Novak added a note in green that the early look deserves a paragraph, not a clause.

  Best mark of the spring, on the piece of work I would have done anyway.
Dashboard_Header_Color: "#3b82f6"
syl-icon: 🧪
Task_Status: ✅ Completed
Related_Links_Urls: []
created: 2025-04-22
updated: 2025-05-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
