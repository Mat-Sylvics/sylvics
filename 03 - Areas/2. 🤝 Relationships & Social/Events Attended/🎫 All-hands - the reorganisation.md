---
Event_Summary: Marguerite Aldous announced value streams from 12 May, in forty minutes and eleven slides. Exceptions merges with Tracking, Priya goes to Platform, and Dov's job is gone in all but name.
Action_Items:
  - text: Ask Dov, directly, what this means for him
    completed: true
  - text: Write down what my team needs to hear before they hear it in a corridor
    completed: true
  - text: Lunch with Priya before her desk is empty
    completed: true
  - text: "Put an hour with Greta in the calendar: two backlogs, one conversation"
    completed: true
  - text: Do not write the newsletter about this. Not yet, possibly not ever
    completed: true
tags:
  - event
Type:
  - Meeting
Date: 2025-04-29
Place: "[[☕ Quay House]]"
Location: Quay House, the canteen floor, Greywater Docks
Contacts:
  - "[[Callum Reid]]"
  - "[[Dov Almasi]]"
  - "[[Priya Raman]]"
  - "[[Greta Holm]]"
Notes: |-
  Tuesday, 10:00, everyone at [[🏢 Halden Freight Systems]] standing in the canteen because no room holds 420 people. Marguerite Aldous did it herself, which I will give her.

  **What was said**
  - From **12 May** the company is organised in *value streams*, not product areas.
  - Exceptions and Tracking become one team in the Operations Suite. One team, and for now two backlogs. That became [[📂 Merge the Exceptions and Tracking roadmaps]].
  - [[Priya Raman]] moves to the Platform group.
  - A Director of Product will run each stream. Nobody said the words *VP Product* at all, which is how I learned that [[Dov Almasi]]'s role is gone in all but name.

  **What was not said**
  - Who the director for our stream is.
  - What happens to Dov. He stood at the back by the coffee machine with his arms folded and looked at the slides as if he had seen them before, because he had.

  [[Callum Reid]] predicted this in March, to the week, and had the grace to say nothing until lunch. He has survived three of these and intends to narrate the fourth.

  **What the room did**

  **The first ten seconds:** nobody moved. Then 400 people looked at their phones at once, as if the org chart might be in there.

  - Engineering took it best. Lucía already had a list.
  - Sales clapped, briefly, alone.
  - [[Greta Holm]] and I found each other's eyes across the room and both did the same small shrug. We now share a roadmap. We have not yet shared a meal.
  - Priya asked the only real question: *who decides priorities when two backlogs disagree?* The answer was a paragraph long and contained no name.

  I went back to my desk and finished the Nordlys backlog, because it was there and it was mine. Then I sat through a lecture on hypothesis tests and heard half of it. The rest went into [[🧠 The day the org chart moved]].

  > [!note] Two weeks later
  > Angry, mostly on Dov's behalf, and it has not entirely gone. He told me the next day that he is leaving in June.
Related_Files:
  - "[[2025-04-29-Tuesday]]"
Status: Attended
Category:
  - Professional
Energy_Delta: -40
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
sylvics-fullscreen: true
sylvics-up: "[[3. Events & Experiences]]"
Dashboard_Layout:
  - color: "#f43f5e"
    icon: 🎯
    label: SUMMARY
    key: Event_Summary
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: "#f43f5e"
    icon: 👤
    label: WITH
    key: Contacts
    type: link_list
    folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/👤 Contacts
    options: []
    options2: []
    width: 50%
    hideZero: true
    allowCreate: true
  - color: "#f43f5e"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: "#f43f5e"
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    foldDone: true
    itemName: STEP
    itemNames: steps
  - color: "#f43f5e"
    icon: 📓
    label: THE DAY
    key: Related_Files
    type: vault_links
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#f43f5e"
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
    slimEmpty: true
Dashboard_Prefix: EVENT ATTENDED
Dashboard_Header_Color: "#f43f5e"
Header_Schema:
  - color: "#e5e7eb"
    icon: 📅
    label: When
    key: ""
    type: formula
    options: []
    formula: "const s = String(p.Date && p.Date.toISODate ? p.Date.toISODate() : (p.Date || '')).slice(0, 10); const m = window.moment; return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m ? m(s, 'YYYY-MM-DD').format('D MMMM YYYY') : '--';"
    subFormula: "const s = String(p.Date && p.Date.toISODate ? p.Date.toISODate() : (p.Date || '')).slice(0, 10); const m = window.moment; return /^\\d{4}-\\d{2}-\\d{2}$/.test(s) && m ? m(s, 'YYYY-MM-DD').format('dddd') : '';"
  - color: "#e5e7eb"
    icon: 📍
    label: Where
    key: ""
    type: formula
    options: []
    formula: "const raw = String(p.Place && p.Place.path ? p.Place.path : (p.Place || '')).replace(/^!?\\[\\[|\\]\\]$/g, '').split('|')[0]; const f = raw ? app.metadataCache.getFirstLinkpathDest(raw, '') : null; const name = f ? f.basename.replace(/^[^\\p{L}\\p{N}]+/u, '').trim() : ''; const loc = String(p.Location || '').trim(); if (f) return { html: name, link: f.path }; return loc ? loc.split(',')[0] : '--';"
    subFormula: "const raw = String(p.Place && p.Place.path ? p.Place.path : (p.Place || '')).replace(/^!?\\[\\[|\\]\\]$/g, '').split('|')[0]; const f = raw ? app.metadataCache.getFirstLinkpathDest(raw, '') : null; const name = f ? f.basename.replace(/^[^\\p{L}\\p{N}]+/u, '').trim() : ''; const loc = String(p.Location || '').trim(); if (!loc) return ''; if (!f) return loc.split(',').slice(1).join(',').trim(); const esc = name.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&'); const rest = loc.replace(new RegExp('^' + esc + ',?\\\\s*', 'i'), ''); return rest.toLowerCase() === name.toLowerCase() ? '' : rest;"
  - color: "#e5e7eb"
    icon: 🏷️
    label: Kind
    key: ""
    type: formula
    options: []
    formula: const a = [].concat(p.Category || []).filter(Boolean).map(String); const b = [].concat(p.Type || []).filter(Boolean).map(String); const s = [a.join(', '), b.join(', ')].filter(Boolean).join(' · '); return s || '--';
  - color: "#e5e7eb"
    icon: 🔋
    label: Energy
    key: ""
    type: formula
    options: []
    formula: "const v = parseFloat(p.Energy_Delta); if (isNaN(v)) return '--'; const col = v < 0 ? '#f87171' : v > 0 ? '#34d399' : '#e5e7eb'; return { html: (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v), color: col };"
    subFormula: "const v = parseFloat(p.Energy_Delta); if (isNaN(v)) return ''; return v <= -25 ? 'drained' : v < 0 ? 'tiring' : v === 0 ? 'no change' : v < 25 ? 'good' : 'lifted';"
    hideEmpty: true
  - color: "#e5e7eb"
    icon: 🚦
    label: Status
    key: ""
    type: formula
    options: []
    formula: "const s = String(p.Status || '').trim(); if (!s || /attended/i.test(s)) return '--'; return { html: s, color: /cancel/i.test(s) ? '#f87171' : '#fbbf24' };"
    hideEmpty: true
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Cover_Alignment: Right
Inherit_Blueprint: ""
Dashboard_Prefix_Color: "#fda4af"
Dashboard_Background: ""
syl-icon: 📣
created: 2025-04-29
updated: 2025-05-12
demo: true
---

```sylvics-view
EntityDashboardHero
```
