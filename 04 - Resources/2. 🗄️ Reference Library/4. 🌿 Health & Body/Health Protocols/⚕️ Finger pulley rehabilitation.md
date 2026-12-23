---
ContentType: Protocol
tags:
  - protocol
Active_Protocol: false
Exact_Time:
  - 20:30
Starting_Date: 2025-03-22
Recurrence:
  - Daily
Timing:
  - Evening
Favorite: true
Stack_Ingredients:
  - "[[💊 Creatine]]"
cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Health Protocols/Finger pulley rehabilitation Cover.png]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
Mechanism: |-
  On 15 March, the day after my birthday, something popped in my left ring finger on a small yellow crimp ([[🩹 2025-03-15 - Left ring finger A2 pulley strain]]). Six days later [[Ilse Verhoeven]] diagnosed a **mild A2 pulley strain, no rupture**, and explained it with a rubber band looped round a pencil: the pulley holds the tendon against the bone, I had overstretched the band, and bands like this heal slowly and only if they are loaded, gently, on purpose.

  That is the whole idea as I understood it. Not rest until it stops hurting, and not climbing through it, but **a small, measured load every day**, raised only when she says so. The floor decides the weight, not my bodyweight.

  This note is the programme *as I followed it*. The official phases, tests and dates are in her plan, the [[🦾 Finger pulley return protocol]]. The short film that finally made the anatomy stick is [[📱 Climbing technique|How a finger pulley works]].
Execution_Rules: |-
  The daily ten minutes, written out as [[🏋️ Finger rehabilitation, ten minutes]] and done on the living-room floor after dinner:

  1. **Warm the hand.** Tendon glides, both hands, because the right one gets jealous.
  2. **Extensor band opens**, two sets. Dull, and apparently the point.
  3. **No-hang curls** on the [[🎒 Loading pin and plates]]: open hand, stand tall, hold, put it down. Whatever weight Ilse wrote on the sheet, **and not a plate more**.
  4. Write the weight and one word in the log. She asks to see it, so there is a log.

  Rules around it:

  - **Stop at sharp.** Dull and tired are allowed. Sharp ends the session.
  - Tape for climbing days only, never as permission.
  - No crimping for the first six weeks. Slabs and open hands at Chalkline, and straps for deadlifts at Foundry so that [[Bram Keller]] could keep block two moving.
  - No pull-ups until September.
  - If I miss a day, I do not double the next one.
sylvics-up: "[[3. Health Protocols Tracker]]"
syl-icon: 🖐️
Dashboard_Header_Color: "#06b6d4"
Header_Schema:
  - color: "#06b6d4"
    icon: 🧭
    label: Use
    key: ""
    type: formula
    options: []
    formula: "const u = String(p.Protocol_Use || '').trim(); return u || 'Not set';"
    subFormula: "const fd = (x) => { if (!x) return ''; try { const m = window.moment(String(x && x.toISODate ? x.toISODate() : x).slice(0, 10), 'YYYY-MM-DD'); return m.isValid() ? m.format('D MMM YYYY') : ''; } catch (e) { return ''; } }; const u = String(p.Protocol_Use || ''); const s = fd(p.Starting_Date), e = fd(p.Ended_Date); const f = p.Favorite === true || p.Favorite === 'true'; let t; if (u === 'Finished') t = s && e ? s + ' – ' + e : (e ? 'Ended ' + e : (s ? 'From ' + s : 'Add the dates')); else if (u === 'When needed') t = s ? 'First used ' + s : 'Add when it was first used'; else t = s ? 'Since ' + s : 'Add when it started'; return t + (f ? ' <span style=\"color:#f43f5e\">♥</span>' : '');"
    subTitle: Use
    subFields:
      - key: Protocol_Use
        label: How is it used?
        type: select
        options:
          - "Ongoing"
          - "When needed"
          - "Finished"
      - key: Starting_Date
        label: Started, or first used
        type: date
      - key: Ended_Date
        label: Ended (when finished)
        type: date
      - key: Favorite
        label: A favourite
        type: toggle
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🔁
    label: Schedule
    key: Recurrence
    type: recurrence
    options: []
    formula: ""
    hideSince: true
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🕒
    label: Time
    key: Exact_Time
    type: notification_time
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🔔
    label: Reminder
    key: Active_Protocol
    type: notification_toggle
    options:
      - Protocol Alarm
    formula: ""
    subFormula: "return (p.Active_Protocol === true || p.Active_Protocol === 'true') ? 'On · logged from the alert' : 'Off · logged by hand';"
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ✅
    label: Logged
    key: ""
    type: formula
    options: []
    formula: "const me = p.file && p.file.path; const nm = p.file && p.file.name; const days = new Set(); (Array.isArray(p.Protocol_Logs) ? p.Protocol_Logs : []).forEach((l) => { if (l && l.status === 'Executed') days.add(String(l.date && l.date.toISODate ? l.date.toISODate() : l.date).slice(0, 10)); }); try { const rl = app.metadataCache.resolvedLinks || {}; for (const src in rl) { if (!rl[src][me]) continue; const f = app.vault.getAbstractFileByPath(src); const y = f && app.metadataCache.getFileCache(f)?.frontmatter; if (!y || !y.Protocols_Completed) continue; if (![].concat(y.Protocols_Completed).map(String).some((x) => x.includes(nm))) continue; const m = String(f.basename).match(/^(\\d{4}-\\d{2}-\\d{2})/); if (m) days.add(m[1]); } } catch (e) {} const n = days.size; if (!n) return 'Not yet'; return { html: '<span style=\"display:inline-flex;align-items:baseline;gap:7px\">' + n + '<span style=\"font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600\">' + (n === 1 ? 'day' : 'days') + '</span></span>' };"
    subFormula: "const fd = (x) => { if (!x) return ''; try { const m = window.moment(String(x && x.toISODate ? x.toISODate() : x).slice(0, 10), 'YYYY-MM-DD'); return m.isValid() ? m.format('D MMM YYYY') : ''; } catch (e) { return ''; } }; const me = p.file && p.file.path; const nm = p.file && p.file.name; const days = new Set(); (Array.isArray(p.Protocol_Logs) ? p.Protocol_Logs : []).forEach((l) => { if (l && l.status === 'Executed') days.add(String(l.date && l.date.toISODate ? l.date.toISODate() : l.date).slice(0, 10)); }); try { const rl = app.metadataCache.resolvedLinks || {}; for (const src in rl) { if (!rl[src][me]) continue; const f = app.vault.getAbstractFileByPath(src); const y = f && app.metadataCache.getFileCache(f)?.frontmatter; if (!y || !y.Protocols_Completed) continue; if (![].concat(y.Protocols_Completed).map(String).some((x) => x.includes(nm))) continue; const m = String(f.basename).match(/^(\\d{4}-\\d{2}-\\d{2})/); if (m) days.add(m[1]); } } catch (e) {} const last = [...days].sort().pop(); return last ? 'In the journal · last on ' + fd(last) : 'Nothing logged yet';"
    folder: ""
    hideZero: false
