---
tags:
  - spark
Idea_Status: 🔍 Exploring
date: 2025-02-27
Idea: |-
  A small paid tier of *Slack in the System*. The fortnightly letter stays free and stays whole. Paying readers would get the things I already make and throw away:

  - **Worked examples:** the real spreadsheet behind an issue, with the names removed
  - **Templates:** the one-page decision memo, the pre-mortem sheet, the weekly review script
  - Perhaps four of these a year, not twenty-four
Inspiration: |-
  Thursday 27 February. Issue 34 went out a week late and by the evening there were **31 replies**, the most ever. Three of them asked, in different words, whether there was *more of this* somewhere.

  There is not. There is [[📂 Slack in the System - 2025 issues]], a kitchen table and Noor.

  [[Linnea Åkesson]] runs a paid tier on Small Batches and says, cheerfully, that it is a second job with a first job's manners.
Brainstorming: |-
  **Why I am not ready.** It would turn a practice into a product.

  The newsletter works because it is how I think in public once a fortnight. A paying reader is a customer, a reply becomes a support request, and a skipped issue (I skipped one in July) becomes a refund question. I have a job where I owe people a roadmap. I do not want a second one.

  The number that makes this tempting is the wrong number to look at. [[🎯 Reach 2,500 newsletter subscribers]] is about readers. And the sabbatical does not need it: [[💎 Enough is a number I have to choose]], and I chose 18,000, which sponsorship and two workshops are already helping with.

  > [!note] October
  > Viktor's remark about registering the side income is one more reason to keep the side income simple.

  **Open questions**

  - Would I write *differently* for people who pay? I think yes, and worse.
  - Is the honest version of this a one-off: a small paid collection of templates, once, with no tier at all?
  - Do I want the money, or do I want the proof?
Resources:
  - "[[🏢 Quillstack]]"
  - "[[Linnea Åkesson]]"
  - "[[🤝 Lumen Roadmaps - newsletter sponsorship]]"
  - "[[📖 Housel on enough]]"
  - "[[💎 Enough is a number I have to choose]]"
