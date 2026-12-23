---
tags:
  - project
Area: "[[0. Career Masterpage]]"
Project_Status: 🏃 In Progress
syl-icon: 🚚
Progress: 62
scheduled-date: 2025-09-08
due-date: 2026-01-30
completed-date:
Related_Goals:
  - "[[🎯 Take Carrier Scorecards from discovery to a first live customer]]"
Related_Skills:
  - "[[♦️ Product discovery]]"
  - "[[♦️ Statistics for decisions]]"
notes: |-
  The autumn's new initiative, and the first discovery I have run by the book, the book being [[📕 Continuous Discovery Habits]]. It is also most of what [[♦️ Product discovery]] means this year.

  **Design partners:** two. [[🏢 Baltrans Logistics]] signed on 18 September; [[Ioana Petrescu]] runs 300 trucks through subcontracted carriers and trusts none of her carrier data, which makes her ideal.

  **Team:** Zainab Karimi (joined in September, co-runs the interviews), [[Tomasz Wilk]] (prototype), Bao Nguyen (data).

  **How I chose what to prototype:** [[🧭 ICE scoring]] over the branches of the tree. It put the ranked list first. The sessions then showed that the ranked list is the part people trust least.

  **An unexpected ally:** [[☕ Coffee with Greta]] on 20 November, six days after she got the role. She thinks the fairness problem is the product.

  **Related:** the delay feed comes from [[🏢 Portside Analytics]]; the objection that shaped the autumn is [[📞 Gideon's objection]]; the methods are [[🧩 Opportunity solution tree]] and one [[🧭 Interview snapshot]] per call.
Confidence: 5
Ease: 4
Financial_Profile:
Impact: 8
constraints: ""
outcome: |-
  An answer, with evidence, to one question: **can customers score their carriers fairly on data Halden already has?**

  Discovery, not delivery. The output is a build decision in January 2026 that I can defend in either direction.
progress_feedback: ""
success_criteria: |-
  - [x] Eight customer interviews in three weeks
  - [x] An opportunity tree a customer would recognise
  - [x] An audit of the carrier data we actually hold
  - [x] Prototype tested with five dispatchers
  - [x] Weightings analysed on real data
  - [ ] Fairness note on small carriers
  - [ ] Readout to both design partners
  - [ ] Build decision memo for the January review
risks: |-
  - **Any score will be gamed**, and small carriers will be punished by noise. That is Gideon Asante's objection and it is the best one.
  - We hold less carrier data than Sales believes.
  - A ranking is persuasive even when it is wrong. A carrier with six loads cannot be ranked, and the screen will want to rank it anyway.
  - Design partners are busy people. Numbers promised are not numbers sent.
Tracking_Start:
Total_Time: 13.25
Time_Logs:
  - date: 2025-12-19
    hours: 2
    text: "Fairness note in its third draft. Readout waiting on Ioana's numbers"
  - date: 2025-12-04
    hours: 0.75
    text: "Call with Ioana about her carrier data"
  - date: 2025-12-02
    hours: 3
    text: "Regression with Bao. Small samples per carrier; every weight needs its range"
  - date: 2025-11-13
    hours: 2
    text: "Five prototype sessions. The weighting confuses everyone"
  - date: 2025-10-24
    hours: 2.5
    text: "Data audit closed. Less than Sales thinks"
  - date: 2025-10-02
    hours: 1
    text: "Eighth interview done, two days over"
  - date: 2025-09-18
    hours: 2
    text: "Design-partner kickoff at Baltrans"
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
Practice_Hours: 13.25
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Project - Carrier Scorecards discovery Banner.png]]"
created: 2025-09-08
ICE_Score: 5.7
updated: 2025-12-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
