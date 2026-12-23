---
Urgency: 🔴 High
Importance: 🔴 High
ProsCons: |-
  **Two lanes**
  - ➕ Fast, familiar, no argument this month
  - ➕ Each of us keeps what we promised our customers
  - ➖ The engineers are one team; two lanes means two queues for the same people
  - ➖ The org chart changes and the work does not
  - ➖ Every conflict is deferred to the week it hurts

  **One list, one order**
  - ➕ One answer to *what is next*
  - ➕ [[Lucía Ortega]] can run one stand-up about one thing
  - ➖ Slower to agree; we need rules for ordering before we order
  - ➖ Some Exceptions work will sit below Tracking work, with my name on the list
tags:
  - decision
Decision_Status: ✅ Decided
date: 2025-06-03
Inspiration: |-
  - [[💎 The structure of a system explains more than the people in it]]. Two lanes would have rebuilt the old structure inside the new team, and then we would have blamed each other for behaving as it told us to.
  - [[Lucía Ortega]], plainly: she will not split the on-call rota or the stand-up, so the roadmap can match the team or it can be fiction.
  - [[Greta Holm]], to her credit, argued her own proposal down once she saw the engineers' calendar.
  - [[📌 Draft the roadmap principles with Lucía]], already under way: five sentences everyone can argue with.
dilemma: |-
  Since 12 May, Exceptions and Tracking are one team with two product managers, two backlogs and two sets of promises.

  [[Greta Holm]] proposed **two lanes**: her roadmap and mine, side by side, each with its share of the engineers. It is tidy and it would be ready by Friday.

  The alternative is **one list in one order**, which means that for every pair of items one of us loses, in writing.
outcome: |-
  **One list with one order,** decided on 3 June with Greta and Lucía, on an afternoon when I could not concentrate because Mum was in surgery. I am noting that because the decision was sound anyway.

  It lives on the [[One-roadmap board]]. The ordering rules are the principles, finished on 5 June.
Consequences: |-
  - **18 June:** Q3 planning ran as one list, one order. Shorter than either of the old planning meetings.
  - **8 August:** the merged roadmap was published and [[📂 Merge the Exceptions and Tracking roadmaps]] closed.
  - Two things I cared about went below the line for Q3. I disliked it both times and could not fault the order.
  - Greta and I had the arguments in June that two lanes would have saved up for October.
Lessons_Learned: |-
  Yes. Write the **rules for ordering** before the order; it turns *mine against yours* into *does this fit the sentence we both signed*.

  I also learned that Greta is easier to disagree with than I had assumed for eight years of sitting near her.
Decision_Quality: 🟢 Yes - Excellent
Analysis_Stage: 🔎 Surface Level
Related_Notes:
  - "[[📂 Merge the Exceptions and Tracking roadmaps]]"
  - "[[Greta Holm]]"
  - "[[Lucía Ortega]]"
  - "[[📌 Draft the roadmap principles with Lucía]]"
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
syl-icon: 🛤️
cssclasses:
  - dashboard
created: 2025-06-03
updated: 2025-08-10
demo: true
---

```sylvics-view
EntityDashboardHero
```
