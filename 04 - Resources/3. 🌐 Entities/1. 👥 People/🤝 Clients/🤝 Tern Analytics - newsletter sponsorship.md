---
tags:
  - client
Company: "[[🏢 Tern Analytics]]"
Industry: SaaS
Client_Status: Closed Won
Engagement: My own
Client_Value: 440
Last Contacted: 2025-11-21
Next Follow Up: 2026-01-19
sylvics-up: "[[1. Client Operations]]"
sylvics-fullscreen: true
crm_what_they_do: Fictional company. Product analytics start-up, about 30 people. Every chart shows its uncertainty.
crm_pain_points: Nobody has heard of them yet.
crm_objectives: Readers who already distrust an average.
crm_contract_details: Two sponsored slots in autumn 2025, issues 46 and 50. Agreed by e-mail in early September; put in writing on 22 September. Same rules as Lumen.
crm_deliverables: Two paragraphs of forty words, written by me, labelled as sponsored, after the essay.
crm_pricing_structure: 220 euros a slot, 440 in all. Up from 180, because the list had grown by two thirds since January.
crm_known_blockers: |-
  - The name. I have typed the café's twice.
  - A company that sells ranges sponsoring an issue about ranges: tidy enough that I read my own sponsorship rules again before saying yes.
  - Two slots only, which is too few to learn much from.
crm_competitors: Lumen Roadmaps, who had the four earlier slots this year. One sponsor at a time, so the two never shared an issue.
crm_next_action: Ask in January whether they want a slot in 2026. Only if I have decided to offer any.
crm_scratchpad: |-
  Second sponsor. [[🏢 Tern Analytics]] wrote after the subscriber jump and took two autumn slots in [[📂 Slack in the System - 2025 issues]].

  A short record because it was a short business: two paragraphs, one invoice, [[🧾 Tern Analytics - Sponsorship, issues 46 and 50]], paid in **eleven days**. 300 went to the fund.

  The fit is almost too tidy. Slot two ran in [[📝 Issue 50 - An interval is a kindness]], an issue about showing ranges, sponsored by a company that sells them.

  Not the café near the office. I have typed the wrong one twice.
b2b_action_items:
  - text: Slot one, issue 46, 11 September
    completed: true
  - text: Slot two, issue 50, 6 November
    completed: true
  - text: Invoice, 10 November
    completed: true
  - text: Paid, 21 November
    completed: true
Dashboard_Prefix: CLIENT
Dashboard_Prefix_Color: "#10b981"
Header_Schema:
  - color: "#10b981"
    icon: 🚦
    label: Status
    key: Client_Status
    type: select
    options:
      - Lead
      - Proposal Sent
      - Negotiation
      - Active
      - Closed Won
      - Closed Lost
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 💼
    label: Industry
    key: Industry
    type: select
    options:
      - Entertainment
      - Technology
      - Healthcare
      - Finance
      - Logistics
      - Real Estate
      - Retail
      - Education
      - Manufacturing
      - Consulting
      - Media
      - E-Commerce
      - SaaS
      - Legal
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 💰
    label: Value
    key: Client_Value
    type: currency
    emptyText: No fee
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: ⏳
    label: Follow Up
    key: Next Follow Up
    type: timeline
    hideEmpty: true
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 📅
    label: Last Contact
    key: Last Contacted
    type: date
    options: []
    formula: ""
    folder: ""
    hideZero: false
  - color: "#e5e7eb"
    icon: 🏢
    label: Company
    key: Company
    type: folder_select
    options: []
    formula: ""
    folder: 04 - Resources/3. 🌐 Entities/2. 🏢 Companies & Organizations
    hideZero: true
Dashboard_Layout:
- color: '#10b981'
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
- color: '#10b981'
  icon: 🏢
  label: COMPANY CONTEXT
  key: ''
  type: b2b_company_context
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🤝
  label: DEAL TERMS
  key: ''
  type: b2b_deal_terms
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 🚧
  label: FRICTION POINTS
  key: ''
  type: b2b_friction_points
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: ☑️
  label: NEXT STEPS
  key: ''
  type: b2b_next_actions
  folder: ''
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
  icon: 📝
  label: NOTES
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
- color: '#10b981'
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
- color: '#10b981'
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
  viaPeople: true
