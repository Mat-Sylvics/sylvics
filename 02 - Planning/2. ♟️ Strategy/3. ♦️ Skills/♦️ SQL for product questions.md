---
sylvics-fullscreen: true
sylvics-up: "[[♦️ 0. Skills Masterpage]]"
tags:
  - skill
Related_Identities: "[[🎭 The Sceptical Statistician]]"
Action_Items:
  - text: "Start every saved query with the question it answers: [[SQL style notes for saved queries]]"
    completed: false
  - text: "Have [[Bao Nguyen]] read the query before a number of mine goes on a slide"
    completed: false
Skill_Status: 🟢 Maintaining
Proficiency_Score: 50
Practice_Hours: 38
cover: "99 - Meta/4. Attachments/3. Sylvics Art/Banners/Skill - SQL for product questions Banner.png"
acquisition_strategy: |-
  Enough to stop asking [[Bao Nguyen]] for every number. That was the whole ambition.

  - Keep the queries I use, with comments: [[Exception list queries]].
  - Learn one new pattern when a real question needs it, not before.
  - Ask someone better to read my query. That exchange is its own note: [[🎓 Mentorship with Priya Raman]]. She taught me to read a query plan; I edited her design documents.
practical_application: |-
  - Counting open exceptions per dispatcher per hour, for [[📂 Exceptions Inbox general availability]]. This is how I could *show Tuesday*.
  - Exception ageing: how long things sit before someone touches them. Three patterns Priya taught me after Rotterdam: [[Window functions for exception ageing]].
  - First cuts of carrier data for the scorecards, before Bao does it properly.

  I still ask Bao before anything goes on a slide.
notes: |-
  **50, and it can stay there.** This is a maintaining skill: I want to be able to ask my own first question, not to become the analyst.

  **The four sessions that count**

  - **23 January:** list length per dispatcher, for Rafael. The first query of mine whose answer changed a meeting.
  - **7 February:** window functions with Priya. Ageing by hour.
  - **13 March:** the duplicates after the rollback. Found them myself, for once.
  - **30 October:** on-time counts by carrier and lane, a first cut for the scorecards.

  **Rules I keep**

  - Every saved query starts with a comment saying which question it answers: [[SQL style notes for saved queries]].
  - A number of mine is a draft until Bao has read the query.
  - If it needs more than one join I have not thought about yet, I ask.