Dashboard_Layout:
  - color: "#06b6d4"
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
  - color: "#06b6d4"
    icon: 💊
    label: SUPPLEMENT STACK
    key: Stack_Ingredients
    type: link_list
    folder: 04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Supplements
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 🧬
    label: WHY IT WORKS
    key: Mechanism
    type: textarea
    noStretch: true
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 📜
    label: RULES
    key: Execution_Rules
    type: textarea
    noStretch: true
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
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
  - color: "#06b6d4"
    icon: 🟩
    label: ADHERENCE
    key: ""
    type: heatmap
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 📈
    label: RESULTS
    key: Protocol_ROI
    type: textarea
    noStretch: true
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: ✅
    label: DAYS DONE
    key: ""
    type: custom_dataview
    folder: "00. The Daily Loop Masterpage"
    options:
      - "TABLE WITHOUT ID link(file.path, substring(\"MonTueWedThuFriSatSun\", (number(dateformat(file.day, \"c\")) - 1) * 3, number(dateformat(file.day, \"c\")) * 3) + \" \" + dateformat(file.day, \"d\") + \" \" + substring(\"JanFebMarAprMayJunJulAugSepOctNovDec\", (number(dateformat(file.day, \"M\")) - 1) * 3, number(dateformat(file.day, \"M\")) * 3) + \" \" + dateformat(file.day, \"yyyy\")) AS \"Day\", Sleep_Quality AS \"Sleep quality\", Energy AS \"Energy\" FROM \"07 - Journal/01 Daily\" WHERE contains(string(Protocols_Completed), this.file.name) SORT file.name DESC LIMIT 20"
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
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
  - color: "#06b6d4"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options:
      - "notvia=Protocols_Completed"
      - "empty=No other journal entry writes about it."
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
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
  - color: "#06b6d4"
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
Inherit_Blueprint: ""
Immersive_Header: Standard
Centered_Title: true
Protocol_ROI: |-
  **From 2 kg to 14 kg on the pin in five months**, and from a finger I was afraid to shake hands with to one that held on real rock at Sarn Ridge eight days after discharge.

  The numbers I trust:

  - **151 days** with the routine done, 22 March to 12 September.
  - Physio every two to three weeks, 55 euros a visit.
  - Zero setbacks that cost more than two days.

  What it changed beyond the finger: six months of slabs taught me footwork I had been avoiding since 2022, and the injury is the reason [[🧭 Rest]] is on my list of values at all. I would still rather not have learned either lesson this way.

  > [!note] A personal record
  > One mild strain, one physiotherapist, one patient who mostly did her homework. Not a programme for anybody else's hand.

  **Phase by phase**

  - **12 September:** Discharged. Loading pin, half crimp on the edge, a hang. Ilse closed the folder. 151 days done out of 175.
  - **11 August:** Crimping allowed again on big holds. The way back up is its own note: [[⚕️ Return to crimping]].
  - **18 July:** Physio. Told that big-hold crimps could start in August. I did not start in July.
  - **16 May:** 8 kg, pain-free. Ilse pressed each pulley with her thumb and called the finger dull, which is her highest praise.
  - **4 April:** Swelling down. First no-hang curls: 2 kg on the pin, which felt like lifting a kettle.
  - **22 March:** Day one. Glides and band opens only. Bought finger tape and felt very sorry for myself.

  *Filed alongside:* [[📂 First outdoor climbing weekend at Sarn Ridge]].
Protocol_Logs:
  - date: 2025-09-11
    time: 20:30
    status: Executed
    snoozes: 0
  - date: 2025-09-10
    time: 20:45
    status: Executed
    snoozes: 1
  - date: 2025-09-09
    time: 20:30
    status: Executed
    snoozes: 0
  - date: 2025-09-07
    time: 20:30
    status: Skip
    snoozes: 0
Dashboard_Prefix: HEALTH PROTOCOL
Dashboard_Prefix_Color: "#67e8f9"
created: 2025-03-22
updated: 2025-09-12
demo: true
Protocol_Use: "Finished"
Ended_Date: 2025-09-12
---

```sylvics-view
EntityDashboardHero
```
