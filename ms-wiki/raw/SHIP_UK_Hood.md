---
aliases: [HMS Hood Reference, Mighty Hood AIREF]
tags: [ship-reference, ww2, royal-navy, battlecruiser, 3d-modeling]
title: "Ship Asset Reference (AIREF): HMS Hood (1941 Sinking State)"
version: 7.0 (Obsidian Edition)
date: 2026-08-16
---

# Ship Asset Reference (AIREF): HMS Hood (Admiral-Class Battlecruiser)
> [!meta] **Document Metadata**
> - **Class:** Admiral-class Battlecruiser
> - **State:** May 1941 Sinking State (Battle of the Denmark Strait)
> - **Target Audience:** 3D Art & Technical Rigging Pipeline


> [!info] **Obsidian Attachment Folder Configuration**
> This document is optimized for **Obsidian**. The image links use the clean attachment wiki-link format: `![[Image_Name.png]]`. 
> If your vault uses a dedicated attachments folder (e.g., `_resources/` or `assets/`), you can configure Obsidian to find them automatically or bulk-replace `![[` with `![[your-folder-path/`.

## 1. Technical Metadata Table

| Technical Specification Parameter | Historical Reference Baseline (May 1941 Sinking State) |
| :--- | :--- |
| **Vessel Class & Type** | Admiral-Class Battlecruiser (Only completed ship of class) |
| **Key Dates** | Laid down: 1 Sept 1916 \| Launched: 22 Aug 1918 \| Commissioned: 15 May 1920 \| Sunk: 24 May 1941 |
| **Dimensions** | Length overall: 860 ft 7 in (262.3 m) \| Beam: 104 ft 2 in (31.8 m) \| Draft: 32 ft (9.8 m) |
| **Displacement** | 41,200 long tons (standard) \| 46,680 long tons (deep load) |
| **Propulsion & Power** | 4 shafts; 4 Brown-Curtis geared steam turbines; 24 Yarrow oil-fired boilers delivering 144,000 shp |
| **Operational Speed** | Designed: 32.0 knots \| May 1941 limit: ~28.8 knots (due to weight additions and hull fouling) |
| **Historical Status** | Pride of the Royal Navy; Sunk during the Battle of the Denmark Strait by KMS Bismarck |

---

## 2. Important Historical & Modeling Considerations

The Admiral-class battlecruiser, HMS Hood, historically nicknamed **"The Mighty Hood,"** served as the ultimate physical symbol of British naval dominance during the inter-war period. Commissioned in 1920, she remained the largest warship in the world for over twenty years, boasting unrivaled speed and heavy capital guns. This immense prestige made her the pride of the British public and the Royal Navy.

Despite her formidable power, she carried an underlying structural vulnerability that directly led to her loss. Her design was finalized prior to the Battle of Jutland in 1916. Following that battle's catastrophic revelations regarding battlecruiser armor, construction was suspended and her vertical side armor belt was significantly increased (tapering from 12 inches amidships to 5–6 inches at her ends). However, her horizontal deck armor was never fully updated to the standards of modern battleships, leaving her highly susceptible to plunging high-angle shells.

This critical vulnerability was fatally exploited during her final sortie. On May 24, 1941, during the Battle of the Denmark Strait, HMS Hood and the newly commissioned battleship HMS Prince of Wales intercepted the German battleship **Bismarck** and the heavy cruiser **Prinz Eugen**. During the engagement, a 15-inch armor-piercing shell fired from the *Bismarck* plunged through Hood's thin shelter deck and main deck armor, directly penetrating her aft magazines. The resulting catastrophic cordite explosion tore the ship in two near her mainmast. She sank in under three minutes, resulting in the loss of 1,415 of her crew, with only three survivors.


