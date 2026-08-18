---
type: index-hub
category: military-assets
topic: WWII US Submarines
tags:
  - submarine
  - us-navy
  - subpac
  - index
  - model-reference
  - ww2
ww2:
---

# WWII Pacific Submarine Fleet (SUBPAC) Reference Hub (v2)

Welcome to your updated central reference hub for World War II United States Navy submarine classes. This index acts as a structured dashboard comparing historical specifications, technical lineage, and 3D modeling requirements, linking your individual class-specific notes and attachment visual galleries.

This version (v2) includes the newly added **Mackerel-class** training and research submarines.

---

## Fleet Comparison Dashboard

The table below outlines the basic physical dimensions and production metrics of the four documented submarine classes. Click the class links to jump directly to their comprehensive modeling guides.

| Submarine Class | Commissioned | Units Built | Length (m) | Beam (m) | Core Design Focus & Upgrades | Detailed Note Link |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Cachalot-Class** | 1933 | 2 | 82.88m | 7.34m | Pre-war "V-Boat" design; experimental medium fleet size; baseline for early US fleet developments. | [[SUB_US_Cachalot\|View Cachalot Note]] |
| **Mackerel-Class** | 1941 | 2 | 74.09m | 6.73m | Prototype training and research vessels; smaller size; lower modeling list priority but key operational roles. | [[SUB_US_Mackerel\|View Mackerel Note]] |
| **Gato-Class** | 1941 | 77 | 95.00m | 8.31m | Baseline fleet submarine; duplication of Tambor-class; long-range endurance and standard 10-tube weapon loadout. | [[SUB_US_Gato\|View Gato Note]] |
| **Balao-Class** | 1942 | 120 | 95.00m | 8.30m | High-yield construction; thickened pressure hull plating and upgraded pump systems for significantly deeper diving depths. | [[SUB_US_Balao\|View Balao Note]] |

---

## Class Evolution & Technical Lineage

Understanding the technical progression of these vessels is crucial for maintaining historical and structural accuracy during 3D model construction, texturing, and asset organization.

```
 [1933] Cachalot-Class (V-Boat, 82.88m)
          │
          ├───► [1941] Mackerel-Class (Training/Research, 74.09m)
          │
          └───► [1941] Gato-Class (Standard Fleet, 95.00m)
                  │
                  └───► [1942] Balao-Class (Deeper Diving, Thickened Hull, 95.00m)
```

1. **The Pre-War Foundation (Cachalot-Class):** Commissioned in 1933, the two Cachalot-class vessels (*Cachalot* and *Cuttlefish*) were part of the experimental "V-Boat" programs. They tested smaller diesel propulsion layouts and localized hull lines that directly informed subsequent larger designs.
2. **The Training & Research Platform (Mackerel-Class):** Entering service in 1941, the two Mackerel-class submarines (*Mackerel* and *Marlin*) were small prototype vessels designed to evaluate compact designs. They were used mostly for training and research in the Atlantic and New London areas, although USS *Mackerel* did survive a wartime transit torpedo attack by an enemy U-boat.
3. **The Fleet Standard (Gato-Class):** Entering service right at the start of WWII, the Gato-class established the definitive "fleet boat" standard. Sharing general dimensions with its successor, the Gato's external layout is nearly identical to the Balao, though Gato featured a distinctive "sharp" bow compared to early flat-faced digital renders.
4. **The Deep-Diver (Balao-Class):** Developed directly from Gato-class lessons, the Balao-class maintained identical dimensions but engineered structural safety. By increasing hull plate thickness and upgrading the high-capacity drainage and trim pumps, the diving depth was significantly improved.

---

## 3D Modeling & Texture Quick Reference

For 3D artists, modellers, and curators, here is a consolidated checklist of the most important mesh differences and painting guides across the fleet:

