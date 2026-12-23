---
Status: Active
Subtitle_Key: Focus_Area
Role: I mentor
Focus_Area: From associate to product manager, and what comes after the title
Last_Session: 2025-12-05
Next_Milestone: Sam runs a quarterly planning session alone in January
Outcome: Promoted to product manager on 1 September 2025, two and a half years after his first week in product.
Core_Value: "[[🧭 Candour]]"
Person: "[[Sam Okoye]]"
Background: |-
  [[Sam Okoye]] came to product from customer support in April 2023. Amara, his manager there, sent him to me in his first week with the words *he listens, teach him to stop apologising for it*. I have mentored him since. He is 27, writes specs like novels, and asks what I would have done at his age, a question I answer worse every year.

  **The arrangement**
  - A fortnightly hour on Fridays, at [[☕ Tern & Tide]] and never in the office.
  - He brings **one real situation**. Not a topic. A situation with a person in it.
  - I do not fix it. I ask what he would say first, and then we cut the first two sentences.

  **What he wanted in January**
  1. To run a launch of his own, start to finish.
  2. To disagree with an engineer without rehearsing it for a week. This is [[♦️ Hard conversations]], and it is my weak skill too, which I told him.
  3. To be considered for product manager *some time in 2025*. He said it to the table. I made him say it again to me.

  **What happened**
  He ran his first launch in May, a filter for the carrier portal, small and clean. On **1 September he was promoted**. I took him to lunch the next day, see [[🎫 Sam's promotion lunch]].

  > [!note] The honest part
  > His promotion came while my own case was a blank document. I was glad, and not only glad, and I wrote that down where it belongs: [[🧠 Glad and not only glad]]. None of it is his to carry.

  The notes from these Fridays may become something: [[🔍 Turn the mentoring notes for Sam into a short guide]].

  **What I promised**
  - Read every spec he sends within two working days
  - Put his name forward for the portal filter launch
  - Write two paragraphs for his promotion file when Esther asked
  - Take him to one meetup where he knows nobody
  - Tell him, before he hears it elsewhere, how my own case went
  - **Still open:** Draft the outline of the guide and show it to him first
sylvics-up: "[[0. Service & Altruism Masterpage]]"
sylvics-fullscreen: true
cssclasses:
  - dashboard
  - sylvics-dashboard
  - transparent-bg
syl-icon: 🌱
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
  - date: "2025-12-05 16:00"
    text: Last hour of the year. He asked how I took the no in November. I told him the true version, including the day I did not take it well. He was quiet and then said that was more useful than the promotion advice.
  - date: "2025-10-24 16:00"
    text: "First real conflict as a product manager: an engineer said his estimate was fiction. We wrote the reply together. Four sentences, no apology in any of them."
  - date: "2025-09-02 12:30"
    text: Promotion lunch at the Herring House. Not a session, but he asked what changes now. Nothing on Monday, everything by spring.
  - date: "2025-05-07 18:30"
    text: "Took him to the product meetup. He asked a question in front of sixty people and his voice did not shake. Debrief on the walk to the tram: I told him exactly why the question was good."
  - date: "2025-04-17 15:30"
    text: Birthday coffee, 28. Launch plan for the portal filter reviewed over cake. He had written nine pages. We found the one page inside them.
  - date: "2025-03-28 16:00"
    text: "He wanted the launch night explained, the rollback and all. I walked him through the timeline minute by minute. His question: who decided? Priya proposed, I agreed, in four minutes. He wrote down 'four minutes'."
  - date: "2025-02-21 16:00"
    text: The week after the slip. He asked how I am and meant it, so the hour was partly mine. Mentoring goes in both directions more often than the word admits.
  - date: "2025-01-24 16:00"
    text: "Situation: a customer who e-mails him instead of support, out of habit. We drafted the sentence that sends her back kindly."
  - date: "2025-01-10 16:00"
    text: "First hour of the year. He writes specs like novels. Homework: the same spec at half the length, and notice what he misses. He missed nothing."
Resources_Shared:
  - "[[🧭 One-page decision memo]]"
  - "[[📕 Inspired]]"
  - "[[📕 Continuous Discovery Habits]]"
  - "[[🧭 Interview snapshot]]"
  - "[[♦️ Hard conversations]]"
Resources_Shared_Urls: []
Dashboard_Prefix: MENTORSHIP
Dashboard_Prefix_Color: "#e9d5ff"
created: 2025-01-10
updated: 2025-12-05
demo: true
---

```sylvics-view
EntityDashboardHero | dv.current(
```