Dashboard_Prefix: IDEA
Header_Schema:
  - color: "#14b8a6"
    icon: 🚦
    label: Status
    key: Idea_Status
    type: select
    options:
      - 📥 Inbox
      - 🔍 Exploring
      - 🧠 Integrated
      - 🛑 Archived
    formula: ""
    subFormula: "const m = window.moment; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const c = d(p.date) || d(p.created), u = d(p.updated); if (!m) return ''; const parts = []; if (c) parts.push('Captured ' + m(c, 'YYYY-MM-DD').format('D MMM YYYY')); if (u && u !== c) parts.push('touched ' + m(u, 'YYYY-MM-DD').format(u.slice(0, 4) === c.slice(0, 4) ? 'D MMM' : 'D MMM YYYY')); return parts.join(' · ');"
    subEdit: date
    folder: ""
    hideZero: false
  - color: "#14b8a6"
    icon: ➡️
    label: Next
    key: ""
    type: formula
    options: []
    formula: "const arr = v => !v ? [] : (typeof v.array === 'function' ? v.array() : (Array.isArray(v) ? v : [v])); const nm = v => String(v && v.path ? v.path : (v || '')).replace(/^\\[\\[|\\]\\]$/g, '').split('|')[0].split('/').pop().replace(/\\.md$/, '').replace(/^\\S+\\s/, ''); const plain = t => String(t || '').replace(/\\[\\[([^\\]|]+\\|)?([^\\]]+)\\]\\]/g, (a, b, c) => c.split('/').pop().replace(/^\\S+\\s/, '')).replace(/[*_`]/g, ''); if (/integrat/i.test(String(p.Idea_Status || ''))) { const b = arr(p.Became).map(nm).filter(Boolean); return b.length ? { html: '<span style=\"font-size:0.8em;line-height:1.3\">' + b[0] + (b.length > 1 ? '<span style=\"color:rgba(255,255,255,0.5)\"> +' + (b.length - 1) + '</span>' : '') + '</span>' } : 'Not linked yet'; } const s = arr(p.Steps).filter(x => x && typeof x === 'object'); const o = s.find(x => x.completed !== true); return o ? { html: '<span style=\"font-size:0.8em;line-height:1.3\">' + plain(o.text) + '</span>' } : (s.length ? 'Every step done' : 'No next step yet');"
    subFormula: "if (/integrat/i.test(String(p.Idea_Status || ''))) { const n = arr(p.Became).length; return n > 1 ? n + ' things it turned into' : 'What it turned into'; } const arr = v => !v ? [] : (Array.isArray(v) ? v : (typeof v.array === 'function' ? v.array() : [v])); const s = arr(p.Steps).filter(x => x && typeof x === 'object'); return s.length ? s.filter(x => x.completed === true).length + ' of ' + s.length + ' steps done' : 'Add one small step below';"
    whenLabel:
      key: Idea_Status
      match: integrat
      label: Became
      icon: 🌳
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#14b8a6"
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
  - color: "#14b8a6"
    icon: 💡
    label: IDEA
    key: Idea
    type: textarea
    autoHeight: true
    placeholder: "The idea in a few lines: what it is, and what it is not."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#14b8a6"
    icon: 🌱
    label: WHERE IT CAME FROM
    key: Inspiration
    type: textarea
    autoHeight: true
    placeholder: "The moment, the walk, the conversation or the book that started it."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#14b8a6"
    icon: 📝
    label: NOTES
    key: Brainstorming
    type: textarea
    autoHeight: true
    placeholder: "Anything since: offers, doubts, versions, the line you do not want to lose."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#14b8a6"
    icon: ➡️
    label: NEXT STEPS
    key: Steps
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
  - color: "#14b8a6"
    icon: 🌳
    label: BECAME
    key: Became
    type: link_list
    slim: true
    emptyText: "Not yet. Link what it turns into: a project, a habit, a note"
    folder: "*"
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: false
  - color: "#14b8a6"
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
  - color: "#14b8a6"
    icon: 📍
    label: PLACES & PEOPLE
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=04 - Resources/3. 🌐 Entities"
      - "in=03 - Areas/8. 🧘 Spirituality & Meaning/3. 🤲 Service & Altruism/3. Mentorship Hub"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Name:file"
      - "column=Kind:folder"
      - "sort=name"
      - "limit=20"
      - "empty=No place or person is linked yet."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#14b8a6"
    icon: 📚
    label: SOURCES & NOTES
    key: ""
    type: link_table
    slimEmpty: true
    linkKey: Resources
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
  - color: "#14b8a6"
    icon: 🚀
    label: PROJECTS, HABITS & GOALS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=02 - Planning/2. ♟️ Strategy"
      - "in=02 - Planning/3. 🚀 Execution"
      - "in=08 - Archive/2. Planning"
      - "in=03 - Areas"
      - "skip=Mentorship Hub"
      - "skip=Latent"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Note:file"
      - "column=Kind:folder"
      - "sort=name"
      - "limit=20"
      - "empty=Nothing in your plans is linked yet: what this could feed."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#14b8a6"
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
  - color: "#14b8a6"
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
Dashboard_Prefix_Color: "#99f6e4"
Dashboard_Header_Color: "#14b8a6"
sylvics-up: "[[🔍 0. Ideas Masterpage]]"
sylvics-fullscreen: true
syl-icon: 💶
cssclasses:
  - dashboard
Steps:
  - text: "Ask ten readers what they would pay for, without naming a price"
    completed: false
  - text: "Ask Linnea what her tier costs her in hours, not what it earns"
    completed: false
  - text: "Check what [[🏢 Quillstack]] takes"
    completed: false
  - text: "Read the side-work clause again"
    completed: false
  - text: "Decide after the subscriber goal, not before"
    completed: false
created: 2025-02-27
updated: 2025-10-18
demo: true
---

```sylvics-view
EntityDashboardHero
```