> [!warning] **Wartime Modeling Considerations (Waterline & Hull)** When constructing a 3D asset of HMS Hood in her final May 1941 state, artists must carefully account for the physical changes accumulated over her career. Crucially, decades of added armor plating, heavier defensive equipment, and superstructure modifications significantly increased her operational displacement. This weight caused her to sit much lower in the water than her original 1920 draft specifications, completely submerging her lower armor shelf and reducing her maximum speed from 32 knots to approximately 28.8 knots. The quarterdeck was exceptionally 'wet' when underway, often awash with sea water—a detail that texture artists should reflect through prominent salt streaking, water pooling, and heavy weathered weathering along her stern deck planks.

### Visual Reference Plate: Adversary Fleet Context
![[Graf_Spee_at_Spithead.jpeg]]
*The German Admiral Graf Spee anchored at Spithead, serving as a vital scale reference for contemporary capital ship modeling and historical adversary comparisons.*

---

## 3. Moving Parts & Rigging Setup

For game engine integration and high-fidelity technical animation, the following components must be modeled as separate objects with independent pivots, local coordinate axes, and collision geometry:

### A. Primary Propulsion and Steering System
*   **Hull Structure:** Main parent asset containing complete collision meshes and hull plating textures.
*   **Single Semi-Balanced Rudder:** Pivots along the vertical centerline behind the propellers. Pivot range: +/- 35 degrees.
*   **Quad Propeller Shafts and Screws:** Four independent shafts projecting from the stern bilge. Propellers are three-bladed and must rotate in counter-rotating pairs (outer shafts outward, inner shafts inward) to prevent rotational drift in propulsion animations.

### B. Capital Main Battery (15-inch BL Mk I)
*   **Turret Bases ('A', 'B' Forward; 'X', 'Y' Aft):** Must rotate independently around their central vertical axes. 'A' and 'Y' turrets have limited aft and forward rotation locks respectively, while 'B' and 'X' turrets have wider arcs but are blocked by the superstructure. Rotation limits: 150 degrees port/starboard.
*   **Dual 15-inch Barrels:** Each barrel must be rigged to elevate independently within its mount. Elevation limits: -5 degrees depression to +30 degrees maximum elevation. Ensure separate muzzle-flash sockets are placed at each barrel's muzzle tip.

### C. Dual-Purpose Secondary Battery (4-inch QF Mk XVI)
*   **Twin 4-inch HA Mounts (7 Mounts Total):** Positioned entirely on the high shelter/boat deck. Each dual mount rotates 360 degrees (visually blocked only by deck obstructions) and elevates to a high angle of +80 degrees. Texture artists must place 'ready-use' ammunition lockers next to these mounts on the steel deck, complete with opened hinged lids to represent a high-alert battle state.

### D. Close-Range Anti-Aircraft & Rocket Arrays
*   **Octuple 2-pounder "Pom-Poms" (3 Mounts):** Two mounts positioned amidships on the boat deck, and one positioned on the centerline far aft on the quarterdeck. The barrels are grouped in two vertical banks of four and must elevate in unison.
*   **20-Tube Unrotated Projectile (UP) Rocket Launchers (5 Mounts):** Highly distinct smoothbore rocket platforms situated on the shelter deck. These wire-barrage mounts must rotate and elevate in unison to track target aircraft. Rigging should include the distinctive protective shield plating.

