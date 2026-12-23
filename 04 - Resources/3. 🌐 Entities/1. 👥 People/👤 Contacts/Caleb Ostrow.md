---
tags:
  - contact
Last Contacted: 2025-12-20
Last Update:
Relationship: Friend
VIP: false
Location: Port Vellan, Marsh End
Birthday: 1989-07-08
Industry: Education
sylvics-up: "[[1. Personal CRM]]"
sylvics-fullscreen: true
crm_how_we_met: The beginners' course at Chalkline in 2022. Twelve people started. We were the only two who came back the next week.
crm_what_they_do: Physics teacher at the secondary school in Marsh End. Explains falls with it, at length, while you are still on the mat.
crm_key_interests: Bouldering. Tea. Eclipses. Getting sixteen-year-olds to care about friction.
crm_personal_notes: Climbs a grade harder than I do and has never once mentioned it. Notices when I am climbing angry and gives me something easy to do badly.
crm_life_details: Lives near the wall. Marks homework on Sunday evenings and is unreachable then. Some Wednesdays he lifts at Foundry at 07:00 and complains throughout.
crm_ideas: "Loose-leaf tea, the smoky kind. A new flask would be an insult to the old flask. Something for the classroom: he buys his own demonstration kit."
crm_skills: Reads a problem from the ground and is usually right. Explains anything with a diagram on the back of a receipt. Can make a room of teenagers quiet without raising his voice.
crm_introductions: Hale. A physics teacher and a statistician who both teach by asking smaller questions.
crm_resources: His helmet, borrowed for Sarn Ridge. His car, for the same. School eclipse glasses, a box of forty.
crm_small_details: Brings a flask of tea to the wall and judges my coffee, aloud, every Saturday. Chalks up twice before anything hard. Says have a think when he means you are about to fall.
crm_likes_dislikes: "Likes: slabs, a tidy mat, problems with one right answer. Dislikes: loud music at the wall, my coffee, people who spray beta."
crm_quotes: "After the pop in March: you can rest it for six weeks now or for six months later."
crm_topics_to_avoid: His grade. He does not want it to be a thing, so it is not a thing.
crm_known_stressors: Exam weeks in May and June. Parents' evenings.
crm_boundaries: Saturdays at 11:00 are fixed. If I cancel, I say so by Friday, and I have only failed that once.
crm_next_action: |-
  **Remember 8 July.** This year I forgot his birthday until 20:00 and sent a message that fooled nobody. It is in the calendar now with two reminders.

  Ask Dario about a spring date for Sarn Ridge and tell Caleb I am in before he has to ask.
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
  Every Saturday at [[🏋️ Chalkline Climbing]], about 11:00. Thirty-eight sessions this year, most of them with him.

  - 4 January: twenty easy problems, and I set the 6B goal **out loud**. He nodded and wrote nothing down. He remembered anyway.
  - 15 February: I cancelled on him in the bad week. The only time.
  - **15 March:** the pop, on a small yellow crimp. He drove me home and would not let me carry my own bag.
  - 27 March: twenty minutes at his school explaining what a product manager does. 29 March: the partial eclipse through his school glasses.
  - April to August: slabs and open hands. He climbed slabs with me for five months, which for him is like a pianist playing scales in public. He is the reason I rested the finger at all.
  - 30 July: the intro evening. He organised the whole of [[📂 First outdoor climbing weekend at Sarn Ridge]]: the list, the cars, the hut.
  - 20 to 21 September: [[✈️ Sarn Ridge climbing weekend]]. I topped out on real rock and ticked [[⭐ Climb at Sarn Ridge]]. He held the rope.
  - **6 December:** the blue 6B in the cave, fourth session. Noodles afterwards with him and [[Hana Kobayashi]].
  - 12 December: league night. He had entered me without asking.

  Dario Conti sets the problems and names them after pasta shapes. Caleb pronounces them properly, which annoys everyone.

  The log is in [[🪁 Bouldering]].

  **Shared notes:** [[🎯 Climb a 6B indoors and one route on real rock]] · [[⚡ Careers evening at the secondary school]] · [[🎫 Chalkline winter boulder league night]]
website: ""
linkedin: ""
email: ""
phone: ""
instagram: ""
twitter: ""
Tier: 🔥 A-Tier (Inner Circle)
syl-icon: 🫖
Dashboard_Header_Color: "#FF6B8A"
Dashboard_Prefix: CONTACT
Dashboard_Prefix_Color: "#fda4af"
Centered_Title: true
Immersive_Header: Standard
Minimal_Setup: false
created: 2024-12-30
updated: 2025-12-20
demo: true
Contact_Every: 
---

```sylvics-view
EntityDashboardHero
```
