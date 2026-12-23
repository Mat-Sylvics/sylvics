---
Protocol_Logs:
  - date: 2025-04-30
    time: "07:30"
    status: Executed
    snoozes: 0
  - date: 2025-04-29
    time: "07:35"
    status: Executed
    snoozes: 0
  - date: 2025-04-28
    time: "07:30"
    status: Skip
    snoozes: 0
  - date: 2025-10-01
    time: "07:30"
    status: Executed
    snoozes: 0
Notifications_Enabled: true
Recurrence:
  - Daily
ContentType: Supplement
tags:
  - supplement
Dosage: 1 capsule (25 µg), October to April
Inventory_Count: 118
Price: 6.9
Favorite: false
cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Supplements/Vitamin D Cover.png]]"
cssclasses:
  - dashboard
sylvics-fullscreen: true
syl-icon: 🌥️
Synergies: |-
  The winter one. It runs from **1 October to the end of April** and then the tub goes to the back of the cupboard until the clocks are about to change again.

  How it started: the [[🩸 2023-09-12 - Annual blood panel|September 2023 panel]] put vitamin D on the low side, [[Miriam Weiss]] suggested a daily capsule through the dark months, and I began on 1 October 2023. Ten weeks later the [[🩸 2023-12-12 - Vitamin D recheck]] had it back in range.

  It has held since:

  - February 2024: in range.
  - [[🩸 2025-02-20 - Annual blood panel|February 2025]]: in range, and the only line on that sheet I felt smug about.

  I take it with breakfast, because breakfast is the one meal that happens every day whatever else the day is doing.
Contraindications: |-
  This is the supplement that replaced a whole shelf. When the 2023 panel showed the single thing I lacked, I stopped the [[💊 Multivitamin]] the same week: one capsule for one measured gap seemed more honest than a tablet for everything.

  I buy it at [[🏥 Fennick Pharmacy]], where the pharmacist asked what dose the doctor had named before she would hand it over. I liked that.

  - I do not take it in summer. Port Vellan has enough daylight from May, and I am outside before screens most mornings.
  - I have never raised the dose myself. If a panel says it is low again, that is a conversation, not a decision in an aisle.

  *A record of what I take and why. Not advice.*
Is_Post_Workout: false
sylvics-up: "[[3. Health Protocols Tracker]]"
Exact_Time:
  - "07:30"