- color: '#10b981'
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
  linkFolder: 03 - Areas/3. 💼 Business & Career/1. Work
  linkField: Linked_Client
  linkWord: meeting
  hideEmpty: true
- color: '#10b981'
  icon: 🧾
  label: INVOICES
  key: ''
  type: custom_dataview
  folder: 2. Invoices & Receivables
  options:
  - 'dv.pages; /*syl-table*/ const m = window.moment; const esc = (s) => String(s ?? '''').replace(/&/g, ''&amp;'').replace(/</g, ''&lt;''); const iso = (v) => !v ? '''' : (v.toISODate ? v.toISODate() : String(v).slice(0, 10)); const name = p.file.name; const has = (v) => String(v ?? '''').includes(name); let rows = []; try { rows = dv.pages(''"03 - Areas/4. 💰 Finances/1. Income/1. Invoices"'').where((x) => has(x.Client) && !/Masterpage|Template/.test(x.file.name)).array(); } catch (e) { rows = []; } rows.sort((a, b) => iso(b.DateIssued).localeCompare(iso(a.DateIssued))); if (!rows.length) return; const cur = (n) => ((f) => f ? ((app.metadataCache.getFileCache(f) || {}).frontmatter || {}).Currency || '''' : '''')(app.metadataCache.getFirstLinkpathDest(''7. Finance Settings'', '''')) + Number(n || 0).toLocaleString(''en-GB''); const d = (v) => iso(v) ? m(iso(v), ''YYYY-MM-DD'').locale(''en'').format(''D MMM YYYY'') : ''—''; const th = ''font-size:0.68em;letter-spacing:1.5px;text-transform:uppercase;color:rgba(255,255,255,0.45);font-weight:800;padding:6px 8px;text-align:left;''; const td = ''padding:7px 8px;border-top:1px solid rgba(255,255,255,0.06);font-size:0.9em;color:rgba(255,255,255,0.75);''; const total = rows.reduce((a, x) => a + (Number(x.Amount) || 0), 0); container.innerHTML = ''<table style="width:100%;border-collapse:collapse;"><tr><th style="'' + th + ''">Invoice</th><th style="'' + th + ''">Status</th><th style="'' + th + ''text-align:right;">Issued</th><th style="'' + th + ''text-align:right;">Amount</th></tr>'' + rows.map((x) => ''<tr data-p="'' + esc(x.file.path) + ''" style="cursor:pointer;"><td style="'' + td + ''color:#fff;font-weight:700;">'' + esc(String(x.file.name).replace(/^[^\p{L}\p{N}]+/u, '''')) + ''</td><td style="'' + td + ''">'' + esc(x.Status || '''') + ''</td><td style="'' + td + ''text-align:right;white-space:nowrap;">'' + d(x.DateIssued) + ''</td><td style="'' + td + ''text-align:right;">'' + cur(x.Amount) + ''</td></tr>'').join('''') + (rows.length > 1 ? ''<tr><td style="'' + td + ''font-weight:800;" colspan="3">Total</td><td style="'' + td + ''text-align:right;font-weight:800;color:#fff;">'' + cur(total) + ''</td></tr>'' : '''') + ''</table>''; container.querySelectorAll(''tr[data-p]'').forEach((tr) => { tr.addEventListener(''mouseenter'', () => tr.style.background = ''rgba(255,255,255,0.04)''); tr.addEventListener(''mouseleave'', () => tr.style.background = ''''); tr.addEventListener(''click'', (e) => app.workspace.openLinkText(tr.dataset.p, '''', e.ctrlKey || e.metaKey)); });'
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
  linkFolder: 03 - Areas/4. 💰 Finances/1. Income/1. Invoices
  linkField: Client
  linkWord: invoice
  hideEmpty: true
