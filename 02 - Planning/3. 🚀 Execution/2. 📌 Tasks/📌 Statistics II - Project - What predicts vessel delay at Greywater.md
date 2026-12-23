---
Priority: 🔴 P1
Energy: 🔋 Charging
TimeEstimate: ⏱️ 2h+
scheduled-date: 2025-10-07
due-date: 2025-11-25
completed-date: 2025-11-25
Related_Projects:
Related_Goals:
Related_Course: "[[00. Statistics for Product Decisions II Hub]]"
Weight: 0.2
Format: 🗣️ Presentation
Grade: 78
notes: |-
  The autumn project: a question of our own choosing, answered with real data, **3,000 words and a ten-minute presentation**.

  My question: *what predicts how late a vessel is at Greywater Docks?* The data are open, published by the [[🏢 Port Vellan Port Authority]], and I have looked at those cranes from the tram for five years without once counting anything.

  **The draft** said that one variable in the model predicted delay strongly, and I had half a paragraph ready about what the port should do about it.

  **The catch.** On 18 November [[Hana Kobayashi]], who works with these data for a living, read the draft and found that my favourite variable was **confounded**: it moved together with something I had left out, and the thing I had left out was doing the work. She explained it in about four sentences. See [[📌 Ask Hana to check the regression]].

  > [!note] The same evening
  > [[🎓 Lecture 18 - Causal questions with observational data]]. I sat in the second row with the corrected printout in my bag and felt personally addressed for two and a half hours.

  **The final version** has the missing variable in, a smaller effect with an honest interval round it, and a section called *what this cannot tell you* that is longer than the section on what it can. It is a more boring paper and a better one.

  I had already had a warning the week before, writing the [[📌 Statistics II - Peer review of a project draft]] for Rasmus. I saw part of the problem then and not the rest.

  **Project log, newest first**

  - *2025-12-02:* Presented to the class in the last session. Ezra Goldfarb brought pastries. Nobody asked about the model; three people asked about the mistake.
  - *2025-11-25:* Submitted. The conclusion is a third shorter than the draft and I believe all of it.
  - *2025-11-18:* Hana found a confounded variable in my regression before Hale did. Lecture 18 that evening was, of course, about exactly this.
  - *2025-11-17:* Reviewed Rasmus's draft and saw a hole in my own while doing it.
  - *2025-10-28:* Cleaning the port delay data. More rows are wrong than I expected and fewer than I feared.
  - *2025-10-07:* Project set. I was in Hamburg and read the brief on the train.
Subtasks:
  - text: Get the open vessel-delay data and read the documentation before the data
    completed: true
  - text: "Clean it: one row per call, delays in hours, missing berths marked and not guessed"
    completed: true
  - text: Write the question as one sentence before fitting anything
    completed: true
  - text: "[[📌 Ask Hana to check the regression]]"
    completed: true
  - text: Refit with the confounder in, rewrite the conclusion
    completed: true
  - text: Ten slides, one chart each, rehearsed once aloud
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
  - "[[🏢 Port Vellan Port Authority]]"
  - "[[Hana Kobayashi]]"
  - "[[📌 Ask Hana to check the regression]]"
  - "[[🎓 Lecture 18 - Causal questions with observational data]]"
  - "[[🎫 Last session and project presentations]]"
  - "[[📌 Statistics II - Peer review of a project draft]]"
  - "[[Greywater delay chart page]]"
Submission_Files:
  - "[[🎫 Last session and project presentations]]"
Feedback: |-
  **78 / 100.** Highest assignment mark of the year.

  [[Hale Winter]], on the paper:

  - The limitations section is *the best part*, and he wishes it were not unusual.
  - I credit Hana by name for the catch. He wrote *good* in the margin beside that.
  - Lost marks for the charts: axis labels straight out of the software.

  On the presentation, 2 December: ten minutes became twelve. [[Rasmus Kjær]] said afterwards that it was the first statistics talk he had heard that began with the wrong answer.
Dashboard_Header_Color: "#3b82f6"
syl-icon: 🚢
Task_Status: ✅ Completed
Related_Links_Urls: []
created: 2025-10-07
updated: 2025-12-03
demo: true
---

```sylvics-view
EntityDashboardHero
```