Header_Schema:
- color: '#06b6d4'
  icon: 💊
  label: Dosage
  key: ''
  type: formula
  options: []
  formula: const s = String(p.Dosage || '').trim(); let a = s, r = ''; const m = s.match(/^(\d+(?:[.,]\d+)?\s*[^\s,(]+)\s*(.*)$/); if (m) { a = m[1]; r = m[2]; } else { const i = s.search(/[(,]/); if (i > 0) { a = s.slice(0, i).trim(); r = s.slice(i); } } r = r.replace(/[()]/g, '').replace(/^[\s,;:-]+/, '').replace(/\s+,/g, ',').trim(); return a || 'Not set';
  subFormula: 'const s = String(p.Dosage || '''').trim(); let a = s, r = ''''; const m = s.match(/^(\d+(?:[.,]\d+)?\s*[^\s,(]+)\s*(.*)$/); if (m) { a = m[1]; r = m[2]; } else { const i = s.search(/[(,]/); if (i > 0) { a = s.slice(0, i).trim(); r = s.slice(i); } } r = r.replace(/[()]/g, '''').replace(/^[\s,;:-]+/, '''').replace(/\s+,/g, '','').trim(); const f = p.Favorite === true || p.Favorite === ''true''; return (r ? r.charAt(0).toUpperCase() + r.slice(1) : ''No details'') + (f ? '' <span style="color:#f43f5e">♥</span>'' : '''');'
  subTitle: Dosage
  subFields:
  - key: Dosage
    label: What one dose is
    type: text
  - key: Favorite
    label: A favourite
    type: toggle
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🔁
  label: Schedule
  key: Recurrence
  type: recurrence
  options: []
  formula: ''
  subFormula: 'const u = String(p.Supplement_Use || ''In use''); const tr = p.Is_Post_Workout === true || p.Is_Post_Workout === ''true''; return u + '' · '' + (tr ? ''after training'' : ''not tied to training'');'
  subTitle: Use and timing
  subFields:
  - key: Supplement_Use
    label: How is it used?
    type: select
    options:
    - In use
    - When needed
    - Stopped
  - key: Is_Post_Workout
    label: Taken after training
    type: toggle
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🕒
  label: Time
  key: Exact_Time
  type: notification_time
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🔔
  label: Reminder
  key: Notifications_Enabled
  type: notification_toggle
  options:
  - Supplement Alarm
  formula: ''
  subFormula: 'return (p.Notifications_Enabled === true || p.Notifications_Enabled === ''true'') ? ''On · logged from the alert'' : ''Off · logged by hand'';'
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 📦
  label: Stock
  key: ''
  type: formula
  options: []
  formula: 'const dm = String(p.Dosage || '''').trim().match(/^(\d+(?:\.\d+)?)\s*([^\s,()]+)?/); const pd = dm ? (parseFloat(dm[1]) || 1) : 1; const uw = dm && dm[2] ? dm[2] : ''dose''; const plural = (w, x) => /^(g|mg|µg|mcg|kg|ml|l|oz|iu)$/i.test(w) ? w : (x === 1 ? w.replace(/s$/, '''') : (/s$/.test(w) ? w : w + ''s'')); const su = String(p.Stock_Unit || '''').trim(); const n = parseFloat(p.Inventory_Count); if (isNaN(n)) return ''Not counted''; const k = Math.round(n * 10) / 10; return { html: ''<span style="display:inline-flex;align-items:baseline;gap:7px">'' + k + ''<span style="font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600">'' + plural(su || uw, k) + '' left</span></span>'' };'
  subFormula: 'const dm = String(p.Dosage || '''').trim().match(/^(\d+(?:\.\d+)?)\s*([^\s,()]+)?/); const pd = dm ? (parseFloat(dm[1]) || 1) : 1; const uw = dm && dm[2] ? dm[2] : ''dose''; const plural = (w, x) => /^(g|mg|µg|mcg|kg|ml|l|oz|iu)$/i.test(w) ? w : (x === 1 ? w.replace(/s$/, '''') : (/s$/.test(w) ? w : w + ''s'')); const su = String(p.Stock_Unit || '''').trim(); const use = String(p.Supplement_Use || ''In use''); const n = parseFloat(p.Inventory_Count) || 0; if (use === ''Stopped'') return ''Not taken any more''; if (su) return n <= 1 ? (n <= 0 ? ''None left'' : ''The last one: time to buy'') : ''Counted in '' + plural(su, 2); if (n <= 0) return ''None left''; const DAYS = [''Monday'',''Tuesday'',''Wednesday'',''Thursday'',''Friday'',''Saturday'',''Sunday'']; const t = Array.isArray(p.Exact_Time) ? Math.max(1, p.Exact_Time.length) : 1; const rec = Array.isArray(p.Recurrence) ? p.Recurrence.map(String) : [String(p.Recurrence || ''Daily'')]; let w = 7; if (rec.length && /^\d/.test(rec[0])) { const k = parseFloat(rec[0]) || 1; const u = String(rec[1] || ''Days''); w = u === ''Weeks'' ? 1 / k : u === ''Months'' ? 7 / (30.4 * k) : u === ''Quarters'' ? 7 / (91 * k) : u === ''Years'' ? 7 / (365 * k) : 7 / k; } else { const n2 = rec.filter((d) => DAYS.includes(d)).length; if (n2) w = n2; } const per = t * w / 7; const d = (n / pd) / per; let span; if (d < 1) span = ''less than a day''; else if (d < 14) { const k = Math.round(d); span = ''about '' + k + (k === 1 ? '' day'' : '' days''); } else if (d < 70) span = ''about '' + Math.round(d / 7) + '' weeks''; else { const k = Math.round(d / 30.4); span = ''about '' + k + (k === 1 ? '' month'' : '' months''); } if (use === ''When needed'') return ''Enough for '' + span + '' of use''; let end = ''''; try { if (d >= 1) end = '' · runs out around '' + clock.moment().add(Math.floor(d), ''days'').format(d < 70 ? ''D MMM'' : ''MMM YYYY''); } catch (e) {} return span.charAt(0).toUpperCase() + span.slice(1) + end;'
  subTitle: Stock
  subFields:
  - key: Inventory_Count
    label: How much is left
    type: number
  - key: Stock_Unit
    label: Counted in (leave empty for the unit of a dose; bag, tub…)
    type: text
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 💰
  label: Cost
  key: ''
  type: formula
  options: []
  formula: 'const v = parseFloat(p.Price); let c = ''''; try { const fs = dv && dv.page(''03 - Areas/4. 💰 Finances/3. Wealth Management/7. Finance Settings.md''); if (fs && fs.Currency) c = String(fs.Currency); } catch (e) {} if (isNaN(v)) return ''Not priced''; return { html: ''<span style="display:inline-flex;align-items:baseline;gap:7px">'' + c + v.toFixed(2) + ''<span style="font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600">'' + ''a pack</span></span>'' };'
  subFormula: 'const dm = String(p.Dosage || '''').trim().match(/^(\d+(?:\.\d+)?)\s*([^\s,()]+)?/); const pd = dm ? (parseFloat(dm[1]) || 1) : 1; const uw = dm && dm[2] ? dm[2] : ''dose''; const uo = (x) => /^(g|mg|µg|mcg|kg|ml|l|oz|iu)$/i.test(uw) ? uw : (x === 1 ? uw.replace(/s$/, '''') : (/s$/.test(uw) ? uw : uw + ''s'')); const v = parseFloat(p.Price), k = parseFloat(p.Pack_Size); let c = ''''; try { const fs = dv && dv.page(''03 - Areas/4. 💰 Finances/3. Wealth Management/7. Finance Settings.md''); if (fs && fs.Currency) c = String(fs.Currency); } catch (e) {} if (isNaN(v)) return ''Add the price of a pack''; return k > 0 ? c + (v * pd / k).toFixed(2) + '' a dose · '' + k + '' '' + uo(k) + '' a pack'' : ''Add how much a pack holds'';'
  subTitle: Cost
  subFields:
  - key: Price
    label: Price of one pack
    type: number
  - key: Pack_Size
    label: How much a pack holds (in the unit of a dose)
    type: number
  folder: ''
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
    icon: 📦
    label: STOCK
    key: ""
    type: Supplement Inventory
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: 📝
    label: NOTES
    key: Synergies
    type: textarea
    noStretch: true
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 66%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: ⚠️
    label: CAUTIONS
    key: Contraindications
    type: textarea
    noStretch: true
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 33%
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
    label: INTAKE
    key: ""
    type: heatmap
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#06b6d4"
    icon: ✅
    label: DAYS TAKEN
    key: ""
    type: custom_dataview
    folder: "00. The Daily Loop Masterpage"
    options:
      - "TABLE WITHOUT ID link(file.path, substring(\"MonTueWedThuFriSatSun\", (number(dateformat(file.day, \"c\")) - 1) * 3, number(dateformat(file.day, \"c\")) * 3) + \" \" + dateformat(file.day, \"d\") + \" \" + substring(\"JanFebMarAprMayJunJulAugSepOctNovDec\", (number(dateformat(file.day, \"M\")) - 1) * 3, number(dateformat(file.day, \"M\")) * 3) + \" \" + dateformat(file.day, \"yyyy\")) AS \"Day\", Sleep_Quality AS \"Sleep quality\", Energy AS \"Energy\" FROM \"07 - Journal/01 Daily\" WHERE contains(string(Protocols_Completed), this.file.name) SORT file.name DESC LIMIT 20"
    options2: []
    width: 100%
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
    icon: 🧪
    label: PROTOCOLS
    key: ""
    type: Supplement Protocols
    folder: ""
    options: []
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
    options:
      - "skip=07 - Journal"
      - "skip=99 - Meta"
      - "notvia=Stack_Ingredients"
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
Dashboard_Header_Color: "#06b6d4"
Dashboard_Prefix: SUPPLEMENT
Dashboard_Prefix_Color: "#67e8f9"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2025-01-04
updated: 2025-10-01
demo: true
Supplement_Use: "In use"
Store: "[[🏥 Fennick Pharmacy]]"
---

```sylvics-view
EntityDashboardHero | { file: dv.current() }
```
