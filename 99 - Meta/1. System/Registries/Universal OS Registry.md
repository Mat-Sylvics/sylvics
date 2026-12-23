---
Universal_Stats:
  - color: "#10b981"
    icon: 💰
    label: Price
    key: Price
    type: number
    options: []
    formula: ""
Universal_Modules: []
Universal_Blueprints:
  - name: Global 1
    schema:
      - color: "#a855f7"
        icon: ⚔️
        label: Time
        key: Time
        type: text
        options: []
        formula: ""
      - color: "#3b82f6"
        icon: 🍽️
        label: Servings
        key: Servings
        type: number
        options: []
        formula: ""
      - color: "#f43f5e"
        icon: ⚔️
        label: Difficulty
        key: Recipe_Difficulty
        type: select
        options:
          - Easy
          - Medium
          - Hard
          - Expert
        formula: ""
      - color: "#fbbf24"
        icon: ⭐
        label: Rating
        key: Rating
        type: number
        options: []
        formula: ""
      - color: "#ef4444"
        icon: ❤️
        label: Favorite
        key: Favorite
        type: favorite
        options: []
        formula: ""
      - color: "#10b981"
        icon: 💰
        label: Price
        key: Price
        type: number
        options: []
        formula: ""
    layout:
      - color: "#38bdf8"
        icon: ""
        label: ""
        key: _macros
        type: recipe_macros
        width: 100%
      - color: "#38bdf8"
        icon: ""
        label: ""
        key: _ingredients
        type: recipe_ingredients
        width: 100%
      - color: "#a78bfa"
        icon: 👨‍🍳
        label: Instructions
        key: Instructions
        type: textarea
        width: 100%
      - color: "#38bdf8"
        icon: 📸
        label: Gallery
        key: gallery
        type: gallery
        width: 100%
---

# 🌐 Universal OS Registry

This file is the central nervous system for all UI Dashboards in the vault. It stores the globally accessible **Header Stats**, **Custom Modules**, and full **Global Blueprints** that can be injected into any file (Recipes, Protocols, Projects, etc.).

> [!NOTE] Architecture
> When you click `⚙️ EDIT SETUP` on any file and save a blueprint, it gets saved directly to this file's frontmatter. The central rendering engine (`dv_module_engine.js`) pulls from here.
