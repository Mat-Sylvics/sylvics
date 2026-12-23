---
Urgency: 🔴 High
Importance: 🔴 High
ProsCons: |-
  **Roll back auto-triage**
  - ➕ Duplicates stop within minutes
  - ➕ Dispatchers start at 06:00 with a list that is long and **true**
  - ➖ The headline feature is off on day one
  - ➖ A second announcement to customers before breakfast

  **Patch forward**
  - ➕ Keeps the feature
  - ➖ A fix written at three in the morning by people awake since seven
  - ➖ Every extra hour makes more duplicates to clean out by hand

  **Roll back everything**
  - ➖ Nothing else was broken
tags:
  - decision
Decision_Status: ✅ Decided
date: 2025-03-12
Inspiration: |-
  There was no research. There was [[Priya Raman]] on the call saying, in order: what is broken, what is not, what she would switch off, how long it would take to switch back on. She proposed it; I only had to recognise it.

  The pre-mortem on the 10th had a line that read *something in triage misbehaves under real data*. We had written down a rollback path for it and nobody had enjoyed doing so.
dilemma: |-
  Launched at 21:00 on Tuesday 11 March. From **23:40** the inbox began creating **duplicate exceptions**: the same late shipment twice, then three times. Oskar Petrov found the cause at 02:10, in auto-triage.

  At **02:40** [[Priya Raman]] proposed rolling auto-triage back and leaving the rest of the launch live.

  Auto-triage is the feature the three-week slip bought time for. It is the answer to *the list is too long*. Turning it off means launching the long list.
outcome: |-
  **Roll back auto-triage, keep everything else.** Agreed at 02:44, four minutes after Priya proposed it. All clear at **03:15**.

  I wrote to Customer Success and Support before going to bed so that it was the first thing they read.
Consequences: |-
  - The inbox stayed up. Customers got the long list on day one and the short one eight days later.
  - [[🧠 The morning after launch night]], written at 11:00 on four hours of sleep, has what it felt like.
  - [[📌 Write up the launch incident with Priya]]: 23:40 to 03:15, minute by minute, without blame. Finished 18 March.
  - [[☕ Launch retrospective]] on 19 March: ninety minutes, five changes agreed.
  - **Auto-triage restored on 20 March** with the new rules. [[📂 Exceptions Inbox general availability]] closed on the 28th.
Lessons_Learned: |-
  Yes, the same again, and I hope as fast.

  Four minutes was possible because the rollback had been **designed on a calm afternoon**, by Priya, and because by 02:40 I trusted her judgment more than my attachment to the feature.

  The expensive decisions that month were the slow ones. This one was cheap.
Decision_Quality: 🟢 Yes - Excellent
Analysis_Stage: 🔬 Deep Dive
Related_Notes:
  - "[[📂 Exceptions Inbox general availability]]"
  - "[[Priya Raman]]"
  - "[[☕ Launch retrospective]]"
  - "[[📌 Write up the launch incident with Priya]]"
  - "[[Auto-triage rules as restored in March]]"
