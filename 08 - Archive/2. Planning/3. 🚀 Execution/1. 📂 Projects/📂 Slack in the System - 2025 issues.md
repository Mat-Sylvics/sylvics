---
tags:
  - project
Area: "[[0. Career Masterpage]]"
Project_Status: 🛑 Archived
syl-icon: ✉️
Progress: 67
scheduled-date: 2025-01-01
due-date: 2025-12-18
completed-date: 2025-12-18
Related_Goals:
  - "[[🎯 Publish 24 issues of Slack in the System]]"
  - "[[🎯 Reach 2,500 newsletter subscribers]]"
Related_Skills:
  - "[[♦️ Writing clearly]]"
  - "[[♦️ Systems thinking]]"
notes: |-
  **Pipeline.** A permanent note becomes a claim, three notes that agree become an outline, the outline becomes 300 words a morning at the kitchen table. Noor sends back three comments: one cut, one question, one line she liked. Scheduled on Wednesday night, sent Thursday at 07:30.

  **The gaps, written down**

  - 20 February: missed, in the week after the slip. Issue 34 went out on the 27th, a week late, and told that story. Thirty-one replies.
  - 17 July: skipped in the flat weeks. Issue 44 said so. Not made up.
  - 28 August: a planned break, by a lake.

  **What moved the number.** One thing: [[Linnea Åkesson]] recommending issue 42 on 20 June, after [[📞 Recommendation swap with Linnea]]. 310 readers in four days. Everything else was two or three a day.

  **Housekeeping tasks:** [[📌 Tidy the newsletter archive page]], the welcome e-mail, the sponsorship policy, the year index. The own-domain question was priced, answered no and closed.

  **House style.** The masthead is the [[Newsletter header template]]; numbers follow [[Number style for writing]].
Confidence: 8
Ease: 6
Financial_Profile:
Impact: 7
constraints: ""
outcome: |-
  A fortnightly issue of *Slack in the System*, **Thursdays at 07:30, numbers 31 to 53**: about 900 words, one idea, one story from work with the names removed, one question.

  The year ends at 23 issues against 24 planned, and 2,460 subscribers against 2,500. Close on both, short on both, and I would rather have the honest count.
progress_feedback: ""
success_criteria: |-
  - [x] Every issue built the same way: [[🧭 Newsletter issue from three notes]]
  - [x] [[Noor Haddad]] reads every draft before it goes
  - [x] One sponsored slot at most, clearly marked
  - [ ] 24 issues (23)
  - [ ] 2,500 subscribers (2,460)
  - [ ] Reader survey run ([[📌 Run the reader survey]], pushed to January)
risks: |-
  - **A bad fortnight at work takes the issue with it.** It happened twice.
  - Writing for the subscriber count instead of for the one reader I have in mind.
  - Sponsorship changing what I am willing to say.
  - The urge to rebuild the platform, the archive or the domain when a draft gets hard. That one is on the itch list.
Tracking_Start:
Total_Time: 15
Time_Logs:
  - date: 2025-12-18
    hours: 1
    text: "Issue 53 sent: twenty-three issues and the one I skipped"
  - date: 2025-12-17
    hours: 2
    text: Year index finished so that issue 53 has something to point at
  - date: 2025-10-09
    hours: 2.5
    text: Issue 48, written and sent from a hotel desk in Hamburg
  - date: 2025-06-19
    hours: 1
    text: Issue 42 sent at 07:30
  - date: 2025-06-17
    hours: 1.5
    text: Noor's three comments on issue 42. She cut my favourite sentence and was right
  - date: 2025-06-14
    hours: 2
    text: Rewrote the opening of issue 42
  - date: 2025-05-10
    hours: 3
    text: Issue 40, written a week early for Lisbon
  - date: 2025-02-27
    hours: 2
    text: "Issue 34 sent, a week late: the estimate I gave and the one I should have"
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
    subFormula: const parts = []; if (p.Finances) parts.push(String(p.Finances)); const ice = parseFloat(p.ICE_Score); if (!isNaN(ice) && ice > 0) parts.push('ICE ' + ice); return parts.join(' · ') || 'Finances';
    subTitle: Finances
    subFields:
      - key: Finances
        label: What this project does to your money
        type: select
        options:
          - 📈 Generating
          - 🛡️ Protecting
          - 💸 Consuming
          - ⚖️ Neutral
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
    formula: return dv.pages('"03 - Areas"').where(p => p.file.name.includes("Masterpage") && p.file.name.startsWith("0.") && p.file.folder.split('/').length === 2);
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
      - in=02 - Planning/3. 🚀 Execution/2. 📌 Tasks
      - skip=Masterpage
      - direction=in
      - column=Task:file
      - column=Status:Task_Status
      - column=Priority:Priority
      - column=Due:due-date
      - sort=due-date
      - done=Task_Status
      - limit=30
      - empty=No task names this project yet.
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
    placeholder: What could make it fail, and the one you are most worried about.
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
      - in=03 - Areas/3. 💼 Business & Career/1. Work
      - skip=Masterpage
      - direction=both
      - column=Meeting or call:file
      - column=Date:Date
      - column=Type:Type
      - sort=Date
      - order=desc
      - limit=20
      - empty=No meeting or call is linked yet.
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
      - in=04 - Resources
      - in=05 - Literature
      - in=06 - Permanent
      - skip=3. 🌐 Entities
      - skip=Masterpage
      - direction=both
      - column=Note:file
      - column=Kind:folder
      - sort=name
      - limit=20
      - empty=No source or note is linked yet.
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
      - in=04 - Resources/3. 🌐 Entities/1. 👥 People
      - in=03 - Areas/8. 🧘 Spirituality & Meaning/3. 🤲 Service & Altruism/3. Mentorship Hub
      - skip=Masterpage
      - direction=both
      - column=Person:file
      - column=Kind:folder
      - sort=name
      - limit=20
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
Practice_Hours: 15
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Project - Slack in the System - 2025 issues Banner.png]]"
created: 2024-12-29
ICE_Score: 7
updated: 2025-12-18
demo: true
archived: 2025-12-18
---

```sylvics-view
EntityDashboardHero
```
