---
Event_Summary: The practice won second prize in the Brannock library competition, and there were drinks among the models. Jonas's night, on the day my finger was discharged.
Action_Items:
  - text: Leave work on time for once and be there by six
    completed: true
  - text: Ask to see the model properly, and listen
    completed: true
  - text: Take him to see the real building in Brannock when we visit Ines
    completed: false
  - text: Frame the section drawing for his birthday? Ask the studio for a print
    completed: false
tags:
  - event
Type:
  - Party
Date: 2025-09-12
Place: "[[🏢 Atelier Morrow & Vance]]"
Location: The studio of Atelier Morrow & Vance, Port Vellan
Contacts:
  - "[[Jonas Reuter]]"
  - "[[Theo Lindqvist]]"
Notes: |-
  The result came at four in the afternoon: **second prize** for the [[🏛️ Brannock Old Library]] entry. By six the drawing boards at [[🏢 Atelier Morrow & Vance]] had bottles on them and somebody had put a paper crown on the 1:200 model.

  This was [[Jonas Reuter]]'s summer. June and July at the studio until ten, tracing paper on our kitchen table at weekends, a timber roof he redrew, by my count, nine times. Second does not build the library. He knows that, said it once, quietly, on the tram, and then let himself be pleased for the rest of the evening. I have rarely seen him let himself.

  - He walked me round the model with a pencil as a pointer. I finally understood the reading room: the old walls kept, the new roof *resting* on them without touching. I had seen it flat for three months and it meant nothing until it stood up.
  - [[Theo Lindqvist]] came straight from site in his boots and argued, happily, that the span was optimistic. Jonas said that is what engineers are for.
  - I had my own news, the finger discharged that morning after six months, and I kept it to one sentence. **Both of us had a good day on the same day.** That does not happen often enough to waste on talking about mine.

  Home after midnight. He forgot his bike lights, so we walked the bike.

  **People I met**

  - **The two partners**, whom I had met only at Christmas parties. One of them told me Jonas's section drawing was what the jury mentioned. I repeated this to him at home, twice.
  - **The model-maker**, who works nights before every deadline and had cut the roof four times as the design moved. She was the calmest person in the room.
  - Half the studio, fourteen people in all, most of whom I know by their handwriting on the drawings that come home.
  - Theo, obviously, who is not new but should be listed wherever there is free wine.
Related_Files:
  - "[[2025-09-12-Friday]]"
Status: Attended
Category:
  - Social
  - Family
Energy_Delta: 40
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
syl-icon: 🏆
created: 2025-09-12
updated: 2025-09-14
demo: true
---

```sylvics-view
EntityDashboardHero
```
