---
Event_Summary: Forty-five minutes on a panel about exception handling, in front of about 300 of the conference's 900. One answer said badly, two said well, and three conversations worth the train.
Action_Items:
  - text: Send Clara the three-line biography she asked for in August
    completed: true
  - text: Write the panel up as issue 48 while it is still warm
    completed: true
  - text: Thank Soraya and fix a date for the feed walkthrough
    completed: true
  - text: Invoice the 250 euro honorarium
    completed: true
  - text: Watch the recording once, with a notebook, and only once
    completed: false
tags:
  - event
Type:
  - Conference
Date: 2025-10-08
Place: "[[🏢 Freight Tech Forum]]"
Location: Hall B, Freight Tech Forum, Hamburg
Contacts:
  - "[[Anouk Visser]]"
Notes: |-
  My first panel. Clara Engel, who programmes the [[🏢 Freight Tech Forum]], found me through the newsletter and put me between a terminal operator and a man who sells sensors. Four chairs, a moderator, about 300 people in Hall B, the rest of the 900 at lunch.

  **What I said badly**
  - The opening answer. I spoke too fast for the first five minutes and answered a question about *architecture* that nobody had asked. The moderator's eyebrows did the editing.
  - I said "it depends" twice in one sentence. It did depend. That is not a reason to say so twice.

  **What I said well**
  1. That **an exception is the product talking**, and a list of 214 of them before nine o'clock is the product shouting. People wrote that one down, which I could see from the stage and tried not to enjoy.
  2. The rollback story, told plainly: launched at 21:00, rolled back at 02:40, restored eight days later. No customer named, no company named. The room went quiet in the useful way.

  > [!note] For next time
  > Breathe before the first answer, not during it. The first five minutes are a warm-up the audience did not ask to attend. See [[♦️ Speaking to a room]].

  The whole trip is in [[✈️ Hamburg for the Freight Tech Forum]]. I wrote [[📝 Issue 48 - Notes from a freight conference]] at the hotel desk that night and sent it at 07:30 the next morning, which is either discipline or avoidance.

  Small vanity, recorded for honesty: I had my hair cut at [[🔧 Studio Mirela]] the day before I left, and it helped more than the slides I did not have.

  **People I met**

  - **Clara Engel**, programme lead. Shorter than her e-mails and twice as fast. Asked whether I would come back in 2026 with a talk of my own. I said *ask me in January*.
  - **Soraya Nasser** of Portside Analytics, whom I already know, but never for a whole coffee. She shares roadmaps early and expects the same. Her port-delay feed is going into the scorecards work.
  - [[Anouk Visser]], in the third row, taking no notes on purpose. Dinner afterwards, gossip handled with tongs.
  - A dispatcher from a Baltic ferry line who waited at the edge of the stage to say that his list is 400 long and nobody has ever asked him which forty matter. I gave him the newsletter address on a napkin.
  - The sensor man. Pleasant. We disagree about everything.

  The honorarium was **250 euros**, invoiced once I was home.
Related_Files:
  - "[[2025-10-08-Wednesday]]"
Status: Attended
Category:
  - Professional
Energy_Delta: -15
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
syl-icon: 🎤
created: 2025-10-08
updated: 2025-10-19
demo: true
---

```sylvics-view
EntityDashboardHero
```
