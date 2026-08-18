---
type: military-asset
class: Porpoise-class Submarine
nation: United States
commissioned: 1935
total_built: 10
status: Historical (WWII)
tags:
  - wwii
  - submarine
  - us-navy
  - subpac
  - model-reference
---

# USS Porpoise-Class Submarine Reference Note

## Technical Specifications
| Characteristic | Detail |
| :--- | :--- |
| **Year Commissioned** | 1935 (Class designed/started in 1933) [46] |
| **Number Built** | 10 [46] |
| **Length** | 92 meters [46] |
| **Width (Beam)** | 7.59 meters [46] |

---

## Design Notes & Combat Capabilities

### Core Design & Disambiguation
* **United Kingdom Class Conflict:** It is critical to note that there was another *Porpoise-class* submarine built in 1957 in the United Kingdom [46]. When researching and compiling visual or technical assets, ensure that the references depict the 1933-designed United States fleet submarines rather than the post-war British vessels [46].
* **Limited Documentation:** Direct archival drawing packages for this early US fleet class are limited [47]. However, external reference sources like the simulation *Silent Hunter 4: Wolves of the Pacific* model this submarine class accurately and can serve as a strong baseline for general proportions, hull forms, and deck fittings [47].

### 3D Modeling & Mesh Setup Reference
* **Vertical Bow Correction:** On early low-poly models, the vertical bow (where it cuts through the water) appears far too thick [47]. In historical reality, this area was much more bladed and sharpened [47]. Modellers should reference the Sargo-class model bow, which features the correct sharpened, water-slicing profile [47].
* **Propeller Guards:** The rear propeller guards are a highly variable feature [48]. Historical records indicate they were sometimes permanent, sometimes removed entirely during refit, and on later boats bolted on only while in port [48]. Because they generated additional noise underwater and risked snagging on fishing nets or anti-submarine nets, removing them is historically accurate [48]. It is recommended to model these guards as a separate mesh that can be toggled on/off [47].
* **Hull Normals:** Watch out for "funky normals" (similar to those found on the I-400 models) around the curved transition of the hull plates [48].
* **Simplified Torpedo Textures:** The rear torpedo tube textures on basic models look overly simplistic and should be re-mapped with higher fidelity detailing [48].

### Paintwork & Weathering
* **Wartime Color Scheme:** The default overall gray texture may feel too light for active service [48]. During active wartime operations in the Pacific, these submarines were painted in overall dark gray camouflage schemes (such as Measure 9) rather than pale gray [48, 20].
* **Texture Reference:** The general weathering and placement of salt-crust and rust streaks are high quality, but the base gray tone should be darkened to match historical wartime camouflage [48].

---

## Moving Parts & Model Setup Reference
*For 3D modeling, rendering, or technical recreation, configure the following mesh groups:*

- [ ] **Hull:** Main structural pressure hull and outer casing. Ensure the vertical bow is sharpened/bladed rather than blunt and thick [46, 47].
- [ ] **Propellers:** Dual propulsion shafts and screws [46].
- [ ] **Rudder:** Stern direction controller [46].
- [ ] **Dive Planes (Rear):** Stern hydroplanes for pitch control [46].
- [ ] **Dive Planes (Forward):** Bow hydroplanes for depth control [46].
- [ ] **Periscopes:** At least 1 (each periscope can be modeled as an individual mesh for animation) [46].
- [ ] **Deck Gun Mount:** Rotatable pedestal mount [46].
- [ ] **Deck Gun Barrel:** Elevating gun barrel [46].
- [ ] **Propeller Guards:** Rear guards modeled as a separate submesh to easily turn on or off depending on the era/refit stage [47].

---

## Visual Reference Gallery
*The following image files are included in the notebook assets and are linked below for local Obsidian vault integration (ensure these image files reside in your Obsidian attachments folder):*

### Technical Drawings & Schematics
* **![[Mackerel_06.jpg]]**
  * *Note: Despite the "Mackerel" prefix, this file actually contains the definitive "PORPOISE" inboard profile and cross-section technical layout drawing, detailing internal tank arrangements, engine spaces, batteries, and torpedo tube layouts.* [17]
* **![[Porpoise_03.jpg]]**
  * *USS Tarpon (SS-175) color profile and conning tower drawing depicting the dark overall Measure 9 Camouflage Scheme (October 1942).* [20]
* **![[Porpoise_09.jpg]]**
  * *USS Tarpon (SS-175) starboard-side outboard profile line drawing.* [26]
* **![[Porpoise_13.jpg]]**
  * *USS Tarpon (SS-175) top-down general plan layout drawing.* [30]
* **![[Porpoise_12.jpg]]**
  * *USS Pike (SS-173) color side profile drawing in wartime dark gray livery.* [29]
* **![[Porpoise_11.jpg]]**
  * *USS Pike (SS-173) official commemorative drawing sheet, detailing specifications, history, and general outboard silhouette.* [28]

### Historical Archival Photos
* **![[Porpoise_01.jpg]]**
  * *Official Navy photograph capturing the commissioning ceremony of USS Porpoise (SS-172) on August 15, 1935, at Portsmouth Navy Yard, with crew standing at attention on deck.* [18]
* **![[Porpoise_02.jpg]]**
  * *Historical B&W photograph of USS Porpoise (SS-172) underway in open water near Philadelphia Navy Yard on July 20, 1944, showcasing her refitted conning tower and bow lines.* [19]
* **![[Porpoise_04.jpg]]**
  * *Shipyard construction photograph of USS Shark (SS-174) from a bow-on perspective on the launching platform, showing her distinctive vertical water-cutting bow.* [21]
* **![[Porpoise_06.jpg]]**
  * *Historical archival photograph of a Porpoise-class conning tower and bridge deck, with annotations detailing periscopes and radar masts.* [23]
* **![[Porpoise_07.jpg]]**
  * *B&W historical photograph showing a Porpoise-class vessel moored at port, highlighting deck gun placement and vertical bow geometry.* [24]

### Model Kit & Physical Recreations
* **![[Porpoise_05.jpg]]**
  * *Starboard profile view of a physical display model of USS Shark (SS-174) mounted on a wooden stand.* [22]
* **![[Porpoise_10.jpg]]**
  * *Close-up profile photograph of a desktop display model of USS Shark showing the conning tower, deck gun, and bow deck casing.* [27]

### 3D Render References
* **![[Porpoise_08.jpg]]**
  * *Starboard-bow high angle perspective 3D CAD gray render of the Porpoise-class hull shape and conning tower fittings.* [25]

### Balao-Class Comparative Reference (Included in Class Assets)
* **![[Porpoise_14.jpg]]**
  * *Technical layout and general plan drawing of the later Balao-class fleet submarine, included for design evolution and conning tower comparison.* [31]
* **![[Porpoise_Side.png]]**
  * *Comparative close-up photo of a desktop display model conning tower of USS Balao (SS-285) on a stand.* [32]
* **![[Porpoise_Top.png]]**
  * *Comparative high-angle display model photo of USS Balao (SS-285) deck guns and conning tower.* [33]

---

## Reference & Research Links
*   [NavSource Online: Submarine Photo Archive - USS Porpoise (SS-172)](https://www.navsource.org/archives/08/08172.htm) [46]
*   [Wikipedia: United States Porpoise-class submarine](https://en.wikipedia.org/wiki/United_States_Porpoise-class_submarine) [46]
*   [Silent Hunter 4 Wolves of the Pacific Wiki Reference Page](https://static.wikia.nocookie.net/silenthunter/images/3/3b/Porpoise.png/revision/latest/scale-to-width-down/1200?cb=202006141108) [47]
