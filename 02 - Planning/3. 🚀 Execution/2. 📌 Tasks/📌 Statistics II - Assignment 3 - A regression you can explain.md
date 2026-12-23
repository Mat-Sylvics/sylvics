---
Priority: 🟠 P2
Energy: 🪫 Draining
TimeEstimate: ⏱️ 2h+
scheduled-date: 2025-09-30
due-date: 2025-10-14
completed-date: 2025-10-14
Related_Projects:
Related_Goals:
Related_Course: "[[00. Statistics for Product Decisions II Hub]]"
Weight: 0.05
Format: 📄 Essay
Grade: 69
notes: |-
  **Brief:** fit a simple regression to a dataset of your choice and explain it in one page to someone who has never met a slope.

  I wrote it for a dispatcher. The imagined reader is the whole assignment: no symbols on the page, the [[📐 Least-squares line]] in an appendix.

  - What the line is: the one straight line that is, in total, least wrong about every point.
  - What the slope says: for each extra unit of *this*, we see about that much more of *that*, in these data.
  - What it does **not** say: that changing one would change the other. I wrote that sentence four times.

  Most of it was drafted before Hamburg. The rest was finished **from bed on the 14th**, signed off sick, with a temperature and a laptop that was eight days old. I missed the lecture that evening and submitted anyway, because the alternative was doing it later while feeling worse about it.

  The page reads like something written by a person with a cold. The residual plot is missing because I forgot it existed.
Subtasks:
  - text: Choose the dataset and fit the line
    completed: true
  - text: "Pick the reader: a dispatcher who has never met a slope"
    completed: true
  - text: Write the one page with no symbols on it, the working in an appendix
    completed: true
  - text: Say what the slope does not mean, until the sentence holds
    completed: true
  - text: Add the residual plot and an interval round the slope
    completed: false
  - text: Submit from bed on the 14th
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
  - "[[🎓 Lecture 12 - Fitting a line]]"
  - "[[📐 Least-squares line]]"
  - "[[🧩 Regression to the mean]]"
Submission_Files:
  - "[[📐 Least-squares line]]"
Feedback: |-
  **69 / 100.** One point under my line, and the lowest assignment mark of the year.

  [[Hale Winter]]'s comments:

  1. The plain-language page is good and he would hand it to a client.
  2. No residual plot, so no evidence that a straight line was a reasonable thing to fit.
  3. I reported the slope without an interval, *which you of all people know better than to do*.

  He is right about the third. I had spent the spring learning exactly that.
Dashboard_Header_Color: "#3b82f6"
syl-icon: 📈
Task_Status: ✅ Completed
Related_Links_Urls: []
created: 2025-09-30
updated: 2025-10-29
demo: true
---

```sylvics-view
EntityDashboardHero
```
