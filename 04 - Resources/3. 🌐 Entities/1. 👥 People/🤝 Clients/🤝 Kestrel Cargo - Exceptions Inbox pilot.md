---
tags:
  - client
Company: "[[🏢 Kestrel Cargo]]"
Industry: Logistics
Client_Status: Closed Won
Engagement: Through work
Client_Value: 54000
Last Contacted: 2025-01-29
Next Follow Up: ""
sylvics-up: "[[1. Client Operations]]"
sylvics-fullscreen: true
crm_what_they_do: Fictional company. Freight forwarder, about 260 staff, main hub in Rotterdam. Road and short-sea, much of it time-critical. Dispatch runs in two shifts and each one starts with a list of what has already gone wrong.
crm_pain_points: The list is too long. In January the median dispatcher had 214 open exceptions at 09:00. They scroll to the customers they already worry about, close the tab and pick up the telephone. The inbox was complete, and complete was the problem.
crm_objectives: |-
  - Find out whether dispatchers act on exceptions sooner when they arrive in one place
  - Learn what a dispatcher needs to see first
  - Give Halden one customer willing to say in public that it works
crm_contract_details: Pilot agreement signed by Marijke Voss, their IT director, in October 2024. Four months, 14 October 2024 to 14 February 2025, one hub, two dispatch shifts. No commitment to buy; a commitment on both sides to say what did not work. Converted to production with general availability on 11 March 2025.
crm_deliverables: |-
  - The Exceptions Inbox on every dispatch desk in the Rotterdam hub
  - A fortnightly call with Rafael
  - One site visit (4 to 5 February)
  - A written pilot report, six pages, delivered 14 February
crm_pricing_structure: Pilot free of charge as an add-on to their existing Halden Flow contract. The value shown is my estimate of what the module adds to their annual contract now that it is in production; Sales hold the real figure.
crm_known_blockers: |-
  - Marijke wants the integration to stay boring. Any change to the data feed goes through her and takes two weeks.
  - The night shift did not join the pilot until December.
  - Rafael will not accept an average as evidence.
crm_competitors: The telephone, and twenty years of knowing which trailer is going to be late. Routewise shipped exception alerts in June; Rafael mentioned it once, without interest.
crm_next_action: "Autumn check-in with Rafael: is triage still holding the morning list under control, and will he take two reference calls before the end of the year."
crm_scratchpad: |-
  The stakeholder record for the pilot at [[🏢 Kestrel Cargo]]. The work itself is in [[📂 Exceptions Inbox pilot with Kestrel Cargo]]; this note is what was promised, to whom, and how it came out.

  **What we promised.** An inbox that put every exception in one place. We delivered exactly that, and it was the wrong promise.

  **How we found out**

  1. **22 January.** [[Rafael Quint]] rang me, which he does not do: [[📞 Rafael on the exceptions list]]. Too long to be useful.
  2. **29 January.** I showed an average. He said *show me Tuesday*. Tuesday was **214 open exceptions per dispatcher before nine**: [[☕ Pilot review with Kestrel Cargo]].
  3. **4 to 5 February.** I sat beside a dispatcher and watched her ignore it: [[✈️ Rotterdam customer visit]].

  **Outcome.** The pilot proved the inbox *works* and that it was not yet *useful*. The second finding became auto-triage, and it is the reason I recommended slipping the launch a week later. An expensive lesson that one customer taught us for free.

  **Reference status.** In production since 11 March. On 12 June Rafael agreed to be a reference customer in one line, with one condition: the calls are short.

  > [!note] What I owe him
  > The digest. Five exceptions at 07:00 instead of two hundred at any time. He has not asked again, which with Rafael means he is waiting.

  **See also:** [[📌 Write the pilot report]] · [[🔍 Exceptions digest by e-mail]]
b2b_action_items:
  - text: Measure the real list length on an ordinary Tuesday
    completed: true
  - text: Pilot review with Rafael and Marijke, 29 January
    completed: true
  - text: Morning on the dispatch floor in Rotterdam
    completed: true
  - text: Pilot report delivered, 14 February
    completed: true
  - text: Ask Rafael to be a reference customer
    completed: true
  - text: Go back to him with the digest idea when there is something to show
    completed: false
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
syl-icon: 📦
created: 2025-01-06
updated: 2025-06-24
demo: true
Client_People:
  - "[[Rafael Quint]]"
---

​	
```sylvics-view
EntityDashboardHero
```
