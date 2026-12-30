# Hall of Ceremony · 01 / structural study

A spatial reference for *Homo Noxius*, not an amendment to the manuscript. Use this model to frame future plates. Do not derive architecture from an earlier painting.

[Interactive study](../../../../../output/architecture/Hall-of-Ceremony/Hall-of-Ceremony.html) · [Editable GLB](../../../../../output/architecture/Hall-of-Ceremony/Hall-of-Ceremony.glb) · [Checks and saved cameras](../../../../../output/architecture/Hall-of-Ceremony/inspection.json)

Open the HTML locally in a WebGL 2 browser. No server, network or adjacent files needed. Drag to orbit, right-drag to pan, wheel or pinch to zoom. Reset restores the camera and layers. On narrow displays scroll the view names horizontally. The GLB contains the same geometry with ten cameras; viewer cut planes, visibility presets, captions and scale figures are not GLB geometry. In another editor, hide the outer shell for an assembly view. The marker named “Kailan · northern stone” is a removable fiducial, not a brass object in the story.

## Inspect in this order

1. **Plan**: north is up. Clockwise from Light: Justice, Shield, Faith, Balance. The south gates face Light. All pillars stand at a common radius. Worshippers climb towards the pillars; the floor beyond stays level.
2. **Assembly** and **The crown**: all five capitals touch the underside of a single annulus. No beam spans its centre. Both galleries run continuously around the wall. **Full height** cuts the cone open.
3. **Northern rail** then **A little left**: Light hides Kailan's place. Facing south, left is east. After 3.9 m along the same rail the entire marker should be visible. The build tests the centre and sixteen perimeter samples against the triangle mesh. It also checks a clear line from Light to Shield.
4. **Behind Light** and **Light · section**: the five low arches open in the rear of the bases. A Keeper turns inward and descends below the public steps. Each flight is truncated below the floor on its way to the round room; the dark cut is not another door. The build checks a walker's eye path and 2 m of vertical space at each tread centre. The separate hidden passage of Light is not shown.
5. **Upper gallery**: toggle the 5,000 standing gauges. A spacing study only: 60 cm width, 1.05 m depth on level areas, one row per public tread, approach lanes at the five offices and gates. Not a kneeling chart, crowd simulation or a building safety claim.
6. **Pendulum**: east–west crossing, Beast side north, God south. Mid-swing is directly under the fixing. The disk is upright and moves edge-first, not face-first. Its faces are blank.

## Fixed by the text versus chosen for the model

Ascension governs the plan, the occlusion, the five thousand, the two galleries and the five private returns. Festival reserves the face of Light looking south. Light requires room for the descending dome; keep the crown bore clear. The dome itself, carvings, Genesis, pillar-specific symbols, costume, lamps, clock markings, smoke, secret mechanisms and non-ceremonial routes are outside this study.

The earlier plan swaps Faith and Balance. The earlier section places the crown much higher and specifies a 3.5 m disk. Neither drawing overrides the author's later instructions. Ascension says 125 **steps**, Infiltration gives 125 **metres**. The physical model uses the latter to the centre, without assigning a scale to all Mountain steps.

| Item | Working geometry in metres |
| --- | --- |
| Lower floor / outer pavement | height 0 / 1.28; outer radius 36 |
| Forbidden inlay / kneeling point / foot of steps | radii 8.90 / 11.20 / 12 |
| Eight broad steps | 0.75 going, 0.16 rise |
| Five pillars | 72° spacing; axes at radius 20; bases from 18 to 22 |
| Crown | underside 25 above lower floor; inner / outer radii 18 / 22 |
| Gallery decks | 5 and 10 above outer pavement; inner radii 30.4 and 29.2 |
| Private stairs | 1.50 wide; 32 treads at 0.28 going and 0.18 drop |
| Thread and disk | pivot 126.38; centre 1.38; diameter 2.06; minimum gap 0.35 |
| Cone | truncated at 128, throat radius 1.6 |

These dimensions are modelling choices unless explicitly specified by the author. Change the constants in hall.py and rebuild before changing any artwork. The model uses surfaces for visual inspection, not engineering solids.

## Rebuild

Run `python hall.py` with Python 3.10+ and NumPy. An optional directory argument changes the output location. The adjacent viewer.html is a template; open the built HTML, not the template. Python uses east/north/up; the GLB uses east/up/south. All assets are original geometry. No image generation is involved.
