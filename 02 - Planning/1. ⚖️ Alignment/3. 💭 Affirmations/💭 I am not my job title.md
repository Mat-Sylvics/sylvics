---
sylvics-up: "[[💭 0. Affirmations Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - sylvics-affirmation
  - sylvics-fullscreen
tags:
  - affirmation
syl-icon: 🪪
Related_Identities: "[[🎭 The Calm Operator]]"
notes: |-
  Written **two days after** the result, on the Sunday, straight after the longer piece: [[🕯️ After the no]]. That one sorts out what was about me and what was about scope. This is what I kept.

  **How the number moved**

  - **14 November: 20.** Not this cycle.
  - **16 November: 30.** Wrote this. Sunniva's sentence helped more than mine.
  - **20 November: 40.** Coffee with Greta. She will be good at it.
  - **27 November: 45.** Talked about the no in public for the first time. Nothing happened.
  - **11 December: 50.** Year-end review. Katarina went through the plan line by line, which is a kind of respect.

  Fifty and rising, a point or two per ordinary day.

  Two things I do not want this sentence to become. It is not sour grapes: I wanted the role and I asked for it, and I still think asking was right ([[🧠 Asking is not the same as demanding]]). And it is not a reason to stop caring about the work.

  Marcus has a line for it, about no longer discussing what a good person is and simply being one: [[💬 No longer talk at all about]]. A title is a way of talking about it.
answers: "*A no on the title is a no on me.*"
Affirmation_Status: 🌱 Sown
Conviction_Score: 50
Evidence: |-
  - On Friday 14 November I was told *not this cycle*. On Monday the 17th I squatted 85 kg, started the 2026 plan and did a weighting analysis with Bao. Nothing about my actual days had changed.
  - More than two thousand people read what I write and none of them knows my grade.
  - Sunniva, on the 16th: it was about scope, not about me.
  - The case itself was good. I would submit it again as written: [[📂 Promotion case for Group Product Manager]].
Statement: The work was the same on the Monday. So was I.
Why_it_matters: |-
  - When Greta's new title appears in a meeting invitation.
  - At the year-end review.
  - When I catch myself introducing myself by what I nearly was.
  - When *enough* starts to mean *one level up*: [[🧭 Enough]].
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Prefix_Color: "#c084fc"
Dashboard_Header_Color: "#8b5cf6"
Dashboard_Prefix: AFFIRMATION
Allow_Picker_Create: true
Header_Schema:
  - color: "#8b5cf6"
    icon: 🚦
    label: Status
    key: Affirmation_Status
    type: select
    options:
      - 🌱 Sown
      - 🌿 Sprouting
      - 🌳 Rooted
      - 🛑 Archived
    formula: ""
    folder: ""
    hideZero: false
  - color: "#8b5cf6"
    icon: 📈
    label: Conviction
    key: Conviction_Score
    type: progress
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#c084fc"
    icon: 🗣️
    label: Said
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file.name; const days = []; for (const x of dv.pages('#type/daily-note')) { const s = x.affirmations_said; if (s && String(s).length > 2) days.push({ d: String(x.file.name).slice(0, 10), hit: String(s).includes(n) }); } if (!days.length) return 'Tick it in a daily note'; days.sort((a, b) => (a.d < b.d ? 1 : -1)); const end = window.moment(days[0].d, 'YYYY-MM-DD'); let n30 = 0, last = ''; for (const x of days) { if (x.hit && !last) last = x.d; if (end.diff(window.moment(x.d, 'YYYY-MM-DD'), 'days') < 30 && x.hit) n30++; } if (!last) return 'Not said yet'; const st = String(p.Affirmation_Status || ''); let gap = ''; if (/rooted/i.test(st) && n30 < 4) gap = 'Rooted, said ' + (n30 === 1 ? 'once' : n30 + ' times') + ' this month'; else if (/sown/i.test(st) && n30 >= 15) gap = 'Said most days: ready for Sprouting?'; const recent = window.moment().diff(end, 'days') <= 3; const when = 'last ' + window.moment(last, 'YYYY-MM-DD').format('D MMM') + (recent ? '' : ' · 30 days to ' + end.format('D MMM YYYY')); const c = n30 >= 12 ? '#c084fc' : (n30 >= 5 ? '#a78bfa' : '#94a3b8'); return { html: '<span style=\"display:flex;flex-direction:column;min-width:0\"><span style=\"color:' + c + '\">' + n30 + (n30 === 1 ? ' day' : ' days') + ' in 30</span><span style=\"font-size:0.62em;font-weight:600;color:rgba(255,255,255,0.5);margin-top:4px;letter-spacing:0\">' + [when, gap].filter(Boolean).join(' · ') + '</span></span>' };"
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
Dashboard_Layout:
  - color: "#8b5cf6"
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
  - color: "#8b5cf6"
    icon: ⚔️
    label: THE OLD SENTENCE
    key: answers
    type: textarea
    autoHeight: true
    placeholder: The limiting belief this sentence talks back to, in the words you hear it. Your archetype's page lists them.
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#8b5cf6"
    icon: 🗣️
    label: THE NEW ONE, IN FULL
    key: Statement
    type: textarea
    autoHeight: true
    placeholder: "The rest of the sentence, if it has one: the line that makes it yours."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#8b5cf6"
    icon: 💡
    label: WHY IT IS TRUE
    key: Evidence
    type: textarea
    autoHeight: true
    placeholder: "Why it is true: dates, numbers, things that happened. One per line."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#8b5cf6"
    icon: ⏰
    label: WHEN TO SAY IT
    key: Why_it_matters
    type: textarea
    autoHeight: true
    placeholder: "When to say it: the moments the old belief comes back."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#8b5cf6"
    icon: 📜
    label: Story
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#8b5cf6"
    icon: 📜
    label: STORY
    key: notes
    type: textarea
    autoHeight: true
    placeholder: "The story: when you wrote it, and how your conviction has moved."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#8b5cf6"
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
  - color: "#8b5cf6"
    icon: 🔹
    label: HABITS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - in=02 - Planning/2. ♟️ Strategy/2. 🔹 Habits
      - skip=Masterpage
      - direction=both
      - column=Habit:file
      - column=Status:Habit_Status
      - column=Days:Habits_Repetition
      - sort=name
      - limit=20
      - empty=No habit is linked yet.
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#8b5cf6"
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
  - color: "#8b5cf6"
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
created: 2025-11-16
updated: 2025-12-11
demo: true
---

```sylvics-view
EntityDashboardHero
```
