---
Type: Protocol
Intent: Close the day
Difficulty: Intermediate
syl-icon: 🌇
Status: Active
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
sylvics-fullscreen: true
sylvics-up: "[[3. Meditation Protocols Manager]]"
Resources:
  - "[[📕 Moral Letters to Lucilius]]"
  - "[[⚓ Audit the day without a judge]]"
  - "[[🔹 Evening shutdown]]"
  - "[[🔭 Stoic exercises that survive contact with a week]]"
Action_Items:
  - text: Three questions at shutdown, on workdays, before the card for tomorrow
    completed: true
  - text: Answers in one line each, in the daily note
    completed: true
  - text: Read it back on Sunday without adding adjectives
    completed: false
Carried_By: "[[🔹 Evening shutdown]]"
Header_Schema:
  - color: "#F5C842"
    icon: 🚦
    label: Status
    key: Status
    type: select
    options:
      - Active
      - Paused
      - Archived
    formula: ""
    folder: ""
    hideZero: false
    subFormula: "const nm = String((p.file && (p.file.name || p.file.basename)) || \"\").replace(/\\.md$/, \"\"); if (!nm) return \"\"; const tf = p.file && p.file.path ? app.vault.getAbstractFileByPath(p.file.path) : null; const own = tf ? ((app.metadataCache.getFileCache(tf) || {}).frontmatter || {}) : {}; let cb = own.Carried_By || p.Carried_By; if (Array.isArray(cb)) cb = cb[0]; cb = String((cb && cb.path) || cb || \"\").replace(/^.*?\\[\\[|\\]\\].*$/g, \"\").split(\"|\")[0].split(\"/\").pop().replace(/\\.md$/, \"\").trim(); let c = 0, last = \"\"; for (const f of app.vault.getMarkdownFiles()) { if (!f.path.startsWith(\"07 - Journal/01 Daily\")) continue; const fm = (app.metadataCache.getFileCache(f) || {}).frontmatter; if (!fm) continue; let hit = String(fm.Meditation_Protocol || \"\").includes(nm) && parseFloat(fm.Meditate) > 0; if (!hit && cb) hit = Object.values(fm).some(v => Array.isArray(v) && v.some(it => it && typeof it === \"object\" && String(it.name || \"\").includes(cb) && (it.completed === true || it.completed === \"true\"))); if (!hit) continue; c++; const d = f.basename.slice(0, 10); if (d > last) last = d; } const unit = cb ? (c > 1 ? \" days\" : \" day\") : (c > 1 ? \" sessions\" : \" session\"); return c ? c + unit + \" · last \" + window.moment(last).format(\"D MMM YYYY\") : (cb ? \"Not done yet\" : \"No sessions yet\");"
  - color: "#e5e7eb"
    icon: 🎚️
    label: Difficulty
    key: Difficulty
    type: select
    options:
      - Beginner
      - Intermediate
      - Advanced
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🎯
    label: Intent
    key: Intent
    type: text
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#7dd3fc"
    icon: 🔹
    label: Carried by
    key: Carried_By
    emptyText: No habit · pick one
    type: folder_select
    options: []
    formula: ""
    folder: 02 - Planning/2. ♟️ Strategy/2. 🔹 Habits
    hideZero: false
Dashboard_Layout:
  - color: "#F5C842"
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
  - color: "#F5C842"
    icon: 🪷
    label: INSTRUCTIONS
    key: Instructions
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    noStretch: true
    column: left
  - color: "#F5C842"
    icon: 📖
    label: ABOUT THIS PRACTICE
    key: Description
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    noStretch: true
    column: right
  - color: "#F5C842"
    icon: ☑️
    label: COMMITMENTS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideProgress: true
    countWord: kept
    accentPanel: true
  - color: "#F5C842"
    icon: 🗓️
    label: Log
    key: ""
    type: tab_marker
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#F5C842"
    icon: 📊
    label: SESSIONS
    key: ""
    type: protocol_telemetry
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#F5C842"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    byName: true
    notProp: Meditation_Protocol
    hideEmpty: true
  - color: "#F5C842"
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
  - color: "#F5C842"
    icon: 📚
    label: GOES WITH
    key: Resources
    type: resource_grid
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    fill: true
    notin: Carried_By
  - color: "#F5C842"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    hideEmpty: true
    noStretch: true
  - color: "#F5C842"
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
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
Dashboard_Header_Color: "#F5C842"
Strip_Emojis: true
Description: |-
  Three questions at the end of the working day, attached to [[🔹 Evening shutdown]] so that it happens when the laptop closes and not when I remember.

  It is modelled on Seneca's account of his own habit. He says that when the lamp is out and the house is quiet he goes back over the whole day, what he said and what he did, hiding nothing from himself, and then tells himself: see that you do not do it again, this time I pardon you. I expected to find the passage in [[📕 Moral Letters to Lucilius]], which is what I read on Sundays. It is in his essay on anger. The letters circle the same habit, and letter 83 begins with him accounting to Lucilius for an ordinary day, hour by hour.

  > [!note] The part that matters
  > He examines himself *and then goes to sleep soundly*. It is an audit, not a trial. That became [[⚓ Audit the day without a judge]].

  Of everything I tried in [[🔭 Stoic exercises that survive contact with a week]], this is the one that stayed, because it has a hook.

  **What I notice**

  - The last question does the work. A fault with a next chance is a plan. A fault without one is weather.
  - On bad days I want to skip question one and go straight to the charges. The order is there to stop me.
  - It takes **four minutes**. When it takes fifteen I have started prosecuting.
  - It did not survive the week of 10 February at all. It came back on the 21st with the gym.
  - By June: most workdays. Question four is the last column of Dad's repair notebooks, *what I would do differently*, which I did not know in January.
Instructions: |-
  1. Close the laptop. Clear the desk. *Then* the questions, not before.
  2. **What did I do today that I said I would?** Name it, even if it is one thing.
  3. **Where did I fall short?** Stated as a fact, in one line, with no adverbs. *Cut Sam off twice in the review.* Not *I was terrible in the review.*
  4. **What would I do differently, and when is the next chance?** If there is no next chance, drop it.
  5. Write the three lines in the daily note.
  6. Write tomorrow's first task on the card. Leave the room.
Cover_Alignment: Right
Dashboard_Background: ""
Dashboard_Prefix: MEDITATION
Dashboard_Prefix_Color: "#fde68a"
Resources_Urls: []
created: 2025-01-26
updated: 2025-06-29
demo: true
---

```sylvics-view
EntityDashboardHero
```