### Mesh Configurations & Pivot Alignments
* **Propellers:** 
  * *Gato & Balao:* Dual 4-bladed shafts. Ensure your model features **counter-rotating screws** to cancel torque (propellers should be mirrored, not duplicates).
  * *Cachalot & Mackerel:* Propulsion screws require standard dual-screw setups.
* **Bow Geometry:** 
  * *Gato-class models* often suffer from a "blunt" nose in low-poly renders; ensure the bow is sharpened to historical standards to properly slice water.
* **Deck Gun Configurations:**
  * *Cachalot:* Single rotatable pedestal mount with single elevating barrel.
  * *Mackerel:* Single 3-inch (76 mm) / 50 caliber deck gun mount.
  * *Gato:* Highly flexible wartime configurations (3-inch, 4-inch, or 5-inch deck guns).
  * *Balao:* Standardized 5-inch/25 caliber deck gun with secondary Bofors 40mm and Oerlikon 20mm anti-aircraft positions.

### Wartime Paintwork & Weathering
* **No Red Bottoms:** During WWII, operational Pacific submarines were painted in dark-gray or black camouflage schemes on all exposed surfaces. Refrain from using bright red under-hull textures for active wartime representations.
* **Mackerel Camouflage:** Historical photos show the Mackerel-class submarines dressed in the **Measure 9 Camouflage** scheme. 
* **Weathering Consistency:** Ensure rust streaks, salt-caked lines, and paint fading are consistently applied. Pay special attention to high-splash zones around the bow and conning tower.

---

## Asset Directory Summary

A total of **50 visual references** are linked within your notes. When copying these assets into your Obsidian local attachments folder, make sure they match the filenames below to ensure they render automatically:

* **Cachalot Assets (9 images):**
  * Schematics: `Cachalot_02.jpg`, `Cachalot_03.jpg`, `Cachalot_04.gif`
  * Historical: `Cachalot_01.tiff`
  * Renders: `Cachalot_04.jpg` (in-game), `Cachalot_04.png`, `Cachalot_05.jpg`, `Cachalot_05.png`, `Cachalot_06.png`
* **Mackerel Assets (6 images):**
  * Schematics: `Mackerel_06.jpg`
  * Model/Physical: `Mackerel_02.jpg`, `Mackerel_03.jpg`
  * Historical: `Mackerel_01.jpg`, `Mackerel_04.jpg`, `Mackerel_05.jpg`
* **Gato Assets (23 images):**
  * Schematics: `gato_01.jpg`, `gato_04.jpg`, `gato_16.jpg`, `gato_17.jpg`, `gato_18.jpg`
  * Model/Physical: `gato_12.jpg`, `gato_13.jpg`, `gato_14.jpg`, `gato_15.jpg`
  * Museum: `gato_22.jpg`
  * Historical: `gato_02.jpg`, `gato_03.jpg`, `gato_05.jpg`, `gato_06.jpg`, `gato_07.jpg`, `gato_08.jpg`, `gato_09.jpg`, `gato_10.jpg`, `gato_23.jpg`
  * Renders: `gato_11.jpg`, `gato_19.jpg`, `gato_20.jpg`, `gato_21.jpg`
* **Balao Assets (12 images):**
  * Schematics: `balao_01.jpg`
  * Model/Physical: `balao_02.jpg`, `balao_03.jpg`, `balao_04.jpg`
  * Museum: `balao_05.jpg`, `balao_06.jpg`
  * Historical: `balao_07.jpg`, `balao_12.jpg`
  * Renders: `balao_08.jpg`, `balao_09.jpg`, `balao_10.jpg`, `balao_11.jpg`

---

## Obsidian Dataview Query (Optional)
If you have the **Dataview** community plugin installed in Obsidian, you can dynamically list and filter your submarine assets by pasting this query block into any note in your vault:

```dataview
TABLE nation as Nation, commissioned as "Commission Year", total_built as "Total Built", status as Status
FROM #submarine
SORT commissioned ASC
```
