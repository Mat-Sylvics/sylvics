---
Status: Active
Subtitle_Key: Focus_Area
Role: Mentors me
Focus_Area: "Writing: three comments on every draft since issue 1"
Last_Session: 2025-12-18
Next_Milestone: Issue 54 in January, and the first chapter outline for the sabbatical book
Outcome: 53 issues read. I now cut my own first paragraph before she sees it, most weeks.
Core_Value: "[[🧭 Craft]]"
Person: "[[Noor Haddad]]"
Background: |-
  [[Noor Haddad]] edits non-fiction for a living and her friends for free. She has read every draft of *Slack in the System* since issue 1 in October 2023 and sent each one back with exactly three comments: **one cut, one question, one line she liked**. Never four. I asked once for a fourth and she said the fourth is the one I would use to ignore the other three.

  The method has its own note: [[🧭 Noor's three comments]]. This profile is about what two years of it have done to me.

  **What has changed**
  - **The cut** is nearly always my first paragraph or my favourite sentence. In 2023 I argued. In 2024 I sulked and cut. This year I started cutting them myself before sending, and she has had to find other things.
  - **The question** is nearly always *who is this for?* or *what happened next?* I now write the answer in the margin before she can ask.
  - **The line she liked** is the only praise I get, and so I believe it. I keep those lines in a list. Fifty-three of them is the closest thing I have to a style.

  She would not call this mentoring. She would call it reading. But [[♦️ Writing clearly]] stands at 62, and most of that is her doing, and the whole of [[📂 Slack in the System - 2025 issues]] passed through her hands.

  > [!note] Since October
  > She lives in Copenhagen now. The ritual moved to a shared document and a Sunday call. The comments arrive at stranger hours and are exactly as short.

  **What I promised**
  - Send every draft by Tuesday evening so she has a full day
  - Never ask for a fourth comment
  - Keep the list of lines she liked up to date
  - Read her author's manuscript when she asks, and return three comments, not thirty
  - **Still open:** Show her the book outline before anyone else sees it
sylvics-up: "[[0. Service & Altruism Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - sylvics-dashboard
  - transparent-bg
syl-icon: ✂️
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
  - date: "2025-12-18 07:10"
    text: "Issue 53, the last of the year. Cut: the paragraph that summarised the year, because the issue already did. Question: do you want them to reply? Liked: the last line. Sent at 07:30 as it stood."
  - date: "2025-10-19 20:30"
    text: First Sunday call from Copenhagen, both of us with colds. The draft was open in the shared document. She typed her three comments while I watched, which felt like being read aloud.
  - date: "2025-09-14 11:00"
    text: "Not about writing. She told me properly: Copenhagen in October. Afterwards she still asked when the next draft was coming."
  - date: "2025-06-17 21:40"
    text: Issue 42. She cut my favourite sentence, the one about the backlog as a reservoir. I restored it, read the issue aloud, and cut it again. It went out without it and was the most read thing I have written.
  - date: "2025-02-27 06:50"
    text: "Issue 34, a week late, about the slip. Her question: why are you apologising in paragraph two? I was not aware that I was. Removed."
  - date: "2025-01-08 19:15"
    text: Draft of issue 31 back with exactly three comments. The year begins as the last one ended.
Resources_Shared:
  - "[[🧭 Noor's three comments]]"
  - "[[📕 On Writing Well]]"
  - "[[📰 Politics and the English Language]]"
  - "[[📝 Issue 42 - Your backlog is a stock, not a list]]"
  - "[[📱 Writing craft|Cut the first paragraph]]"
Resources_Shared_Urls: []
Dashboard_Prefix: MENTORSHIP
Dashboard_Prefix_Color: "#e9d5ff"
created: 2025-01-08
updated: 2025-12-18
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
