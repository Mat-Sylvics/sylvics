---
syl-icon: 🧭
cover: ""
Brainstorming: |-
  **For 2026**
  - The book is alive now. Ideas I postpone become ideas I describe at dinner.
  - [[🎯 Fill the sabbatical fund to 18,000 euros]] gets there in December if nothing breaks. (Two things broke: the cat's teeth and a laptop. It got there anyway, on the 29th.)
  - I am 34. *The year after* is where I have kept this since 2023.

  **For 2027**
  - [[Jonas Reuter]] wants to buy a flat, and a mortgage and an unpaid autumn do not fit in one year.
  - A promotion, if it came, would want a year of me in the role. (It did not come.)
  - More money is more months.

  **What the fund covers**

  All year I wrote *six months of expenses*. On 21 December I did the sum properly, with the life I would actually lead and not my cheapest month, and **18,000 is four months, not six**. Smaller, and for the first time real.

  **The history, since this note is a year old**
  - *1 January:* written, with 6,200 in the fund.
  - *30 March:* Jonas and I notice we want different things from the same savings.
  - *12 April:* Housel, and a number chosen: 18,000.
  - *24 November:* passport put in the inbox. It expires in July 2026: [[📌 Renew my passport]].
  - *20 and 21 December:* fear-setting, then the sum.
  - *28 December:* decided.

  **Ways I found out**
  - [x] Ask Jonas what he is afraid of, not what he prefers
  - [x] Work out what a month of the sabbatical I want really costs
  - [x] Read how other people structured theirs
  - [x] Write the worst case down and look at it
  - [ ] Ask Katarina whether Halden would hold the role
  - [ ] One trial week of four writing hours a day
tags:
  - pending-decision
  - latent
DecisionToMake_Status: 🧠 Moved to Log
due-date: 2025-12-31
revisit_date: 2025-12-28
Question: |-
  Do I take time away from Halden in **2026** to write the short book, or wait until **2027**, when the fund is fatter and the flat question is settled?

  > [!note] Resolved on 28 December 2025
  > **2026.** Four months from September, decided with Jonas at the kitchen table: [[📜 Take the sabbatical from September 2026]]. Kept here with its history, because the history is most of the year.
Resources:
  - "[[📕 The Psychology of Money]]"
  - "[[📕 Four Thousand Weeks]]"
  - "[[🔭 How other people structured a sabbatical]]"
  - "[[🎬 Why you should define your fears instead of your goals]]"
  - "[[Jonas Reuter]]"
  - "[[📖 Housel on enough]]"
  - "[[📖 Seneca on the shortness of life]]"
  - "[[💎 Enough is a number I have to choose]]"
Dashboard_Prefix: QUESTION
Header_Schema:
  - color: "#f1f5f9"
    icon: 🚦
    label: Status
    key: DecisionToMake_Status
    type: select
    options:
      - 🧊 On Ice
      - 🔥 Active Pondering
      - 🧠 Moved to Log
      - 🛑 Archived
    formula: ""
    subFormula: "const m = window.moment; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const today = window.SylvicsToday ? window.SylvicsToday() : m().format('YYYY-MM-DD'); const f = s => m(s, 'YYYY-MM-DD').format(s.slice(0, 4) === today.slice(0, 4) ? 'D MMM' : 'D MMM YYYY'); const n = k => k + (k === 1 ? ' day' : ' days'); const c = d(p.created), u = d(p.updated); const parts = []; if (c) parts.push('Open since ' + f(c)); if (u && u !== c) parts.push('touched ' + f(u)); return parts.join(' · ');"
    folder: ""
    hideZero: false
  - color: "#cbd5e1"
    icon: 🔁
    label: Revisit
    key: ""
    type: formula
    options: []
    formula: "const m = window.moment; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const today = window.SylvicsToday ? window.SylvicsToday() : m().format('YYYY-MM-DD'); const f = s => m(s, 'YYYY-MM-DD').format(s.slice(0, 4) === today.slice(0, 4) ? 'D MMM' : 'D MMM YYYY'); const n = k => k + (k === 1 ? ' day' : ' days'); const arr = v => !v ? [] : (typeof v.array === 'function' ? v.array() : (Array.isArray(v) ? v : [v])); if (/log/i.test(String(p.DecisionToMake_Status || ''))) { const l = arr(p.Logged_As).map(x => String(x && x.path ? x.path : x).replace(/^\\[\\[|\\]\\]$/g, '').split('|')[0].split('/').pop().replace(/\\.md$/, '').replace(/^\\S+\\s/, '')); return l.length ? { html: '<span style=\"font-size:0.8em;line-height:1.3\">' + l[0] + '</span>' } : 'Not linked yet'; } const r = d(p.revisit_date); if (!r) return 'No date'; return m(r, 'YYYY-MM-DD').format('D MMM YYYY');"
    subFormula: "const m = window.moment; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const today = window.SylvicsToday ? window.SylvicsToday() : m().format('YYYY-MM-DD'); const f = s => m(s, 'YYYY-MM-DD').format(s.slice(0, 4) === today.slice(0, 4) ? 'D MMM' : 'D MMM YYYY'); const n = k => k + (k === 1 ? ' day' : ' days'); if (/log/i.test(String(p.DecisionToMake_Status || ''))) return 'The decision it became'; const r = d(p.revisit_date); if (!r) return 'When to look at it again'; const g = m(r).diff(m(today), 'days'); return g < 0 ? '<span style=\"color:#fcd34d\">' + n(-g) + ' ago: time to look again</span>' : (g === 0 ? 'Today' : 'In ' + n(g));"
    subEdit: revisit_date
    whenLabel:
      key: DecisionToMake_Status
      match: log
      label: Logged as
      icon: 📜
    folder: ""
    hideZero: false
  - color: "#cbd5e1"
    icon: ⏳
    label: Deadline
    key: ""
    type: formula
    options: []
    formula: "const m = window.moment; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const today = window.SylvicsToday ? window.SylvicsToday() : m().format('YYYY-MM-DD'); const f = s => m(s, 'YYYY-MM-DD').format(s.slice(0, 4) === today.slice(0, 4) ? 'D MMM' : 'D MMM YYYY'); const n = k => k + (k === 1 ? ' day' : ' days'); const r = d(p['due-date']); return r ? m(r, 'YYYY-MM-DD').format('D MMM YYYY') : 'No deadline';"
    subFormula: "const m = window.moment; const d = v => { const s = String(v && v.toISODate ? v.toISODate() : (v || '')).slice(0, 10); return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) ? s : ''; }; const today = window.SylvicsToday ? window.SylvicsToday() : m().format('YYYY-MM-DD'); const f = s => m(s, 'YYYY-MM-DD').format(s.slice(0, 4) === today.slice(0, 4) ? 'D MMM' : 'D MMM YYYY'); const n = k => k + (k === 1 ? ' day' : ' days'); if (/log/i.test(String(p.DecisionToMake_Status || ''))) { const arr = v => !v ? [] : (typeof v.array === 'function' ? v.array() : (Array.isArray(v) ? v : [v])); const l = arr(p.Logged_As)[0]; const pg = l && dv ? dv.page(String(l && l.path ? l.path : l).replace(/^\\[\\[|\\]\\]$/g, '').split('|')[0]) : null; const s = pg ? (d(pg.date) || d(pg.created)) : ''; const r = d(p['due-date']); if (!s) return 'Settled'; let t = 'Settled ' + f(s); if (r) { const g = m(r).diff(m(s), 'days'); t += g > 0 ? ' · ' + n(g) + ' early' : (g < 0 ? ' · ' + n(-g) + ' late' : ' · on the day'); } return t; } if (/archiv/i.test(String(p.DecisionToMake_Status || ''))) return 'Set aside'; const r = d(p['due-date']); if (!r) return 'Decide by when?'; const g = m(r).diff(m(today), 'days'); return g < 0 ? '<span style=\"color:#f87171\">Passed ' + n(-g) + ' ago</span>' : (g === 0 ? 'Today' : 'In ' + n(g));"
    subEdit: due-date
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#cbd5e1"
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
  - color: "#cbd5e1"
    icon: ❓
    label: QUESTION
    key: Question
    type: textarea
    autoHeight: true
    placeholder: "The choice, in one or two lines: what is being asked, and by whom."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#cbd5e1"
    icon: 📝
    label: NOTES
    key: Brainstorming
    type: textarea
    autoHeight: true
    placeholder: "What speaks for and against, what you are waiting to know, what would settle it."
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#cbd5e1"
    icon: 📜
    label: LOGGED AS
    key: Logged_As
    type: link_list
    slim: true
    emptyText: "Not decided yet. Once it is, link the decision you logged"
    folder: 02 - Planning/3. 🚀 Execution/3. 📜 Decision Log
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: false
  - color: "#cbd5e1"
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
  - color: "#cbd5e1"
    icon: 📍
    label: PEOPLE & PLACES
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
      - "empty=No person or place is linked yet."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#cbd5e1"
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
      - "in=03 - Areas"
      - "skip=3. 🌐 Entities"
      - "skip=Mentorship Hub"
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
  - color: "#cbd5e1"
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
  - color: "#cbd5e1"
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
Dashboard_Prefix_Color: "#cbd5e1"
Dashboard_Background: ""
Dashboard_Header_Color: "#f1f5f9"
sylvics-up: "[[❓ 0. Pending Decisions Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
Logged_As:
  - "[[📜 Take the sabbatical from September 2026]]"
created: 2025-01-01
updated: 2025-12-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
