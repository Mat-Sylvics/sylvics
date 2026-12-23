---
Event_Summary: First meeting of the statistics reading group. Four people, chapter one, one hour.
Action_Items:
  - text: Book the room at Folio Upstairs for an hour
    completed: true
  - text: Send chapter one round to everyone who said yes
    completed: true
  - text: "Next month: bring two questions and stop talking"
    completed: false
  - text: Ask Tomasz to open with his question about drawing uncertainty
    completed: false
tags:
  - event
Type:
  - Meeting
Date: 2025-09-17
Place: "[[🪩 Folio Upstairs]]"
Location: Folio Upstairs, Lantern Row
Contacts:
  - "[[Bao Nguyen]]"
  - "[[Tomasz Wilk]]"
Notes: |-
  The idea was six people and one chapter a month, see [[🔍 A statistics reading group at Halden]]. **Four came**, which is a group.

  Chapter one of [[📕 The Art of Statistics]], in the room at [[🪩 Folio Upstairs]], because a meeting room at the office would have turned it into a meeting.

  - [[Bao Nguyen]] had read it twice and brought an interval for everything.
  - Tomasz wanted to know how you *draw* uncertainty. Nobody could tell him. That is next month's question.
  - The fourth came from Support and said almost nothing, and took the most notes.

  I talked too much. Next time I bring two questions and stop.
Related_Files:
  - "[[2025-09-17-Wednesday]]"
Status: Attended
Category:
  - Professional
Energy_Delta: 10
cssclasses:
  - entity-theme
  - dashboard
  - sylvics-dashboard
  - transparent-bg
sylvics-fullscreen: true
sylvics-up: "[[3. Events & Experiences]]"
Dashboard_Layout:
  - color: '#f43f5e'
    icon: 🎯
    label: SUMMARY
    key: Event_Summary
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#f43f5e'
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
  - color: '#f43f5e'
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#f43f5e'
    icon: ☑️
    label: NEXT STEPS
    key: Action_Items
    type: action_items
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    foldDone: true
    itemName: STEP
    itemNames: steps
  - color: '#f43f5e'
    icon: 📓
    label: THE DAY
    key: Related_Files
    type: vault_links
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#f43f5e'
    icon: 🔗
    label: LINKED FROM
    key: ''
    type: linked_from
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    slimEmpty: true
Dashboard_Prefix: EVENT ATTENDED
Dashboard_Header_Color: "#f43f5e"
Header_Schema:
  - color: '#e5e7eb'
    icon: 📅
    label: When
    key: ''
    type: formula
    options: []
    formula: 'const s = String(p.Date && p.Date.toISODate ? p.Date.toISODate() : (p.Date || '''')).slice(0, 10); const m = window.moment; return /^\d{4}-\d{2}-\d{2}$/.test(s) && m ? m(s, ''YYYY-MM-DD'').format(''D MMMM YYYY'') : ''--'';'
    subFormula: 'const s = String(p.Date && p.Date.toISODate ? p.Date.toISODate() : (p.Date || '''')).slice(0, 10); const m = window.moment; return /^\d{4}-\d{2}-\d{2}$/.test(s) && m ? m(s, ''YYYY-MM-DD'').format(''dddd'') : '''';'
  - color: '#e5e7eb'
    icon: 📍
    label: Where
    key: ''
    type: formula
    options: []
    formula: 'const raw = String(p.Place && p.Place.path ? p.Place.path : (p.Place || '''')).replace(/^!?\[\[|\]\]$/g, '''').split(''|'')[0]; const f = raw ? app.metadataCache.getFirstLinkpathDest(raw, '''') : null; const name = f ? f.basename.replace(/^[^\p{L}\p{N}]+/u, '''').trim() : ''''; const loc = String(p.Location || '''').trim(); if (f) return { html: name, link: f.path }; return loc ? loc.split('','')[0] : ''--'';'
    subFormula: 'const raw = String(p.Place && p.Place.path ? p.Place.path : (p.Place || '''')).replace(/^!?\[\[|\]\]$/g, '''').split(''|'')[0]; const f = raw ? app.metadataCache.getFirstLinkpathDest(raw, '''') : null; const name = f ? f.basename.replace(/^[^\p{L}\p{N}]+/u, '''').trim() : ''''; const loc = String(p.Location || '''').trim(); if (!loc) return ''''; if (!f) return loc.split('','').slice(1).join('','').trim(); const esc = name.replace(/[.*+?^${}()|[\]\\]/g, ''\\$&''); const rest = loc.replace(new RegExp(''^'' + esc + '',?\\s*'', ''i''), ''''); return rest.toLowerCase() === name.toLowerCase() ? '''' : rest;'
  - color: '#e5e7eb'
    icon: 🏷️
    label: Kind
    key: ''
    type: formula
    options: []
    formula: const a = [].concat(p.Category || []).filter(Boolean).map(String); const b = [].concat(p.Type || []).filter(Boolean).map(String); const s = [a.join(', '), b.join(', ')].filter(Boolean).join(' · '); return s || '--';
  - color: '#e5e7eb'
    icon: 🔋
    label: Energy
    key: ''
    type: formula
    options: []
    formula: 'const v = parseFloat(p.Energy_Delta); if (isNaN(v)) return ''--''; const col = v < 0 ? ''#f87171'' : v > 0 ? ''#34d399'' : ''#e5e7eb''; return { html: (v > 0 ? ''+'' : v < 0 ? ''−'' : '''') + Math.abs(v), color: col };'
    subFormula: 'const v = parseFloat(p.Energy_Delta); if (isNaN(v)) return ''''; return v <= -25 ? ''drained'' : v < 0 ? ''tiring'' : v === 0 ? ''no change'' : v < 25 ? ''good'' : ''lifted'';'
    hideEmpty: true
  - color: '#e5e7eb'
    icon: 🚦
    label: Status
    key: ''
    type: formula
    options: []
    formula: 'const s = String(p.Status || '''').trim(); if (!s || /attended/i.test(s)) return ''--''; return { html: s, color: /cancel/i.test(s) ? ''#f87171'' : ''#fbbf24'' };'
    hideEmpty: true
Strip_Emojis: true
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Cover_Alignment: Right
Inherit_Blueprint: ""
Dashboard_Prefix_Color: "#fda4af"
Dashboard_Background: ""
syl-icon: 📊
created: 2025-09-17
updated: 2025-09-17
demo: true
---

```sylvics-view
EntityDashboardHero
```