Dashboard_Prefix: DECISION
Header_Schema:
  - color: "#fde047"
    icon: 🚦
    label: Status
    key: Decision_Status
    type: select
    options:
      - 📥 Inbox
      - 🤔 Pending
      - ✅ Decided
      - 🛑 Archived
    formula: ""
    subFormula: "const m = window.moment; const s = String(p.date && p.date.toISODate ? p.date.toISODate() : (p.date || '')).slice(0, 10); const ok = /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m; const st = String(p.Decision_Status || ''); const d = ok ? m(s, 'YYYY-MM-DD').format('D MMM YYYY') : ''; if (/decided/i.test(st)) return d ? 'Decided ' + d : 'Decided · no date'; return d ? 'Since ' + d : 'No date yet';"
    subEdit: date
    folder: ""
    hideZero: false
  - color: "#eab308"
    icon: 🎯
    label: Verdict
    key: ""
    type: formula
    options: []
    formula: "const q = String(p.Decision_Quality || ''); if (!q) return { html: '<span style=\"color:rgba(255,255,255,0.45)\">Not reviewed yet</span>' }; const t = q.replace(/^\\S+\\s/, '').replace(/^(Yes|Mixed|No)\\s*-\\s*/, ''); const c = /yes/i.test(q) ? '#4ade80' : (/mixed/i.test(q) ? '#facc15' : '#f87171'); const w = /yes/i.test(q) ? 'Good decision' : (/mixed/i.test(q) ? 'Mixed' : 'Poor decision'); return { html: '<span style=\"color:' + c + '\">' + w + '</span><span style=\"color:rgba(255,255,255,0.5);font-weight:600\">&nbsp;·&nbsp;' + t + '</span>' };"
    subFormula: "const a = String(p.Analysis_Stage || '').replace(/^\\S+\\s/, ''); return a && !/unanaly/i.test(a) ? 'Reviewed: ' + a : 'How the decision looks in hindsight';"
    subTitle: The review
    subFields:
      - key: Decision_Quality
        label: Was it a good decision, whatever the outcome?
        type: select
        options:
          - "🟢 Yes - Excellent"
          - "🟡 Mixed - Okay"
          - "🔴 No - Bad"
      - key: Analysis_Stage
        label: How deeply have you reviewed it?
        type: select
        options:
          - "⚪ Unanalyzed"
          - "🔎 Surface Level"
          - "🔬 Deep Dive"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 💎
    label: Importance
    key: Importance
    type: select
    options:
      - 🔴 High
      - 🟢 Low
    formula: ""
    subFormula: "const u = String(p.Urgency || '').replace(/^\\S+\\s/, ''); return u ? 'Urgency: ' + u : 'Urgency';"
    subTitle: Urgency
    subFields:
      - key: Urgency
        label: How soon does it need deciding?
        type: select
        options:
          - "🔴 High"
          - "🟢 Low"
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#eab308"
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
  - color: "#eab308"
    icon: ❓
    label: QUESTION
    key: dilemma
    type: textarea
    autoHeight: true
    placeholder: "The choice in front of you, and why it is a choice: what you want, what is in the way."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: ✅
    label: DECISION
    key: outcome
    type: textarea
    autoHeight: true
    placeholder: "What you decided, when, and what you did about it."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: ⚖️
    label: PROS AND CONS
    key: ProsCons
    type: textarea
    autoHeight: true
    placeholder: "Each option with what speaks for it (➕) and against it (➖)."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: 🧭
    label: RESEARCH AND ADVICE
    key: Inspiration
    type: textarea
    autoHeight: true
    placeholder: "Who you asked, what you read, the question that settled it."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: 🔍
    label: Review
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: 🌊
    label: CONSEQUENCES
    key: Consequences
    type: textarea
    autoHeight: true
    placeholder: "What happened after, with dates: the results, good and bad."
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: 🎓
    label: LESSONS LEARNED
    key: Lessons_Learned
    type: textarea
    autoHeight: true
    placeholder: "Looking back: was it a good decision, whatever the outcome, and what would you do again?"
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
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
  - color: "#eab308"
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
      - "empty=No one is linked yet: who it concerned, who you asked."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: 📂
    label: PROJECTS & TASKS
    key: ""
    type: link_table
    slimEmpty: true
    folder: ""
    options:
      - "in=02 - Planning/3. 🚀 Execution/1. 📂 Projects"
      - "in=02 - Planning/3. 🚀 Execution/2. 📌 Tasks"
      - "in=08 - Archive/2. Planning/3. 🚀 Execution"
      - "skip=Masterpage"
      - "direction=both"
      - "column=Note:file"
      - "column=Kind:folder"
      - "sort=name"
      - "limit=20"
      - "empty=No project or task is linked yet: what the decision started."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: 📚
    label: NOTES
    key: ""
    type: link_table
    slimEmpty: true
    linkKey: Related_Notes
    linkFolder: 06 - Permanent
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
      - "empty=No note is linked yet: what you read, what you wrote after."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    slimEmpty: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#eab308"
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
  - color: "#eab308"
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
Dashboard_Prefix_Color: "#fef9c3"
Dashboard_Header_Color: "#fde047"
sylvics-up: "[[📜 0. Decision Log Masterpage]]"
sylvics-fullscreen: true
syl-icon: ⏪
cssclasses:
  - dashboard
created: 2025-03-12
updated: 2025-03-21
demo: true
---

```sylvics-view
EntityDashboardHero
```
