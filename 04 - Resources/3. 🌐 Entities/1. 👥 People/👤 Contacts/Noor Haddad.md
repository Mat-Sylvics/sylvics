---
tags:
  - contact
Last Contacted: 2025-12-18
Last Update:
Relationship: Friend
VIP: false
Location: "Copenhagen since 12 October (before that: Lantern Row)"
Birthday: 1991-01-19
Industry: Media & Entertainment
sylvics-up: "[[1. Personal CRM]]"
sylvics-fullscreen: true
crm_how_we_met: First week of university, 2009. A seminar we both hated. We left it together and were friends by the bottom of the stairs.
crm_what_they_do: Book editor, non-fiction. Since October at a publishing house in Copenhagen. Edits her friends for free.
crm_key_interests: Sentences. Second-hand bookshops. Long breakfasts. Being late.
crm_personal_notes: "Three comments on every draft, never more: one cut, one question, one line she liked. Late to everything except deadlines. Read all four manifestos for my four notes systems and laughed at each one."
crm_life_details: Lives with Kwame Mensah, a sound engineer, part of the furniture since 2020. They moved together. Her mother is in Port Vellan and sees more of me now than of her.
crm_ideas: A good pencil sharpener, the desk kind. Anything in print from Folio Books, posted, because parcels from home matter more than the contents.
crm_skills: Finds the sentence that should be first. Knows when a book is 20,000 words too long. Can say no in one line and stay liked.
crm_introductions: Linnea, who is thinking about a book. And Desmond at The Product Ledger, who edits the way she does.
crm_resources: Her spare room in Copenhagen. Sixteen years of knowing what I mean.
crm_small_details: Marks drafts in green, never red. Orders for the table without asking. Says right, then when a conversation is over.
crm_likes_dislikes: "Likes: a short paragraph, rye bread, trains. Dislikes: the word impactful, voice notes over two minutes, surprises."
crm_quotes: "When I asked for a fourth comment: the fourth is the one you would use to ignore the other three."
crm_topics_to_avoid: Whether the move is permanent. She does not know yet and does not want to be asked by people who hope it is not.
crm_known_stressors: A new language at work. Being the person who left.
crm_boundaries: Drafts by Tuesday evening or she will not read them. She does not edit on Saturdays.
crm_next_action: '**Book the February trains** for [[🗓️ Visit Noor in Copenhagen]]. Dates are pencilled, nothing is paid for, and she has asked twice.'
Header_Schema:
  - color: '#FF6B8A'
    icon: 🏅
    label: Tier
    key: Tier
    type: select
    options:
      - ⚪ None
      - 🔥 A-Tier (Inner Circle)
      - ⭐ B-Tier (Close)
      - 🤝 C-Tier (Regular)
      - 🧊 D-Tier (Dormant)
    formula: ''
    folder: ''
    hideZero: false
    subFormula: "if (p.in_memoriam === true) return ''; const c = { 'A-Tier': 15, 'B-Tier': 45, 'C-Tier': 90, 'D-Tier': 180 }; try { const crm = app.metadataCache.getFirstLinkpathDest('1. Personal CRM', ''); const fm = crm ? (app.metadataCache.getFileCache(crm) || {}).frontmatter : null; if (fm && fm.decayConfig) Object.assign(c, fm.decayConfig); } catch (e) {} const k = Object.keys(c).find((x) => String(p.Tier || '').includes(x)); const own = Number(p.Contact_Every) > 0; const n = own ? Number(p.Contact_Every) : (k ? Number(c[k]) : 0); const fixed = p['Next Follow Up'] ? ' · next set by hand' : ''; return n ? 'In touch every ' + n + ' days' + (own ? '' : ' (circle default)') + fixed : 'Set how often to keep in touch';"
    subTitle: Keep in touch
    subFields:
      - key: Contact_Every
        label: Every how many days (leave empty for the circle's default)
        type: number
      - key: Next Follow Up
        label: Or a set date for the next follow-up (optional)
        type: date
  - color: '#e5e7eb'
    icon: 🤝
    label: Relationship
    key: Relationship
    type: select
    options:
      - ⚪ None
      - Friend
      - Family
      - Professional
      - Acquaintance
    formula: ''
    folder: ''
    hideZero: false
  - color: '#e5e7eb'
    icon: 💼
    label: Industry
    key: Industry
    type: select
    options:
      - Technology
      - Finance
      - Healthcare
      - Real Estate
      - Law
      - Education
      - Media & Entertainment
      - Art & Design
      - Marketing
      - E-Commerce
      - Consulting
      - Non-Profit
      - Government
      - Manufacturing
    formula: ''
    folder: ''
    hideZero: false
  - color: '#e5e7eb'
    icon: 📍
    label: Location
    key: Location
    type: text
    options: []
    formula: ''
    folder: ''
    hideZero: false
    hideEmpty: true
  - color: '#e5e7eb'
    icon: 📅
    label: Last Contact
    key: Last Contacted
    type: timeline
    options: []
    formula: ''
    folder: ''
    hideZero: false
  - color: '#e5e7eb'
    icon: 🎂
    label: Birthday
    key: Birthday
    type: date
    options: []
    formula: ''
    folder: ''
    hideZero: false
  - color: '#e5e7eb'
    icon: 👑
    label: VIP
    key: ''
    type: formula
    options: []
    formula: 'const v = p.VIP; return (v === true || String(v).toLowerCase() === ''true'') ? { html: ''VIP'', color: ''#fbbf24'' } : ''--'';'
    folder: ''
    hideZero: false
    hideEmpty: true
Dashboard_Layout:
  - color: '#FF6B8A'
    icon: 📋
    label: Overview
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: ⏰
    label: KEEP IN TOUCH
    key: ''
    type: custom_dataview
    folder: "1. Personal CRM"
    options:
      - 'dv.pages; /*guard*/ try { const m = window.moment; const esc = (s) => String(s).replace(/&/g, ''&amp;'').replace(/</g, ''&lt;'').replace(/>/g, ''&gt;''); let now = m(); try { const host = Object.values(app.plugins.plugins).find((x) => x && x.exampleMode); const em = host ? host.exampleMode : null; if (em && em.isOn() && em.anchor()) now = m(em.anchor()); } catch (e) {} const today = now.startOf(''day''); const day = (v) => { if (!v) return null; const d = m(String(v).split(''T'')[0], [''YYYY-MM-DD'', ''DD-MM-YYYY'', ''MM-DD'']); return d.isValid() ? d.startOf(''day'') : null; }; const plural = (n, w) => n + '' '' + w + (n === 1 ? '''' : ''s''); const cadence = { ''A-Tier'': 15, ''B-Tier'': 45, ''C-Tier'': 90, ''D-Tier'': 180 }; try { const crm = app.metadataCache.getFirstLinkpathDest(''1. Personal CRM'', ''''); const fm = crm ? (app.metadataCache.getFileCache(crm) || {}).frontmatter : null; if (fm && fm.decayConfig) Object.assign(cadence, fm.decayConfig); } catch (e) {} if (window.PersonalCRMDecayConfig) Object.assign(cadence, window.PersonalCRMDecayConfig); const tier = String(p[''Tier''] || ''''); const tierKey = Object.keys(cadence).find((k) => tier.includes(k)); const every = Number(p.Contact_Every) > 0 ? Number(p.Contact_Every) : (tierKey ? Number(cadence[tierKey]) : 0); const last = day(p[''Last Contacted''] || p[''Last Update'']); const manual = day(p[''Next Follow Up'']); const next = manual || (last && every ? last.clone().add(every, ''days'') : null); const grey = ''rgba(255,255,255,0.45)''; let big = ''No date yet'', sub = ''Set a tier and a last contact date'', color = grey, share = 0; if (next) { const d = next.diff(today, ''days''); if (d < 0) { big = ''Overdue by '' + plural(-d, ''day''); color = ''#ef4444''; } else if (d === 0) { big = ''Today''; color = ''#ef4444''; } else if (d === 1) { big = ''Tomorrow''; color = ''#f59e0b''; } else { big = ''In '' + d + '' days''; color = d <= 7 ? ''#f59e0b'' : ''#10b981''; } sub = next.format(''D MMMM YYYY'') + (manual ? '' · date set by hand'' : '' · every '' + every + '' days''); if (last && next.isAfter(last)) share = Math.max(0, Math.min(1, today.diff(last, ''days'') / next.diff(last, ''days''))); else if (d <= 0) share = 1; } let bBig = ''Not set'', bSub = ''Add the birthday in the header''; const born = day(p[''Birthday'']); if (born) { const nb = born.clone().year(today.year()); if (nb.isBefore(today)) nb.add(1, ''year''); const d = nb.diff(today, ''days''); const age = born.year() > 1900 && born.year() < today.year() ? nb.year() - born.year() : 0; bBig = born.format(''D MMMM''); bSub = (age ? ''Turns '' + age + '' '' : '''') + (d === 0 ? ''today'' : d === 1 ? ''tomorrow'' : ''in '' + d + '' days''); bSub = bSub.charAt(0).toUpperCase() + bSub.slice(1); } const name = p.file.name; const has = (v) => String(v || '''').includes(name); const count = (src, test) => { try { return dv.pages(src).where(test).length; } catch (e) { return 0; } }; const days = count(''"07 - Journal/01 Daily"'', (x) => has(x.contacts)); const work = count(''"03 - Areas/3. 💼 Business & Career/1. Work"'', (x) => has(x.Linked_Client)); const events = count(''"03 - Areas/2. 🤝 Relationships & Social"'', (x) => has(x.Contacts) || has(x.Confirmed_Guests)); const facts = []; if (p[''Location'']) facts.push(''📍 '' + esc(p[''Location''])); if (days) facts.push(plural(days, ''journal day'')); if (work) facts.push(work === 1 ? ''1 meeting or call'' : work + '' meetings and calls''); if (events) facts.push(plural(events, ''shared event'')); const tile = (label, value, note, c, bar) => ''<div style="flex:1 1 180px;min-width:0;background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.08);border-radius:12px;padding:14px 16px;">'' + ''<div style="font-size:0.7em;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:rgba(255,255,255,0.5);">'' + label + ''</div>'' + ''<div style="font-size:1.35em;font-weight:900;color:'' + c + '';margin-top:6px;">'' + value + ''</div>'' + ''<div style="font-size:0.8em;color:rgba(255,255,255,0.55);margin-top:4px;">'' + note + ''</div>'' + (bar === null ? '''' : ''<div style="height:5px;background:rgba(255,255,255,0.1);border-radius:3px;overflow:hidden;margin-top:10px;"><div style="height:100%;width:'' + Math.round(bar * 100) + ''%;background:'' + c + '';"></div></div>'') + ''</div>''; container.innerHTML = ''<div style="display:flex;flex-wrap:wrap;gap:12px;">'' + tile(''Next follow-up'', big, sub, color, share) + tile(''Birthday'', bBig, bSub, ''#e5e7eb'', null) + ''</div><div style="margin-top:12px;font-size:0.8em;color:rgba(255,255,255,0.55);line-height:1.6;">'' + facts.join('' &nbsp;·&nbsp; '') + ''</div>''; } catch (e) { console.error(''Sylvics script'', e); container.innerHTML = ''<div style="color: rgba(255,255,255,0.4); font-style: italic; font-size: 0.9em; padding: 10px 0;">Nothing to show yet.</div>''; }'
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: ➡️
    label: NEXT STEP
    key: crm_next_action
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
    fit: true
  - color: '#FF6B8A'
    icon: 📝
    label: THE STORY SO FAR
    key: crm_scratchpad
    type: textarea
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    autoHeight: true
    plainFrame: true
  - color: '#FF6B8A'
    icon: 🧠
    label: WHO THEY ARE
    key: ''
    type: contact_quick_context
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 📌
    label: THINGS TO REMEMBER
    key: ''
    type: contact_memory_hooks
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 🚧
    label: SENSITIVITIES
    key: ''
    type: contact_sensitivities
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 🎁
    label: GIFTS AND HELP
    key: ''
    type: contact_values_gifts
    folder: ''
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 🗓️
    label: Log
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 💬
    label: INTERACTIONS
    key: ''
    type: interaction_timeline
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 🎉
    label: SHARED EVENTS
    key: ''
    type: joint_events
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: '#FF6B8A'
    icon: ☕
    label: MEETINGS AND CALLS
    key: ''
    type: custom_dataview
    folder: 2. Meetings & Calls
    options:
      - 'dv.pages; /*syl-table*/ const m = window.moment; const esc = (s) => String(s ?? '''').replace(/&/g, ''&amp;'').replace(/</g, ''&lt;''); const iso = (v) => !v ? '''' : (v.toISODate ? v.toISODate() : String(v).slice(0, 10)); const name = p.file.name; const has = (v) => String(v ?? '''').includes(name); const strip = (s) => String(s ?? '''').replace(/^[^\p{L}\p{N}]+/u, '''').trim(); let rows = []; try { rows = dv.pages(''"03 - Areas/3. 💼 Business & Career/1. Work"'').where((x) => has(x.Linked_Client) && !/Masterpage|Template/.test(x.file.name)).array(); } catch (e) { rows = []; } rows.sort((a, b) => iso(b[''Date'']).localeCompare(iso(a[''Date'']))); rows = rows.slice(0, 20); if (!rows.length) return; const th = ''font-size:0.68em;letter-spacing:1.5px;text-transform:uppercase;color:rgba(255,255,255,0.45);font-weight:800;padding:6px 8px;text-align:left;''; const td = ''padding:7px 8px;border-top:1px solid rgba(255,255,255,0.06);font-size:0.9em;color:rgba(255,255,255,0.75);''; container.innerHTML = ''<table style="width:100%;border-collapse:collapse;"><tr><th style="'' + th + ''">Meeting or call</th><th style="'' + th + ''">Kind</th><th style="'' + th + ''text-align:right;">Date</th></tr>'' + rows.map((x) => ''<tr data-p="'' + esc(x.file.path) + ''" style="cursor:pointer;"><td style="'' + td + ''color:#fff;font-weight:700;">'' + esc(x.file.name) + ''</td><td style="'' + td + ''">'' + esc(strip(x.Type || '''')) + ''</td><td style="'' + td + ''text-align:right;white-space:nowrap;">'' + (iso(x[''Date'']) ? m(iso(x[''Date'']), ''YYYY-MM-DD'').locale(''en'').format(''D MMM YYYY'') : ''—'') + ''</td></tr>'').join('''') + ''</table>''; container.querySelectorAll(''tr[data-p]'').forEach((tr) => { tr.addEventListener(''mouseenter'', () => tr.style.background = ''rgba(255,255,255,0.04)''); tr.addEventListener(''mouseleave'', () => tr.style.background = ''''); tr.addEventListener(''click'', (e) => app.workspace.openLinkText(tr.dataset.p, '''', e.ctrlKey || e.metaKey)); });'
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: '#FF6B8A'
    icon: 🔗
    label: Links
    key: ''
    type: tab_marker
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 📇
    label: CONTACT DETAILS
    key: ''
    type: contact_grid
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: '#FF6B8A'
    icon: 📌
    label: TASKS AND PROJECTS
    key: ''
    type: custom_dataview
    folder: "0. 🚀 Execution Masterpage"
    options:
      - 'dv.pages; /*syl-table*/ const m = window.moment; const esc = (s) => String(s ?? '''').replace(/&/g, ''&amp;'').replace(/</g, ''&lt;''); const iso = (v) => !v ? '''' : (v.toISODate ? v.toISODate() : String(v).slice(0, 10)); const name = p.file.name; const has = (v) => String(v ?? '''').includes(name); const strip = (s) => String(s ?? '''').replace(/^[^\p{L}\p{N}]+/u, '''').trim(); let rows = []; try { rows = dv.pages(''"02 - Planning/3. 🚀 Execution" or "08 - Archive/2. Planning/3. 🚀 Execution"'').where((x) => (x.Task_Status !== undefined || x.Project_Status !== undefined) && (has(x.notes) || has(x.Context) || has(x.Waiting_On) || has(x.outcome))).array(); } catch (e) { rows = []; } rows.sort((a, b) => iso(b[''due-date'']).localeCompare(iso(a[''due-date'']))); rows = rows.slice(0, 20); if (!rows.length) return; const th = ''font-size:0.68em;letter-spacing:1.5px;text-transform:uppercase;color:rgba(255,255,255,0.45);font-weight:800;padding:6px 8px;text-align:left;''; const td = ''padding:7px 8px;border-top:1px solid rgba(255,255,255,0.06);font-size:0.9em;color:rgba(255,255,255,0.75);''; container.innerHTML = ''<table style="width:100%;border-collapse:collapse;"><tr><th style="'' + th + ''">Task or project</th><th style="'' + th + ''">Status</th><th style="'' + th + ''text-align:right;">Due</th></tr>'' + rows.map((x) => ''<tr data-p="'' + esc(x.file.path) + ''" style="cursor:pointer;"><td style="'' + td + ''color:#fff;font-weight:700;">'' + esc(x.file.name) + ''</td><td style="'' + td + ''">'' + esc(strip(x.Task_Status || x.Project_Status)) + ''</td><td style="'' + td + ''text-align:right;white-space:nowrap;">'' + (iso(x[''due-date'']) ? m(iso(x[''due-date'']), ''YYYY-MM-DD'').locale(''en'').format(''D MMM YYYY'') : ''—'') + ''</td></tr>'').join('''') + ''</table>''; container.querySelectorAll(''tr[data-p]'').forEach((tr) => { tr.addEventListener(''mouseenter'', () => tr.style.background = ''rgba(255,255,255,0.04)''); tr.addEventListener(''mouseleave'', () => tr.style.background = ''''); tr.addEventListener(''click'', (e) => app.workspace.openLinkText(tr.dataset.p, '''', e.ctrlKey || e.metaKey)); });'
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    hideEmpty: true
  - color: '#FF6B8A'
    icon: 🔗
    label: LINKED FROM
    key: ''
    type: linked_from
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
    groupByKind: true
  - color: '#FF6B8A'
    icon: ⏹️
    label: END OF TABS
    key: ''
    type: end_tabs
    folder: ''
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
Next Follow Up: ""
crm_scratchpad: |-
  She is my first reader, and that has its own profile: [[🎓 Mentorship with Noor Haddad]]. This note is for the friend.

  **Before**
  - 8 January: issue 31 came back with exactly three comments. The year began.
  - 17 January: dinner club at Dhaba Lane with Sunniva and Anouk.
  - 19 January: her birthday brunch.
  - 17 June: she cut my favourite sentence from [[📝 Issue 42 - Your backlog is a stock, not a list]]. It became the most read thing I have written. I have not quite forgiven her for being right.
  - 26 to 29 August: she and Kwame joined us for four days of [[✈️ Slovenia in late August]]. On the 29th, on a jetty, she mentioned Copenhagen. *Not as news yet, as a maybe.*

  **The leaving**
  - **14 September:** she told me properly.
  - 4 October: [[🗓️ Noor's farewell party]]. Thirty people, a book of notes, a speech I cried in.
  - 12 October: they left for [[🏙️ Copenhagen]]. I waved from the platform with a temperature.

  **After**
  The ritual moved to a shared document and a Sunday call. The whole of [[📂 Slack in the System - 2025 issues]] still goes through her. It works. It is not the same as her kitchen table, and I am not going to pretend otherwise in my own notes.

  Friends since **2009**, the first week of university.

  **Shared notes:** [[🧭 Noor's three comments]] · [[🗓️ Visit Noor in Copenhagen]] · [[🧠 Noor is leaving]] · [[✈️ Edinburgh with Noor and Sunniva]]
website: ""
linkedin: ""
email: ""
phone: ""
instagram: ""
twitter: ""
Tier: 🔥 A-Tier (Inner Circle)
syl-icon: 📝
Dashboard_Header_Color: "#FF6B8A"
Dashboard_Prefix: CONTACT
Dashboard_Prefix_Color: "#fda4af"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2024-12-29
updated: 2025-12-21
demo: true
Contact_Every: 
---

```sylvics-view
EntityDashboardHero
```
