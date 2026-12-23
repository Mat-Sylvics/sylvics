---
Event_Summary: "Last taught evening of the autumn module: five project presentations of ten minutes each, mine on the port delay data. Ezra brought pastries."
Action_Items:
  - text: Rehearse once aloud with a timer, standing up
    completed: true
  - text: Put the wrong model in the slides on purpose
    completed: true
  - text: "Thank Hana properly: noodles are owed"
    completed: true
  - text: Say yes to Hale's guest session in writing, with a month
    completed: false
  - text: Sit the final on 9 December
    completed: true
tags:
  - event
Type:
  - Class
Date: 2025-12-02
Place: "[[☕ Room 2.14 at Vellan Open College]]"
Location: Room 2.14, Vellan Open College, University Quarter
Contacts:
  - "[[Hale Winter]]"
  - "[[Adaeze Nwosu]]"
  - "[[Rasmus Kjær]]"
Notes: |-
  The last Tuesday in [[☕ Room 2.14 at Vellan Open College]]. No lecture: five projects, ten minutes each, and questions from people who have sat beside you since January. More frightening than Hamburg, where nobody knew me.

  **Mine:** [[📌 Statistics II - Project - What predicts vessel delay at Greywater]]. Open port data, one regression, and the confession in the middle of it. I showed the first model, the one with the confounded variable, and then the slide that says *Hana found this on 18 November, before the lecturer did*. Showing the wrong version first was the best decision in the talk. The room leaned in at exactly that slide.

  - Ten minutes took eleven. Nobody timed me except me.
  - I said "we cannot tell from this data" three times, and each time it was the correct sentence.
  - [[Hale Winter]] asked one question, a smaller one inside my bigger one, as usual. Then he asked whether I would **give a guest session** to next year's class. I said yes before deciding to.

  **The one everyone will remember:** [[Adaeze Nwosu]] on ward falls. She put up the hospital's dashboard, green all over, and then the same numbers by ward and by night shift. Nobody spoke for a while.

  > [!note] A wish, noted without a plan
  > I liked standing at the front. Not the being looked at. The moment a room understands something it did not understand four minutes ago. I would like to teach, one day, in some small way.

  The module is in [[00. Statistics for Product Decisions II Hub]]. The exam is next Tuesday, and I am less afraid of it than I was of this.

  **People I met**

  Not new people, but I want them written down before the class dissolves.

  - **Ezra Goldfarb**, 68, retired engineer, the class conscience. Brought pastries from a bakery near his flat, as he did in June, and asked each of us the question we had hoped to avoid. Mine was: *would the harbour master agree with you?*
  - **Petra Novak**, the teaching assistant, who marked everything and whose comment on assignment 2 is why regression finally made sense.
  - [[Rasmus Kjær]], whose project had the best mathematics and the fewest words. I told him which three words to add.
  - Adaeze, who is the reason I know what a polar-area diagram is.
  - Lorenzo Bassi was missed. He dropped the autumn module and took his datasets with him.
Related_Files:
  - "[[2025-12-02-Tuesday]]"
Status: Attended
Category:
  - Personal
  - Professional
Energy_Delta: 30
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
syl-icon: 🎓
created: 2025-12-02
updated: 2025-12-10
demo: true
---

```sylvics-view
EntityDashboardHero
```
