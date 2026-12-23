---
Status: Active
Subtitle_Key: Focus_Area
Role: Two-way
Focus_Area: "A trade between peers: she teaches me to read the machine, I edit her documents"
Last_Session: 2025-11-18
Next_Milestone: "January: she reviews my first query against the scorecard data without softening it"
Outcome: I can read a query plan. Her design documents now open with the decision. Neither of us would call the other a mentor aloud.
Core_Value: "[[🧭 Candour]]"
Person: "[[Priya Raman]]"
Background: |-
  Not a hierarchy. An exchange, running since February 2021, between two people who build the same thing from opposite ends.

  [[Priya Raman]] is a staff engineer and was my counterpart on the Exceptions Inbox for three years. She argues with the plan in the meeting and defends it outside. We trust each other because of a disagreement in 2024 about pilot scope that neither of us won.

  **What she gives me**
  - She taught me to **read a query plan**. Not to write good SQL, which I still do not, but to look at what the database intends to do and see where the time goes. It is why [[♦️ SQL for product questions]] exists as a skill at all.
  - Her incident reports. I read them the way I read Zinsser. The one after the launch night is the clearest thing written at Halden this year.
  - The sentence *what would have to be true?*, applied to every date I have ever proposed.

  **What I give her**
  - I edit her design documents. She writes them bottom-up, the way the system is built, and I move the decision to the first paragraph. She complains each time and keeps the edit.
  - A product person who will say *I do not understand* in the room, so that the others do not have to.

  **After the reorganisation**
  She moved to Platform on 12 May and her desk was empty by nine. We kept the exchange as a monthly session with one document each, on top of the lunches. It matters more now that we no longer share a backlog. She has no stake in my roadmap, and so her opinion of it is free.

  The project we built together: [[📂 Exceptions Inbox general availability]].
sylvics-up: "[[0. Service & Altruism Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - sylvics-dashboard
  - transparent-bg
syl-icon: 🔁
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
  - date: "2025-11-18 12:30"
    text: "Her birthday lunch, 40, four days after my no. She did not mention it until the coffee. Then: was the reasoning sound? I said partly. She said, then use the sound part. Also brought a design document, because she is who she is."
  - date: "2025-09-08 16:00"
    text: Monthly. I asked her to sponsor the promotion case from the engineering side. She read it at the table and marked two claims as 'unfalsifiable'. Both came out.
  - date: "2025-06-26 21:00"
    text: "At Dov's farewell, after her speech. I asked how she wrote it. She said: like an incident report. What happened, what it cost, what we keep."
  - date: "2025-05-12 09:00"
    text: "New structure effective. Her desk empty. We agreed the monthly session standing by the lifts: one document each, an hour, no agenda beyond that."
  - date: "2025-03-13 10:00"
    text: Started the incident write-up together. She wrote the timeline, I wrote the summary, and then she rewrote my summary to remove the word 'unfortunately'.
  - date: "2025-03-12 02:40"
    text: "She proposed rolling back auto-triage and I agreed in four minutes. Not a session. The clearest lesson of the year anyway: say the reversible thing early."
  - date: "2025-01-07 11:00"
    text: Started the launch readiness checklist. She read a query plan aloud to me for the list-length numbers and made me find the slow step myself.
Resources_Shared:
  - "[[📜 Roll back auto-triage on launch night]]"
  - "[[☕ Launch retrospective]]"
  - "[[🧭 One-page decision memo]]"
  - "[[🎬 Simple Made Easy]]"
  - "[[📰 Choose Boring Technology]]"
Resources_Shared_Urls: []
Dashboard_Prefix: MENTORSHIP
Dashboard_Prefix_Color: "#e9d5ff"
created: 2025-01-07
updated: 2025-11-18
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