### E. Torpedo Rigging and Systems
*   **Above-Water 21-inch Torpedo Tubes:** Two twin above-water torpedo mounts (one port, one starboard) located amidships parallel to the mainmast on the shelter deck. These tubes are housed behind armored doors in the hull plating that must swing open prior to launching. Note that her original submerged bow torpedo tubes were completely removed in 1937. For mechanical details on these twin above-water mounts, refer to the [H.M.S. Hood Association Torpedo Systems Guide](http://www.hmshood.org.uk/ship/torpedo.htm).

### F. Fire Control Directors and Optics
*   **Rangefinder Hoods:** Main rangefinder hoods are mounted on the rear roofs of 'A' and 'Y' turrets, rotating in perfect alignment with the turrets.
*   **Rotating Spotting Top & Fire Control:** Mounted atop the armored conning tower and bridge. This structure rotatably supports the main 15-inch gun director hood, which was retrofitted with the Type 284 radar antenna array.
*   **Searchlight Projectors:** Independently rotating searchlight platforms placed on the bridge and around the aft funnel structure, essential for night-operation animations.

### Visual Reference Plate: Aft Gun Battery & Low Freeboard
![[1280px-HMS_Hood_Aft_guns_1926_USNHC_57184.jpeg]]
*A close-up view of the 15-inch twin-barrel Aft Turrets 'X' and 'Y'. Note the low freeboard of the quarterdeck, the spacing of the teak planks, and the rigging lines running from the mainmast.*

---

## 4. Armament Configuration (May 1941)

The table below documents the exact weapon layout of HMS Hood during her final engagement. Modelers must verify that the quantities and locations match these historical baselines:

| Weapon Class | System Designation | Quantity & Mounting Location | Technical & Operational Notes |
| :--- | :--- | :--- | :--- |
| **Main Guns** | 8 x 15-inch (381 mm) BL Mk I | 4 x twin Mark II turrets ('A' & 'B' forward, 'X' & 'Y' aft) | Primary capital weapons; 960 total shells carried in magazines. |
| **Secondary Guns** | 14 x 4-inch (102 mm) QF Mk XVI HA | 7 x twin Mk XIX high-angle dual-purpose mounts on boat deck | Fitted during late-1930s refits to replace single 4-inch and 5.5-inch guns. |
| **Close AA** | 24 x 2-pounder (40 mm) QF "Pom-Pom" | 3 x octuple Mk VI mounting blocks (2 amidships, 1 on quarterdeck) | Rapid-fire close defense against dive-bombers. |
| **Machine Guns** | 16 x 0.5-inch (12.7 mm) Vickers Mk III | 4 x quadruple water-cooled machine gun mounts | Anti-aircraft and anti-torpedo-boat defense; manually trained. |
| **AA Rockets** | 5 x 20-tube Unrotated Projectile (UP) | 5 x rotating/elevating launcher platforms on shelter deck | Fires 7-inch wire-barrage mine-carrying rockets. Highly experimental. |
| **Torpedoes** | 4 x 21-inch (533 mm) Torpedo Tubes | 2 x twin above-water launchers (1 port, 1 starboard amidships) | Equipped with Mark IV and Mark IV* torpedoes with TNT warheads. |

*For comprehensive ammunition specifications, muzzle velocities, and fire-control mechanics for her secondary and close-range AA weaponry, consult the [H.M.S. Hood Association Anti-Aircraft Weapons Database](https://www.hmshood.org.uk/ship/aaa.htm).*

### Visual Reference Plate: Early Service Profile Blueprint
![[HMS_Hood_(1921\]]_profile_drawing.png)
*An official Admiralty lateral drawing mapping the primary structural arrangement, showing the baseline spacing of the four 15-inch turrets and the long, low hull form.*

---

## 5. Orthographic Layout & Modeling Guides

To ensure the scale and geometric proportions of the 3D asset are historically accurate, the art team must align their modeling viewports using official Admiralty plans. Follow these step-by-step layout constraints:

*   **Scaling Reference:** The 3D modeling scene must be scaled using the overall length of 860 feet 7 inches (262.3 m) from the tip of the bow to the stern. Do not use the waterline length alone, as her overhanging stern transom will skew the overall dimensions.
*   **Waterline Alignment:** Establish the May 1941 draft line at exactly 32 feet (9.8 m) from the keel amidships. Note that this draft line sits higher on the hull than her 1920 trial state due to the ship sitting lower under the weight of her wartime modifications. The red anti-fouling lower hull must terminate precisely at this line.
*   **Funnels and Rake:** Both funnels are raked (tilted aft) at an angle of 1.5 inches per foot of height. Ensure the mainmast and foremast share this identical rake angle to preserve her famously elegant silhouette.
*   **Accessing Authentic Blueprints:** To prevent reliance on speculative modern interpretations, artists should download and align high-resolution scans of the original builder plans from John Brown & Co. and the Royal Navy Admiralty. These are made publicly accessible via the [H.M.S. Hood Association Photographic and Draft Database](https://www.hmshood.org.uk), which serves as the primary technical drafting source.

### Visual Reference Plate: Custom May 1941 Side Profile Illustration
![[hms_hood_1941_profile.jpg]]
*A high-fidelity custom side-profile draft showing the 1941 configuration, characterized by the dark Admiralty Pattern 507B paint scheme, the high tripod foremast, and the replacement secondary AA dual mounts.*

---

## 6. High-Priority Superstructure Details

These specific areas require high-resolution geometry and dedicated texture sheets (decals, trim sheets, and custom normal maps) to convey the authentic, weathered scale of the battlecruiser:

### A. Twin Raked Funnels & Uptakes
The two massive funnels are a dominant visual element. They must feature hollow interior uptakes with grating details on the top rims. The funnel caps must be painted in flat black. Texture maps should feature prominent vertical soot staining, heat-discolored paint warping near the rims, and fine rivet lines running horizontally along the funnel plates.

### B. High Foremast and Spotting Top with Type 284 Radar
The forward bridge is dominated by a heavy tripod foremast that supports the Spotting Top and the primary 15-inch fire control director. During her final early 1941 refit at Rosyth, the top director hood was fitted with the new **Type 284 gunnery radar**. This radar array consists of two distinctive fish-bone-like transmitting and receiving antennas mounted horizontally on the director housing. For close-up modeling of this radar array and the spotting top's structural supports, consult the [H.M.S. Hood Radar Installations Guide](https://www.hmshood.org.uk/ship/radar.htm).

### C. Mainmast and Type 279M Aerial Warning Radar
The mainmast, located aft of the second funnel, is shorter than the foremast but carries crucial rigging wires and signal halyards. The topmast houses the **Type 279M aerial warning radar**. This installation is visually highly distinct: it utilizes a single, large transceiving dipole antenna array mounted on a small, rectangular metal service platform. Rigging artists must include the ladder ascending the front of the mast and the gaff projecting from the aft side of the platform. (Refer to the [Radar Installations Technical Specifications](https://www.hmshood.org.uk/ship/radar.htm) for platform dimensions).

### D. Boat Deck, Shelter Deck, & Rigging
The boat deck (also referred to as the shelter deck) amidships was heavily crowded in May 1941. It contains a complex network of lifeboats, motor launches, and whaleboats secured in heavy wooden cradles. A large lattice-frame boat crane is situated on the starboard side to hoist these boats. Rigging artists must include the high-tension wireless telegraphy (WT) aerial wires running between the foremast and mainmast, which are held taut by massive insulators.

### E. Expansive Wood-Planked Quarterdeck
The quarterdeck at the stern is unusually long and sits very low to the water. Texture maps must represent individual teak wooden planks with black caulking. Because this deck was frequently washed over by salt water at high speeds, the texture should depict bleached, light-greyish wood, with green-tinged salt-water staining and water-pooling details around the deck bitts, fairleads, and the base of 'Y' turret.

### Visual Reference Plate: Midsection and Command Superstructure Detail
![[1280px-HMS_Hood_h60450.jpeg]]
*Detailed historical photo of the forward superstructure. Focus on the geometry of the armored conning tower, open bridge decks, tripod mast legs, and the forward 15-inch gun houses.*

### Visual Reference Plate: Funnels & Midships Shelter Deck
![[1280px-HMS_Hood_h60452.jpeg]]
*Midships view highlighting the massive dual raked funnels and the sheer density of the midships shelter deck, providing reference for steam pipe placement and plating joints.*

### Visual Reference Plate: Boat Deck Configuration & Cranes (Circa 1932)
![[1280px-British_Battlecruiser_HMS_Hood_circa_1932.jpeg]]
*An interwar perspective showcasing the placement of ship's boats, support frames, and the heavy starboard handling crane before the final AA refits.*

---

## 7. Painting & Camouflage Scheme (May 1941)

On 12 May 1941—just two weeks before she sailed to intercept the *Bismarck*—HMS Hood was repainted in a uniform coat of **Admiralty Pattern 507B (Home Fleet Dark Grey)**. This standard camouflage paint was a matte, dark slate-grey color with a distinctive subtle blue-grey hue, formulated to blend in with the overcast, high-latitude waters of the North Atlantic.

To ensure perfect historical accuracy in texturing, follow this detailed paint scheme allocation:

*   **Vertical Hull & Superstructure Surfaces:** Painted entirely in Admiralty Pattern 507B. This includes the hull sides down to the waterline, all bridge structures, the funnels, mast structures, and the outer vertical walls of all gun turrets.
*   **Horizontal Decks:** The forecastle deck and the quarterdeck were natural wood-surfaced decks, utilizing high-grade teak. Due to weathering and salt spray, this wood was heavily bleached, appearing as a very light greyish-tan. Conversely, the steel shelter decks and bridge platforms were painted in **Admiralty Pattern 507A (Admiralty Dark Grey)**, a solid, very dark neutral grey.
*   **Turret Tops and Roofs:** Contrary to popular representations in video games and some historical models, HMS Hood had **no aerial recognition markings** on her turret roofs (no red or yellow panels, no white stripes) at the time of her sinking. The turret roofs were painted in the same uniform Admiralty Pattern 507B Home Fleet Dark Grey as her hull.
*   **Funnel Caps and Boot-Topping:** Funnel caps were painted flat black to hide coal soot and diesel exhaust stains. The waterline boot-topping band was also flat black.
*   **Lower Hull Anti-Fouling Paint:** Historically, the underwater hull was painted in grey or black anti-fouling coatings under pre-war Admiralty guidelines, though red copper-based anti-fouling paint was common. The lower hull must be painted in a vibrant anti-fouling red/grey as appropriate for the selected rendering pipeline.

*For exact RGB hex codes, digital spectrophotometer color readings, and Humbrol model paint mixing formulas used by professional modelers, consult the primary source: [Paint Schemes of H.M.S. Hood (1920-1941) Guide](https://www.hmshood.org.uk/hoodtoday/models/tips/hoodpaint.htm).*

### Visual Reference Plate: Light Peacetime Camouflage (1924 World Cruise)
![[1280px-HMS_Hood_(51\]]_-_March_17,_1924.jpeg)
*The battlecruiser in her light grey pre-war Pattern 507C paint scheme during her global tour. Modelers should note the contrast with her final dark blue-grey 1941 wartime dress.*

---

## 8. Consolidated Reference Library (Links)

The following list compiles the primary external research databases, maritime archives, and historical references used to ground this document. Use these links to expand your reference library or verify minor visual details:

*   **HMS Hood - Wikipedia:** [View Article](https://en.wikipedia.org/wiki/HMS_Hood) — Comprehensive encyclopedic overview of construction, design revisions, operational service, and the Battle of the Denmark Strait.
*   **The H.M.S. Hood Association official portal:** [Visit Website](https://www.hmshood.org.uk) — The ultimate online repository. Contains original blueprints, detailed refit logs, crew rosters, and technical armaments.
*   **Technical Armour and Protective Plating Specs:** [View Specs](https://www.hmshood.org.uk/ship/hoodspecs2.htm) — Direct measurements of the horizontal deck plating and vertical waterline belts.
*   **Radar Installations Guide:** [View Guide](https://www.hmshood.org.uk/ship/radar.htm) — Architectural schematics and performance logs for the Type 284 and Type 279M radar masts.
*   **Torpedo Armaments Specifications:** [View Specifications](http://www.hmshood.org.uk/ship/torpedo.htm) — Mechanics and visual layouts of the above-water and historical submerged torpedo tubes.
*   **Naval-History.net Chronology:** [View Chronology](https://naval-history.net/xGM-Chrono-02BC-Hood.htm) — Chronological service log from laying down in 1916 to her sinking on 24 May 1941, detailing minor modifications and refit locations.
