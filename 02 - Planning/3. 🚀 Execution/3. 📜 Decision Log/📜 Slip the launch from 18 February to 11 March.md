---
Urgency: 🔴 High
Importance: 🔴 High
ProsCons: |-
  **Hold 18 February**
  - ➕ Keeps the date Joachim Adler's team has sold against
  - ➕ We might be lucky: real traffic may be gentler than the test
  - ➖ The one failing line on the [[Launch readiness checklist]] is the one about staying up
  - ➖ A first morning that falls over is the only launch customers remember

  **Slip to 11 March**
  - ➕ Time to fix the cause and run a second test at full volume
  - ➕ Time to do something about the too-long list Rafael showed us in Rotterdam
  - ➖ A broken promise, with my name on it
  - ➖ Customer Success has to ring everyone who was told a date
  - ➖ Sales loses the quarter's best story
tags:
  - decision
Decision_Status: ✅ Decided
date: 2025-02-12
Inspiration: |-
  - The [[Launch readiness checklist]]: the go or no-go was run against it, line by line, and it does not have a line for *hoping*.
  - Nadia Rahimi had said in January that the test plan was too gentle. I let a compromise stand. The test that failed was the gentle one.
  - [[🧭 Candour]]: say the true thing in the room, kindly and early. Early had already gone.
  - [[Priya Raman]], beforehand in the corridor, in four words: *it is not ready*.
dilemma: |-
  The Exceptions Inbox is due to go to every customer on **18 February**. Yesterday the load test **failed at a third of expected volume**.

  Go or no-go at 15:00 today, eleven people in the room. Sales has promised the date to customers. The recommendation is mine to make; the decision is [[Dov Almasi]]'s.

  **Launch on the 18th and fix under traffic, or slip three weeks to 11 March.**
outcome: |-
  **Slip the launch three weeks, to Tuesday 11 March.** That was my recommendation in the room. Joachim was furious and asked whether I understood what I was doing to his quarter. I said yes. [[Dov Almasi]] backed the recommendation, later in the meeting than I would have liked.

  New date: **Tuesday 11 March.** I wrote the one-page memo for Dov and Ivo Stanek that night, until midnight: [[📌 Write the memo recommending the slip]].
Consequences: |-
  - [[📂 Exceptions Inbox general availability]] launched on **11 March** on a system that had passed at full volume.
  - It still was not clean: auto-triage was rolled back that night. A different fault, and one we would have met on 18 February as well, on top of the first.
  - The fortnight cost me: four and a half hours of sleep on the night of the memo, no walks, no writing, a missed issue.
  - Nobody at a customer has mentioned the three weeks since April.

  **Timeline, newest first**

  - *2025-03-11:* Launched at 21:00, three weeks after the original date.
  - *2025-03-03:* Second load test green at full volume.
  - *2025-02-27:* Issue 34 told the story with the names removed. Thirty-one replies.
  - *2025-02-18:* The day it should have launched. Sync with Customer Success on who was promised what.
  - *2025-02-13:* Memo sent to Dov and Ivo.
  - *2025-02-12 15:00:* Go or no-go. Recommended the slip.
  - *2025-02-11:* Load test failed at a third of expected volume.
Lessons_Learned: |-
  The slip was right. **The date was wrong**, and I set the date.

  My estimate in the autumn was built from the plan: tasks, owners, a little padding. I never asked how late launches at Halden usually are. When I finally counted, eight launches were **six weeks late on average**. I had seen most of them. That is [[💎 My launch estimates ignore every launch I have seen]].

  Two changes:

  1. Every date I give now comes with the outside view written next to it.
  2. When QA says the test is too gentle, the test gets harder that day.
Decision_Quality: 🟢 Yes - Excellent
Analysis_Stage: 🔬 Deep Dive
Related_Notes:
  - "[[📂 Exceptions Inbox general availability]]"
  - "[[Dov Almasi]]"
  - "[[Priya Raman]]"
  - "[[📌 Write the memo recommending the slip]]"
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
syl-icon: 🚦
cssclasses:
  - dashboard
created: 2025-02-12
updated: 2025-03-28
demo: true
---

```sylvics-view
EntityDashboardHero
```
