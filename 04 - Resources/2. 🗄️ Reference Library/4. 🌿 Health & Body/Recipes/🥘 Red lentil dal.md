---
sylvics-up: "[[1. Culinary Database]]"
sylvics-fullscreen: true
ContentType: Recipe
Dashboard_Header_Color: "#34d399"
tags:
  - recipe
Meal Type: Dinner
Course: Main Course
Rating: 5
Favorite: true
Recipe_Difficulty: Easy
cssclasses:
  - dashboard
Instructions: |-
  The Monday dinner. Thirty minutes including the rice, four portions: two for tonight, two in the glass boxes for lunch.

  1. Rice first: rinse, **1 to 1.5** with water, lid on, lowest ring, twelve minutes, then leave it alone.
  2. [[🍅 Onion]] diced, in oil with a pinch of salt, **ten minutes on low**. Not four.
  3. [[🍅 Garlic]] and a thumb of ginger, grated, one minute. Then a teaspoon each of cumin seed, ground coriander and turmeric, thirty seconds, until it smells of something.
  4. Rinsed [[🍅 Red lentils]], half a tin of [[🍅 Tinned tomatoes]], 800 ml of water. Simmer **15 to 18 minutes**, stirring when I remember.
  5. Salt at the end, then taste, then lemon, then taste again.
  6. Over the [[🍅 Basmati rice]], yoghurt on top if there is some.

  > [!tip] The adjustment
  > I stopped blending it. Whisk hard for twenty seconds in the pan instead: it goes creamy and there is no blender to wash on a Monday.

  **Cook's notes**

  - **Emil, January:** *you are boiling your spices.* He meant I was adding them with the water. They go in the fat, before any liquid, for half a minute.
  - **After Nosrat, July:** the dal I thought was under-salted was under-acidulated. Half a [[🍅 Lemon]] fixed what three pinches of salt had not. See [[📕 Salt, Fat, Acid, Heat]].
  - The other half tin of tomatoes goes in a jar in the fridge and becomes Friday's [[🥘 Shakshuka]] problem.
  - Freezes well, flat in a bag. Thickens overnight: loosen the lunch portion with a splash from the office kettle.

  *Laminated card no. 1 of 6: Monday.*
gallery:
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Red lentil dal - Photo 1.jpg
  - 99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Red lentil dal - Photo 2.jpg
Header_Schema:
- color: '#34d399'
  icon: 🍽️
  label: Meal Type
  key: Meal Type
  type: select
  options:
  - Breakfast
  - Brunch
  - Lunch
  - Snack
  - Dinner
  - Late Night
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ⏱️
  label: Time
  key: Time
  type: duration
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 🔢
  label: Servings
  key: Servings
  type: number
  options: []
  formula: ''
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: 💰
  label: Cost
  key: ''
  type: formula
  options: []
  formula: 'const n = parseFloat(p.Price) || 0; const s = parseFloat(p.Servings) || 1; let c = ''''; try { const fs = dv && dv.page(''03 - Areas/4. 💰 Finances/3. Wealth Management/7. Finance Settings.md''); if (fs && fs.Currency) c = String(fs.Currency); } catch (e) {} return n ? c + (n / s).toFixed(2) : ''Not priced'';'
  folder: ''
  hideZero: false
- color: '#e5e7eb'
  icon: ⭐
  label: Rating
  key: ''
  type: formula
  options: []
  formula: 'const r = Math.max(0, Math.min(5, Math.round(parseFloat(p.Rating) || 0))); const f = p.Favorite === true || p.Favorite === ''true''; return { html: ''<span style="color:#fbbf24;letter-spacing:2px">'' + ''★''.repeat(r) + ''</span><span style="color:rgba(255,255,255,0.22);letter-spacing:2px">'' + ''★''.repeat(5 - r) + ''</span>'' + (f ? ''<span style="color:#f43f5e;margin-left:10px">♥</span>'' : '''') };'
  folder: ''
  hideZero: false
Dashboard_Layout:
  - color: "#34d399"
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
  - color: "#34d399"
    icon: 📊
    label: MACROS PER SERVING
    key: ""
    type: recipe_macros
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
    icon: 🧺
    label: INGREDIENTS
    key: ""
    type: recipe_ingredients
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
    icon: 🍳
    label: INSTRUCTIONS
    key: Instructions
    type: textarea
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
    icon: 📷
    label: PHOTOS
    key: gallery
    type: gallery
    folder: ""
    options: []
    options2: []
    width: 100%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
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
  - color: "#34d399"
    icon: 📓
    label: IN THE JOURNAL
    key: ""
    type: journal_mentions
    folder: ""
    options: []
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
    options: []
    options2: []
    width: 50%
    hideZero: false
    allowCreate: true
  - color: "#34d399"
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
syl-icon: 🍛
Strip_Emojis: true
Ingredients:
  - "[[🍅 Red lentils]]: 250g"
  - "[[🍅 Onion]]: 150g"
  - "[[🍅 Garlic]]: 12g"
  - "[[🍅 Tinned tomatoes]]: 200g"
  - "[[🍅 Basmati rice]]: 300g"
  - "[[🍅 Olive oil]]: 13g"
  - "[[🍅 Lemon]]: 50g"
Time: 00:30
Servings: 4
Price: 4.2
Dashboard_Prefix: RECIPE
Dashboard_Prefix_Color: "#86efac"
Centered_Title: true
Immersive_Header: Standard
Banner: "[[99 - Meta/4. Attachments/2. My Files/04 - Resources/2. 🗄️ Reference Library/4. 🌿 Health & Body/Recipes/Red lentil dal Banner.png]]"
created: 2025-01-08
updated: 2025-11-03
demo: true
Cover_Alignment: Right
Dashboard_Background: ""
---

```sylvics-view
EntityDashboardHero
```
