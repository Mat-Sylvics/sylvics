---
syl-icon: 🩹
sylvics-fullscreen: true
sylvics-up: "[[1. Training]]"
ContentType: Routine
tags:
  - routine
Target_Muscle:
  - Forearms
Routine_Difficulty: Beginner
Favorite: false
Rating: 4
Exercises:
  - "[[🏋️ Finger extensor band opens]]"
  - "[[🏋️ No-hang finger curls]]"
Session_Plan: |-
  Ilse's homework, daily from 22 March: the working part of the [[🦾 Finger pulley return protocol]]. I have bolted it onto [[🔹 Ten minutes of mobility]] so that it has a habit to ride on.

  1. [[🏋️ Finger extensor band opens]]: 3 x 20, every day.
  2. Tendon glides (straight, hook, fist, flat fist): ten slow rounds, every day.
  3. [[🏋️ No-hang finger curls]] with the [[🎒 Loading pin and plates]]: 5 holds of 10 seconds, every second day, and only once she allows it.

  - **Pain:** two out of ten is allowed, three is a stop, judged during the hold and again the next morning.
  - Plates go on at the appointment and not before.
Logs:
  - date: 2025-09-12
    time: "19:30"
    text: "Did it tonight out of habit, hours after being discharged. Put the pin in the cupboard and then took it out again. The progression, for the record: range of motion only on 22 March, swelling still visible; 2 kg on the pin from 4 April; 6 kg on 25 April; 8 kg, pain-free, on 16 May; 10 kg and open-hand hangs with feet on from 27 June; 14 kg on 8 August and crimps on big holds from the Monday; discharged today. Plates went on at the appointment and not before. I broke that once, in May, and was sore for two days."
  - date: 2025-08-08
    time: "07:10"
    text: 14 kg, five holds, nothing to report. A full watering can.
  - date: 2025-06-27
    time: "18:40"
    text: 10 kg from today. Tried the open-hand hang off the door frame bar with my feet on a chair. Held my own weight with that hand for the first time since March.
  - date: 2025-05-16
    time: "18:10"
    text: 8 kg, pain-free, said so to Ilse and she wrote it down.
  - date: 2025-04-04
    time: "19:05"
    text: "First curls: 2 kg. A bag of sugar. I have deadlifted fifty times this."
  - date: 2025-03-22
    time: "09:20"
    text: First session at the kitchen table. Band opens and glides only. Pallet took the band.
cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Workout Routines/Finger rehabilitation, ten minutes Cover.png]]"
Header_Schema:
  - color: "#e5e7eb"
    icon: 🗓️
    label: Sessions
    key: ""
    type: formula
    options: []
    formula: "const me = app.metadataCache.getFirstLinkpathDest(String(p.file && p.file.name || ''), ''); if (!me) return '—'; const today = clock ? clock.moment().format('YYYY-MM-DD') : '9999-12-31'; const L = app.metadataCache.resolvedLinks || {}; const days = []; for (const f of app.vault.getMarkdownFiles()) { if (!f.path.startsWith('07 - Journal/01 Daily/')) continue; const dm = String(f.basename).match(/^(\\d{4}-\\d{2}-\\d{2})/); if (!dm || dm[1] > today) continue; const y = app.metadataCache.getFileCache(f)?.frontmatter; const js = y ? JSON.stringify(y) : ''; if ((L[f.path] && L[f.path][me.path]) || ['|', ']', '#'].some((c) => js.includes('[[' + me.basename + c))) days.push({ d: dm[1], f }); } days.sort((a, b) => a.d.localeCompare(b.d)); const bare = (s) => String(s || '').replace(/^!?\\[\\[|\\]\\]$/g, '').split('|')[0].split('#')[0].split('/').pop().replace(/\\.md$/, '').replace(/^[^\\p{L}\\p{N}]+/u, '').trim().toLowerCase(); const mine = new Set([].concat(p.Exercises || []).map((x) => bare(x && x.path ? x.path : x))); const logd = new Set([].concat(p.Logs || []).map((n) => String(n && n.date && n.date.toISODate ? n.date.toISODate() : (n && n.date) || '').slice(0, 10)).filter(Boolean)); const ev = days.filter((x) => logd.has(x.d) || [].concat((app.metadataCache.getFileCache(x.f)?.frontmatter || {}).workout_log || []).some((e) => e && mine.has(bare(e.exercise && e.exercise.path ? e.exercise.path : e.exercise)))); for (const d of logd) if (d <= today && !ev.some((x) => x.d === d)) ev.push({ d }); ev.sort((a, b) => a.d.localeCompare(b.d)); return { html: '<span style=\"display:inline-flex;align-items:baseline;gap:7px\">' + ev.length + '<span style=\"font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600\">' + (ev.length === 1 ? 'day' : 'days') + '</span></span>' };"
    subFormula: "const me = app.metadataCache.getFirstLinkpathDest(String(p.file && p.file.name || ''), ''); if (!me) return ''; const today = clock ? clock.moment().format('YYYY-MM-DD') : '9999-12-31'; const L = app.metadataCache.resolvedLinks || {}; const days = []; for (const f of app.vault.getMarkdownFiles()) { if (!f.path.startsWith('07 - Journal/01 Daily/')) continue; const dm = String(f.basename).match(/^(\\d{4}-\\d{2}-\\d{2})/); if (!dm || dm[1] > today) continue; const y = app.metadataCache.getFileCache(f)?.frontmatter; const js = y ? JSON.stringify(y) : ''; if ((L[f.path] && L[f.path][me.path]) || ['|', ']', '#'].some((c) => js.includes('[[' + me.basename + c))) days.push({ d: dm[1], f }); } days.sort((a, b) => a.d.localeCompare(b.d)); const bare = (s) => String(s || '').replace(/^!?\\[\\[|\\]\\]$/g, '').split('|')[0].split('#')[0].split('/').pop().replace(/\\.md$/, '').replace(/^[^\\p{L}\\p{N}]+/u, '').trim().toLowerCase(); const mine = new Set([].concat(p.Exercises || []).map((x) => bare(x && x.path ? x.path : x))); const logd = new Set([].concat(p.Logs || []).map((n) => String(n && n.date && n.date.toISODate ? n.date.toISODate() : (n && n.date) || '').slice(0, 10)).filter(Boolean)); const ev = days.filter((x) => logd.has(x.d) || [].concat((app.metadataCache.getFileCache(x.f)?.frontmatter || {}).workout_log || []).some((e) => e && mine.has(bare(e.exercise && e.exercise.path ? e.exercise.path : e.exercise)))); for (const d of logd) if (d <= today && !ev.some((x) => x.d === d)) ev.push({ d }); ev.sort((a, b) => a.d.localeCompare(b.d)); if (!ev.length) return days.length ? 'Mentioned, not yet logged' : 'Link it from a daily note'; const last = ev[ev.length - 1].d; const ago = clock ? clock.moment().startOf('day').diff(window.moment(last, 'YYYY-MM-DD'), 'days') : null; return 'Last on ' + window.moment(last, 'YYYY-MM-DD').format('D MMM YYYY') + (ago !== null ? ' · ' + (ago === 0 ? 'today' : ago === 1 ? 'yesterday' : ago + ' days ago') : '');"
    folder: ""
    hideZero: false
  - color: "#00C896"
    icon: 🎚️
    label: Difficulty
    key: Routine_Difficulty
    type: select
    subFormula: "const g = [].concat(p.Target_Muscle || []).filter(Boolean); return g.length ? g.join(' · ') : '';"
    subTitle: Muscles
    subFields:
      - key: Target_Muscle
        label: Muscles it works
        type: multi_select
        options:
          - Chest
          - Back
          - Shoulders
          - Biceps
          - Triceps
          - Forearms
          - Core
          - Quads
          - Hamstrings
          - Glutes
          - Calves
    options:
      - Beginner
      - Intermediate
      - Advanced
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏋️
    label: Exercises
    key: ""
    type: formula
    options: []
    formula: "const bare = (s) => String(s || '').replace(/^!?\\[\\[|\\]\\]$/g, '').split('|')[0].split('#')[0].split('/').pop().replace(/\\.md$/, '').replace(/^[^\\p{L}\\p{N}]+/u, '').trim().toLowerCase(); const ex = [].concat(p.Exercises || []).filter(Boolean); return { html: '<span style=\"display:inline-flex;align-items:baseline;gap:7px\">' + ex.length + '<span style=\"font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600\">' + (ex.length === 1 ? 'exercise' : 'exercises') + '</span></span>' };"
    subFormula: "const me = app.metadataCache.getFirstLinkpathDest(String(p.file && p.file.name || ''), ''); if (!me) return ''; const today = clock ? clock.moment().format('YYYY-MM-DD') : '9999-12-31'; const L = app.metadataCache.resolvedLinks || {}; const days = []; for (const f of app.vault.getMarkdownFiles()) { if (!f.path.startsWith('07 - Journal/01 Daily/')) continue; const dm = String(f.basename).match(/^(\\d{4}-\\d{2}-\\d{2})/); if (!dm || dm[1] > today) continue; const y = app.metadataCache.getFileCache(f)?.frontmatter; const js = y ? JSON.stringify(y) : ''; if ((L[f.path] && L[f.path][me.path]) || ['|', ']', '#'].some((c) => js.includes('[[' + me.basename + c))) days.push({ d: dm[1], f }); } days.sort((a, b) => a.d.localeCompare(b.d)); const bare = (s) => String(s || '').replace(/^!?\\[\\[|\\]\\]$/g, '').split('|')[0].split('#')[0].split('/').pop().replace(/\\.md$/, '').replace(/^[^\\p{L}\\p{N}]+/u, '').trim().toLowerCase(); const mine = new Set([].concat(p.Exercises || []).map((x) => bare(x && x.path ? x.path : x))); let n = 0; for (const x of days) { const y = app.metadataCache.getFileCache(x.f)?.frontmatter; for (const e of [].concat(y && y.workout_log || [])) if (e && mine.has(bare(e.exercise && e.exercise.path ? e.exercise.path : e.exercise))) n++; } return n ? n + (n === 1 ? ' set' : ' sets') + ' logged on its days' : (days.length ? 'No sets logged on its days' : '');"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⭐
    label: Rating
    key: ""
    type: formula
    options: []
    formula: "const r = Math.max(0, Math.min(5, Math.round(parseFloat(p.Rating) || 0))); if (!r) return 'Not rated'; return { html: '<span style=\"color:#fbbf24;letter-spacing:2px\">' + '★'.repeat(r) + '</span><span style=\"color:rgba(255,255,255,0.18);letter-spacing:2px\">' + '★'.repeat(5 - r) + '</span>' };"
    subFormula: "return (p.Favorite === true || p.Favorite === 'true') ? '<span style=\"color:#f43f5e\">♥</span> A favourite' : '♡ Mark as favourite';"
    subTitle: Rating
    subFields:
      - key: Rating
        label: Rating, 1 to 5
        type: number
      - key: Favorite
        label: A favourite
        type: toggle
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#00C896"
    icon: 🏋️
    label: EXERCISES
    key: "Exercises"
    type: ExerciseStackModule
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00C896"
    icon: 📋
    label: SESSION PLAN
    key: "Session_Plan"
    type: textarea
    autoHeight: true
    noStretch: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00C896"
    icon: 🗓️
    label: SESSIONS
    key: "Logs"
    type: routine_sessions
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#00C896"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    slimEmpty: true
    folder: ""
    options:
      - "skip=07 - Journal"
      - "skip=99 - Meta"
      - "notin=Exercises"
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
cssclasses:
  - dashboard
Dashboard_Header_Color: "#00C896"
Dashboard_Prefix: ROUTINE
Dashboard_Prefix_Color: "#6ee7b7"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
Banner: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Workout Routines/Finger rehabilitation, ten minutes Banner.png]]"
created: 2025-03-22
updated: 2025-09-12
demo: true
---

```sylvics-view
EntityDashboardHero
```
