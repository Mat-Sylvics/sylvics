---
sylvics-fullscreen: true
sylvics-up: "[[1. Culinary Database]]"
tags:
  - ingredient
Calories: 115
Carbs: 20
Fats: 0.5
Protein: 7
Quantity: 100
Unit: g
Store: "[[🛒 Saltmarket Hall]]"
Price: 0.45
Notes: |-
  Per **100 g drained**. The big jars hold about 400 g of beans once the liquid is poured off.

  **Jarred, not tinned.** This is an [[Emil Reuter|Emil]] rule and one of the few I adopted without arguing: the jarred ones are cooked slower, keep their skins and taste of something. They cost about twice as much, which on beans is still not much.

  - Large white beans, the fat kind, from the delicatessen stall at [[🛒 Saltmarket Hall]].
  - Keep the liquid from the jar. Two spoonfuls of it is what makes the sauce in [[🥘 Braised leeks with white beans]] hold together.
  - Two jars in the cupboard at all times: one for a Sunday, one for [[🥘 Bean chilli]].

  **Substitutes**

  - Tinned cannellini, rinsed, when the stall has sold out. Emil would know. I would also know.
  - Dried beans soaked overnight are better than either, and I have done it exactly once.
  - [[🍅 Chickpeas]] in the chilli are fine; in the leeks they are wrong.
syl-icon: 🫘
Dashboard_Header_Color: "#34d399"
cover: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Ingredients/White beans Cover.png]]"
cssclasses:
  - dashboard
  - cards
  - transparent-bg
Header_Schema:
- color: '#34d399'
  icon: 🔥
  label: Calories
  key: ''
  type: formula
  options: []
  formula: 'const v = parseFloat(p.Calories); if (isNaN(v)) return ''—''; return { html: Math.round(v) + ''<span style="font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600"> '' + ''kcal</span>'' };'
  subFormula: const q = parseFloat(p.Quantity) || 100; const u = String(p.Unit || 'g'); return 'per ' + q + ' ' + u;
  subTitle: Values are per
  subFields:
  - key: Quantity
    label: Reference quantity
    type: number
  - key: Unit
    label: Unit
    type: select
    options:
    - g
    - ml
    - unit
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🥩
  label: Protein
  key: ''
  type: formula
  options: []
  formula: 'const v = parseFloat(p.Protein); if (isNaN(v)) return ''—''; return { html: (Math.round(v * 10) / 10) + ''<span style="font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600"> '' + ''g</span>'' };'
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🌾
  label: Carbs
  key: ''
  type: formula
  options: []
  formula: 'const v = parseFloat(p.Carbs); if (isNaN(v)) return ''—''; return { html: (Math.round(v * 10) / 10) + ''<span style="font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600"> '' + ''g</span>'' };'
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🥑
  label: Fats
  key: ''
  type: formula
  options: []
  formula: 'const v = parseFloat(p.Fats); if (isNaN(v)) return ''—''; return { html: (Math.round(v * 10) / 10) + ''<span style="font-size:0.6em;color:rgba(255,255,255,0.55);font-weight:600"> '' + ''g</span>'' };'
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 💰
  label: Price
  key: ''
  type: formula
  options: []
  formula: 'const v = parseFloat(p.Price); let c = ''''; try { const fs = dv && dv.page(''03 - Areas/4. 💰 Finances/3. Wealth Management/7. Finance Settings.md''); if (fs && fs.Currency) c = String(fs.Currency); } catch (e) {} return isNaN(v) ? ''Not priced'' : c + v.toFixed(2);'
  subFormula: const q = parseFloat(p.Quantity) || 100; const u = String(p.Unit || 'g'); return 'per ' + q + ' ' + u;
  subTitle: Price
  subFields:
  - key: Price
    label: Price for the reference quantity
    type: number
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🏪
  label: Store
  key: Store
  type: folder_select
  options: []
  formula: ''
  folder: 04 - Resources/3. 🌐 Entities/3. 🌍 Geographies & Places/2. 🏢 Establishments & Locals/7. Stores & Retail
  hideZero: true
- color: '#e5e7eb'
  icon: 🧺
  label: Food group
  key: Food_Group
  type: select
  options:
  - Vegetables
  - Fruit
  - Grains & bread
  - Legumes
  - Dairy & eggs
  - Fish & meat
  - Tins & pantry
  formula: ''
  folder: ''
  hideZero: false
Dashboard_Layout:
  - color: "#34d399"
    icon: 📝
    label: NOTES
    key: Notes
    type: textarea
    autoHeight: true
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
    icon: 🍳
    label: RECIPES
    key: ""
    type: custom_dataview
    folder: 1. Culinary Database
    options:
      - TABLE WITHOUT ID file.link AS "Recipe", row["Meal Type"] AS "Meal", Recipe_Difficulty AS "Difficulty", Time FROM "04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes" WHERE contains(string(Ingredients), this.file.name) SORT file.name ASC LIMIT 25
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
    icon: 🔗
    label: LINKED FROM
    key: ""
    type: linked_from
    folder: ""
    options:
      - "skip=07 - Journal"
      - "skip=99 - Meta"
      - "skip=Health & Body/Recipes"
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
Minimal_Setup: false
Inherit_Blueprint: ""
Status: ""
Dashboard_Prefix: INGREDIENT
Dashboard_Prefix_Color: "#86efac"
Centered_Title: true
Immersive_Header: Standard
Banner: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Ingredients/White beans Banner.png]]"
created: 2025-01-19
updated: 2025-08-10
demo: true
Food_Group: Legumes
---

```sylvics-view
EntityDashboardHero
```