Dashboard_Layout:
  - color: "#be123c"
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
  - color: "#be123c"
    icon: 📍
    label: WHERE I AM
    key: notes
    type: textarea
    autoHeight: true
    placeholder: "Where the skill stands today, in a few honest lines: what is sound, what still breaks, what is next."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
    icon: ⏱️
    label: SESSIONS
    key: Log
    type: skill_logger
    folder: ""
    options: []
    options2: []
    width: 66%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    hideProgress: true
    flush: true
    folder: ""
    options: []
    options2: []
    width: 33%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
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
  - color: "#be123c"
    icon: 🔹
    label: COUNTS AS PRACTICE
    key: Practice_Habits
    type: link_list
    slim: true
    emptyText: No habit counts as practice yet
    folder: 02 - Planning/2. ♟️ Strategy/2. 🔹 Habits
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: true
  - color: "#be123c"
    icon: 🧭
    label: LEARNING PLAN
    key: acquisition_strategy
    type: textarea
    autoHeight: true
    placeholder: "How you learn it: from whom, how often, what you check, the one rule you keep."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
    icon: ⚡
    label: WHERE I USE IT
    key: practical_application
    type: textarea
    autoHeight: true
    placeholder: "Where the skill shows up in your life and work, with links to the places, projects and notes."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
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
  - color: "#be123c"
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
  - color: "#be123c"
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
      - "empty=No one is linked yet: a teacher, a partner, someone you learn from."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
    icon: 📂
    label: PROJECTS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=02 - Planning/3. 🚀 Execution/1. 📂 Projects"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Project:file"
      - "column=Status:Project_Status"
      - "column=Progress:Progress"
      - "column=Deadline:due-date"
      - "sort=due-date"
      - "done=Project_Status"
      - "limit=20"
      - "empty=No project is linked yet."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
    icon: 🎯
    label: GOALS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=02 - Planning/2. ♟️ Strategy/1. 🎯 Goals"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Goal:file"
      - "column=Status:Goal_Status"
      - "column=Target:Achieved_Date|Closed_Date|Target_Date"
      - "column=Progress:Progress"
      - "sort=Target_Date"
      - "done=Goal_Status"
      - "limit=20"
      - "empty=No goal is linked yet."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
    icon: 🔹
    label: HABITS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=02 - Planning/2. ♟️ Strategy/2. 🔹 Habits"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Habit:file"
      - "column=Status:Habit_Status"
      - "column=Days:Habits_Repetition"
      - "sort=name"
      - "limit=20"
      - "empty=No habit is linked yet."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#be123c"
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
  - color: "#be123c"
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
Header_Schema:
  - color: "#be123c"
    icon: 🚦
    label: Status
    key: Skill_Status
    type: select
    options:
      - ⚪ Not Started
      - 🟡 Learning
      - 🟢 Maintaining
      - 👑 Mastered
      - 🛑 Archived
    formula: ""
    folder: ""
    hideZero: false
  - color: "#be123c"
    icon: 📈
    label: Proficiency
    key: Proficiency_Score
    type: progress
    options: []
    formula: ""
    subFormula: "const m = window.moment; const d = p.Proficiency_Rated ? String(p.Proficiency_Rated).slice(0, 10) : ''; return d && m ? 'rated ' + m(d, 'YYYY-MM-DD').format('D MMM YYYY') : 'Your own rating, 0 to 100';"
    subEdit: Proficiency_Rated
    folder: ""
    hideZero: false
  - color: "#be123c"
    icon: ⏱️
    label: Practice
    key: ""
    type: formula
    options: []
    formula: "const r = window.SylvicsSkillPractice ? window.SylvicsSkillPractice(p, dv) : null; if (!r) return '--'; return { html: '<span style=\"display:flex;flex-direction:column;width:100%;gap:6px\"><span>' + r.totalText + '</span><span title=\"Level ' + r.level + ': ' + r.into + '% of the way to ' + r.next + 'h\" style=\"display:block;height:5px;border-radius:3px;background:rgba(255,255,255,0.1);overflow:hidden\"><span style=\"display:block;height:100%;width:' + r.into + '%;background:#fb7185\"></span></span></span>' };"
    subFormula: "const r = window.SylvicsSkillPractice ? window.SylvicsSkillPractice(p, dv) : null; return r ? r.line : '';"
    subTitle: How practice is counted
    subFields:
      - key: Session_Length
        label: Hours per session of a practice habit (0.5 = 30 minutes)
        type: number
      - key: Practice_Before
        label: Hours of practice before you started logging here
        type: number
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎭
    label: Archetype
    key: Related_Identities
    type: formula_folder_dropdown
    options: []
    formula: return dv.pages('"02 - Planning/1. ⚖️ Alignment/2. 🎭 Archetypes"').where(p => !p.file.path.includes("Template") && !p.file.path.includes("Masterpage"));
    folder: ""
    hideZero: false
Dashboard_Prefix: SKILL
Dashboard_Prefix_Color: "#fb7185"
Dashboard_Header_Color: "#be123c"
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
syl-icon: 🗄️
Log:
  - date: 2025-10-30
    hours: 1.5
    text: On-time counts by carrier and lane, first cut
  - date: 2025-03-13
    hours: 2
    text: "Duplicates after the rollback: found them myself, for once"
  - date: 2025-02-07
    hours: 2
    text: Window functions with Priya. Ageing by hour
  - date: 2025-01-23
    hours: 1
    text: List length per dispatcher, for Rafael
Practice_Before: 32
Proficiency_Rated: 2025-10-30
created: 2024-12-29
updated: 2025-10-30
demo: true
---

```sylvics-view
EntityDashboardHero
```

<div style="display:none;">

## Practice Log
- *Log past practice sessions here...*
</div>