- color: '#10b981'
  icon: 🎫
  label: EVENTS
  key: ''
  type: custom_dataview
  folder: 3. Events & Experiences
  options:
  - 'dv.pages; /*syl-table*/ const m = window.moment; const esc = (s) => String(s ?? '''').replace(/&/g, ''&amp;'').replace(/</g, ''&lt;''); const iso = (v) => !v ? '''' : (v.toISODate ? v.toISODate() : String(v).slice(0, 10)); const rl = app.metadataCache.resolvedLinks || {}; const me = p.file.path; let co = ''''; try { const c = String(p.Company || '''').replace(/^.*?\[\[|\]\].*$/g, '''').split(''|'')[0]; const f = c ? app.metadataCache.getFirstLinkpathDest(c, me) : null; co = f ? f.path : ''''; } catch (e) {} let rows = []; try { rows = dv.pages(''"03 - Areas/2. 🤝 Relationships & Social/Events Attended" or "03 - Areas/2. 🤝 Relationships & Social/Events Planned"'').where((x) => { const o = rl[x.file.path] || {}; return (o[me] || (co && o[co])) && !/Masterpage|Template/.test(x.file.name); }).array(); } catch (e) { rows = []; } rows.sort((a, b) => iso(b.Date).localeCompare(iso(a.Date))); if (!rows.length) return; const th = ''font-size:0.68em;letter-spacing:1.5px;text-transform:uppercase;color:rgba(255,255,255,0.45);font-weight:800;padding:6px 8px;text-align:left;''; const td = ''padding:7px 8px;border-top:1px solid rgba(255,255,255,0.06);font-size:0.9em;color:rgba(255,255,255,0.75);''; container.innerHTML = ''<table style="width:100%;border-collapse:collapse;"><tr><th style="'' + th + ''">Event</th><th style="'' + th + ''">Status</th><th style="'' + th + ''text-align:right;">Date</th></tr>'' + rows.map((x) => ''<tr data-p="'' + esc(x.file.path) + ''" style="cursor:pointer;"><td style="'' + td + ''color:#fff;font-weight:700;">'' + esc(String(x.file.name).replace(/^[^\p{L}\p{N}]+/u, '''')) + ''</td><td style="'' + td + ''">'' + esc(String(x.Status || '''').replace(/^[^\p{L}\p{N}]+/u, '''')) + ''</td><td style="'' + td + ''text-align:right;white-space:nowrap;">'' + (iso(x.Date) ? m(iso(x.Date), ''YYYY-MM-DD'').locale(''en'').format(''D MMM YYYY'') : ''—'') + ''</td></tr>'').join('''') + ''</table>''; container.querySelectorAll(''tr[data-p]'').forEach((tr) => { tr.addEventListener(''mouseenter'', () => tr.style.background = ''rgba(255,255,255,0.04)''); tr.addEventListener(''mouseleave'', () => tr.style.background = ''''); tr.addEventListener(''click'', (e) => app.workspace.openLinkText(tr.dataset.p, '''', e.ctrlKey || e.metaKey)); });'
  options2: []
  width: 100%
  hideZero: false
  allowCreate: true
  linkFolder: 03 - Areas/2. 🤝 Relationships & Social
  linkField: Related_Files
  linkWord: event
  hideEmpty: true
- color: '#10b981'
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
- color: '#10b981'
  icon: 👥
  label: PEOPLE
  key: Client_People
  type: link_list
  folder: 04 - Resources/3. 🌐 Entities/1. 👥 People/👤 Contacts
  options: []
  options2: []
  width: 50%
  hideZero: false
  allowCreate: true
- color: '#10b981'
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
- color: '#10b981'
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
Minimal_Setup: false
Centered_Title: true
Immersive_Header: Standard
Inherit_Blueprint: ""
website: ""
linkedin: ""
email: ""
phone: ""
instagram: ""
twitter: ""
Dashboard_Header_Color: "#10b981"
syl-icon: 🐦
created: 2025-09-22
updated: 2025-11-21
demo: true
Client_People: []
---

​	
```sylvics-view
EntityDashboardHero
```
