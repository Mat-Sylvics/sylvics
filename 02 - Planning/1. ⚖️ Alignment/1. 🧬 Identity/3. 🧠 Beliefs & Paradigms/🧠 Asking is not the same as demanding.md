---
type: belief
sylvics-up: "[[🧠 0. Beliefs Masterpage]]"
origin: |-
  **24 July**, a long lunch with [[Leona Abara]], three weeks into having a new manager I had told nothing. I was explaining, at some length, how the group role would probably be decided. Leona let me finish and asked: *what are you waiting to be given?*

  I did not have an answer, which was the answer. I wrote this belief that evening. A week later I told Katarina I wanted the role and asked what stood in the way: [[☕ The frank one-to-one]].
cssclasses:
  - dashboard
  - sylvics-fullscreen
  - sylvics-value
  - sylvics-belief
core_premise: |-
  **Nobody hands out what you have not asked for.** Saying what I want, plainly, to the person who can give it, is not pushiness. It is information they need and do not have.

  I had confused dignity with silence. They are different things: [[💎 Dignity is not the same as never asking for anything]].

  It is the working part of [[🧭 Candour]]. Conviction, honestly: a little better than even. I believe it on the days I have just done it.
daily_application: |-
  - If I want something from someone, I say it to them, in a sentence that has the word *want* in it.
  - I ask for sponsors by name. (September: I did, and they said yes.)
  - I ask what stands in the way, and write down the answer.
  - I ask once. Asking twice is where it starts to become the other thing.
  - The skill is [[♦️ Hard conversations]]; this belief is what makes me book the room.
would_change_mind: Three asks in a row heard as pushing by people I trust. One no is information. A pattern of them would mean my phrasing, or this workplace, is the problem, and I would want to know which.
counter_argument: |-
  **The answer can be no, and then you have a no on the record.** I made the case well ([[📂 Promotion case for Group Product Manager]]), and on 14 November I heard *not this cycle*. Had I never asked, I could still be telling myself it was coming.

  I prefer the no. But I should not pretend asking is free: it cost me the comfortable version of the story, and there are workplaces, and families, where asking is heard as demanding however you phrase it.

  The sentence for the week after a no is [[💭 I am not my job title]]. It helps, and it does not make the no into a yes.
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#f472b6"
Header_Schema:
  - color: "#f472b6"
    icon: 🚦
    label: Status
    key: Belief_Status
    type: select
    options:
      - 🟢 Core
      - 🟡 Developing
      - 🟠 Challenged
      - 📦 Overcome / Discarded
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📓
    label: Days Observed
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let c = 0; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) c++; } return c + (c === 1 ? ' day' : ' days');"
    folder: ""
    hideZero: false
  - color: "#f59e0b"
    icon: ⚡
    label: Challenged
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let c = 0, o = 0; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) o++; if (x.paradigms_challenged && String(x.paradigms_challenged).includes(n)) c++; } return c ? c + ' of ' + o + (o === 1 ? ' day' : ' days') : (o ? 'None of ' + o : 'Not yet');"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Last Observed
    key: ""
    type: formula
    options: []
    formula: "if (!dv || !p || !p.file) return '--'; const n = p.file ? p.file.name : p.name; let last = ''; for (const x of dv.pages('#type/daily-note')) { if (x.paradigms_observed && String(x.paradigms_observed).includes(n)) { const d = String(x.file.name).slice(0, 10); if (d > last) last = d; } } if (!last) return 'Not yet'; const m = window.moment(last, 'YYYY-MM-DD'); return m.isValid() ? m.format('DD MMMM YYYY') : last;"
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#f472b6"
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
  - color: "#f472b6"
    icon: 💡
    label: CORE PREMISE
    key: core_premise
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🌱
    label: WHERE IT CAME FROM
    key: origin
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔄
    label: DAILY APPLICATION
    key: daily_application
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🧪
    label: WHAT WOULD CHANGE MY MIND
    key: would_change_mind
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🗣️
    label: COUNTER-ARGUMENT
    key: counter_argument
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🔎
    label: Evidence
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
    icon: 🕰️
    label: MEMORIES
    key: ""
    type: historical_evidence
    folder: 02 - Planning/1. ⚖️ Alignment/1. 🧬 Identity/4. 🕰️ Roots & Memories
    options: []
    options2: []
    width: 100%
    hideZero: true
    allowCreate: true
  - color: "#f472b6"
    icon: 📓
    label: DAYS OBSERVED
    key: ""
    type: belief_evidence
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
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
  - color: "#f472b6"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#f472b6"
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
Belief_Status: 🟡 Developing
Dashboard_Prefix: BELIEF
Dashboard_Prefix_Color: "#ec4899"
tags:
  - belief
syl-icon: 🙋
Banner: "[[99 - Meta/4. Attachments/3. Sylvics Art/Banners/Belief - Asking is not the same as demanding Banner.png]]"
created: 2025-07-24
updated: 2025-11-16
demo: true
---

```sylvics-view
EntityDashboardHero
```
