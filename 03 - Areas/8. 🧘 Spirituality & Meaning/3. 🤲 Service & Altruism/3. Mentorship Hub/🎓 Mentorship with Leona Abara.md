---
Status: Active
Subtitle_Key: Focus_Area
Role: Mentors me
Focus_Area: "Being mentored: judgement, asking, and what I am waiting to be given"
Last_Session: 2025-11-21
Next_Milestone: "February lunch: bring the 2026 plan and one question, not five"
Outcome: "Ten years in. In 2025: two paid workshops for her studio, and the lunch on 24 July that ended the flat weeks."
Core_Value: "[[🧭 Finish]]"
Person: "[[Leona Abara]]"
Background: |-
  This profile runs in the other direction. [[Leona Abara]] is **my** mentor, and has been since she hired me into my first product job in October 2015. I keep the note here because the mentorship area would be dishonest if it only held the people I advise.

  It began with [[🕰️ Leona's red pen]]: my first spec came back with one line circled and the rest crossed out. I kept the page.

  **How it works**
  - A long lunch about every six weeks. She chooses the place and I pay half, under protest from both sides.
  - She gives advice **as questions**. In ten years I can count the direct instructions on one hand. One of them was in 2019: *take the Halden job*.
  - She does not follow up. If I do nothing with the question, the next lunch is about something else, and I notice.

  **What she asked in 2025, and what I did with it**

  | When | Her question | What I did |
  |---|---|---|
  | March | *What would you charge if you were not embarrassed?* | Quoted 1,400 for the pricing workshop. She said yes in one line. |
  | July | *What are you waiting to be given?* | [[📜 Ask for the promotion out loud]], a week later. |
  | September | *Who is this document for?* | Rewrote [[📂 Promotion case for Group Product Manager]]. Version two was half the length. |
  | November | *And if the answer is right?* | Still thinking. |

  She is also, twice this year, my client. We keep the two things apart by never discussing invoices at lunch. She breaks this rule to make jokes.

  **What she asks**

  The questions she returns to, written down so that I can ask them of myself before she has to.

  1. **Who is it for?** Every document, every feature, every complaint.
  2. **What are you waiting to be given?** Permission, usually. Nobody is holding it.
  3. **What is the smallest version you would be proud of?** She asked this in 2016 about a feature. It is the root of everything I believe about finishing.
  4. **What did it cost you to find that out?** If the answer is *nothing*, she does not trust the finding.
  5. *And then what?* Asked until I run out of answers. Usually three times.
sylvics-up: "[[0. Service & Altruism Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - sylvics-dashboard
  - transparent-bg
syl-icon: 🖍️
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
  - date: "2025-11-21 13:30"
    text: "After the metrics workshop at her studio, a week after the no. She did not console. She asked whether the two gaps Katarina named were true. One is. Then: and if the answer is right? I had no reply and she let the silence stand."
  - date: "2025-10-27 17:15"
    text: Short call. She wants a second workshop in November, on metrics and uncertainty, built from the statistics course. I said 1,600 without my voice going up at the end.
  - date: "2025-09-09 08:40"
    text: "Sent her version two of the promotion case. One line back: better, now cut the paragraph where you thank everyone."
  - date: "2025-07-24 12:45"
    text: The long lunch. Three weeks of flat, and I described them as a scheduling problem. She listened for twenty minutes and asked what I am waiting to be given. I did not answer at the table. I answered on the tram.
  - date: "2025-04-11 13:15"
    text: "Lunch after the pricing workshop. Her review: the second hour was better than the first because I stopped presenting and started asking. Noted without enjoyment."
  - date: "2025-03-10 18:00"
    text: Call about a pricing workshop for her ten people. She asked what I would charge if I were not embarrassed.
Resources_Shared:
  - "[[🕰️ Leona's red pen]]"
  - "[[📂 Pricing workshop for Brightwater Studio]]"
  - "[[🤝 Brightwater Studio - metrics workshop]]"
  - "[[🧠 Asking is not the same as demanding]]"
  - "[[📰 Managing Oneself]]"
Resources_Shared_Urls: []
Dashboard_Prefix: MENTORSHIP
Dashboard_Prefix_Color: "#e9d5ff"
created: 2025-01-12
updated: 2025-12-12
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
