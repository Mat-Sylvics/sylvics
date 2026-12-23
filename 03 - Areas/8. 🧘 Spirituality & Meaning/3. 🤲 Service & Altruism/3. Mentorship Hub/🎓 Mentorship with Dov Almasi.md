---
Status: Past
Subtitle_Key: Focus_Area
Role: Mentors me
Focus_Area: "Five years of being managed well: decisions, owners, and when to speak"
Last_Session: 2025-06-26
Next_Milestone: None. A coffee now and then, and a reference when I need one
Outcome: He left Halden on 27 June 2025. What he taught is in how I write a decision down.
Core_Value: "[[🧭 Kinship]]"
Person: "[[Dov Almasi]]"
Background: |-
  [[Dov Almasi]] hired me in March 2020, promoted me to senior in 2023 and was my manager until June this year. A manager is not always a mentor. He was both, mostly on Wednesdays at 14:00.

  **What he taught, in the order I learned it**
  1. **Write the decision down.** Not the discussion. The decision, in one sentence, with a date. If it will not go into one sentence it has not been made.
  2. **Name the owner.** One name. A team is not an owner. *We* is not an owner.
  3. Ask *what would you do if it were your company?* He asked me this for five years, and in the last one-to-one I asked it back: [[☕ Last one-to-one with Dov]].

  **What I learned by watching, which he would not put on a slide**
  - He protects his people and he hates a fight with Sales, and on a bad day the second wins by eleven minutes. On 12 February he backed me late. On the 19th he apologised without being asked.
  - He lets a decision sit a day too long. I do the opposite, and decide a day too early. We covered for each other for five years.

  He lost his role in the reorganisation and resigned. I was angrier about it than he was.

  In September he agreed to be a reference for [[📂 Promotion case for Group Product Manager]], and read the draft with a pencil.
sylvics-up: "[[0. Service & Altruism Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - sylvics-dashboard
  - transparent-bg
syl-icon: 🧭
Header_Schema:
  - color: '#c084fc'
    icon: 🤝
    label: Role
    key: Role
    type: select
    options:
    - Mentors me
    - I mentor
    - Two-way
    formula: ''
    folder: ''
    hideZero: false
    subFormula: 'const st = String(p.Status || ''''); const v = p.Person; const t = String((v && v.path) || (Array.isArray(v) ? v[0] : v) || '''').replace(/^.*?\[\[|\]\].*$/g, '''').split(''|'')[0].trim(); const out = []; if (st) out.push(st); if (t) out.push(''<a data-href="'' + t.replace(/"/g, ''&quot;'') + ''" style="color: inherit; text-decoration: underline dotted; cursor: pointer;">contact note ↗</a>''); return out.join('' · '');'
    subFields:
    - key: Status
      label: Status
      type: select
      options:
      - Active
      - Paused
      - Past
    - key: Person
      label: 'Contact note, as a link: [[Name]]'
      type: text
    subTitle: Status and contact
  - color: '#e5e7eb'
    icon: 📅
    label: Last session
    key: Last_Session
    type: formula
    options: []
    formula: 'const L = Array.isArray(p.Session_Logs) ? p.Session_Logs : []; const iso = (x) => String(x && x.toISODate ? x.toISODate() : (x || '''')).slice(0, 10); const ds = L.map((l) => iso(l && l.date)).filter((d) => /^\d{4}-\d{2}-\d{2}$/.test(d)).sort(); const d = ds.length ? ds[ds.length - 1] : iso(p.Last_Session); return d ? window.moment(d).format(''D MMMM YYYY'') : ''--'';'
    folder: ''
    hideZero: false
    subFormula: 'const L = Array.isArray(p.Session_Logs) ? p.Session_Logs : []; const n = L.length; return n ? n + (n === 1 ? '' session logged'' : '' sessions logged'') : ''nothing logged yet'';'
  - color: '#e5e7eb'
    icon: 🧭
    label: Core Value
    key: Core_Value
    type: folder_select
    options: []
    formula: ''
    folder: 02 - Planning/1. ⚖️ Alignment/1. 🧬 Identity/2. 🧭 Values & Virtues
    hideZero: true
Dashboard_Layout:
  - color: '#c084fc'
    icon: 📋
    label: Overview
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    icon: 🚩
    label: NEXT
    key: Next_Milestone
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 🏁
    label: WHAT CAME OF IT
    key: Outcome
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 📜
    label: BACKGROUND
    key: Background
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#c084fc'
    icon: 🗓️
    label: Log
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    icon: 🗒️
    label: SESSIONS
    key: Session_Logs
    type: curiosity_log
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    placeholder: What happened in this session? (Press Enter to save)
  - color: '#c084fc'
    folder: ''
    options: &id001 []
    options2: &id002 []
    hideZero: false
    allowCreate: true
    icon: 📓
    label: IN THE JOURNAL
    key: ''
    type: journal_mentions
    width: 100%
    byName: true
    viaKey: Person
    hideEmpty: true
  - color: '#c084fc'
    icon: 🔗
    label: Links
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    folder: ''
    options: *id001
    options2: *id002
    hideZero: false
    allowCreate: true
    icon: 🧷
    label: MENTIONED HERE
    key: ''
    type: mentioned_here
    width: 100%
    hideEmpty: true
  - color: '#c084fc'
    icon: 📚
    label: RESOURCES SHARED
    key: Resources_Shared
    type: resource_grid
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#c084fc'
    icon: 🔗
    label: LINKED FROM
    key: ''
    type: linked_from
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
    fill: true
  - color: '#c084fc'
    icon: ⏹️
    label: END OF TABS
    key: ''
    type: end_tabs
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Dashboard_Header_Color: "#c084fc"
Strip_Emojis: true
Inherit_Blueprint: ""
Session_Logs:
  - date: "2025-09-08 08:30"
    text: "Coffee before work. He looks ten years younger. I asked him to be a reference for the promotion case. He said yes, then asked who the owner of my promotion is. I said Katarina. He said: no, you."
  - date: "2025-06-26 18:30"
    text: "The farewell on Old Quay. The last session happened at the bar, four minutes long. He said: you do not need a manager who agrees with you, you need one who reads. I think he knew who was coming."
  - date: "2025-06-25 14:00"
    text: Last Wednesday one-to-one. I asked what he would do in my place. The answer is in the meeting note.
  - date: "2025-04-30 14:00"
    text: He told me he is leaving in June. Then he spent forty minutes on my development plan as if nothing had happened, which is the most Dov thing he has ever done.
  - date: "2025-02-19 14:00"
    text: He apologised for Wednesday, for backing the slip late. I said the eleven minutes cost me less than he thinks. Not quite true, and he knew.
  - date: "2025-01-15 14:00"
    text: Launch risks. I brought three and he heard two. Wrote the third into the decision log anyway, with his name beside it as owner.
Resources_Shared:
  - "[[🧭 One-page decision memo]]"
  - "[[☕ One-to-one with Dov - launch risks]]"
  - "[[📜 Slip the launch from 18 February to 11 March]]"
  - "[[🧭 Pre-mortem]]"
Resources_Shared_Urls: []
Dashboard_Prefix: MENTORSHIP
Dashboard_Prefix_Color: "#e9d5ff"
created: 2025-01-15
updated: 2025-09-08
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
