---
type: topic
area: grinds-and-edges
tags: [edge-angle, geometry, sharpening, factory-edge]
aliases: [Sharpening angle, Inclusive angle, Included angle, Angle per side, dps]
researched: 2026-12
---
# Edge Angle

The edge angle is the angle between the two faces that meet at the apex. It is the most-discussed number in sharpening and, according to the best available test data, the single largest geometric control on how long an edge keeps cutting. It is also frequently misquoted, because two conventions are in use.

## Per side versus inclusive

- **Per side** ("dps", degrees per side): the angle between one bevel and the blade's centre plane, the angle you hold on a stone.
- **Inclusive** (or included): the total angle across both bevels. On a symmetrical edge it is twice the per-side figure, so 15 degrees per side is 30 degrees inclusive.

Wikipedia's knife sharpening article measures the edge angle from the centre line to one face and calls the total the included angle. Brands differ: Spyderco quotes its Sharpmaker settings as inclusive angles (30 and 40 degrees, that is 15 and 20 per side; see [Spyderco Sharpmaker](Spyderco%20Sharpmaker.md)), whereas [Lansky](../Brands%20and%20Makers/Sharpening/Lansky.md) and most guided systems are marked per side. For a [Chisel Grind](Chisel%20Grind.md) the per-side and inclusive angles are the same. Always check the convention before comparing numbers.

## Typical angles

| Use | Typical angle | Source |
|---|---|---|
| General knives | about 20 degrees per side (40 inclusive) | Wikipedia, Knife sharpening |
| Very keen knives | down to about 10 per side | Wikipedia, Knife sharpening |
| Choppers | 25 per side or more | Wikipedia, Knife sharpening |
| Western kitchen knives | 20 to 22 per side (Knife sharpening article); 14 to 16 per side (Grind article) | Wikipedia (two articles disagree) |
| East Asian double-bevel kitchen knives | 15 to 18 per side | Wikipedia, Knife sharpening and Grind |
| Japanese-style kitchen edges | 8 to 10 per side | Wikipedia, Japanese kitchen knife |
| Chisel-ground East Asian knives | 20 to 30 single side | Wikipedia, Grind |
| Kitchen knives, ISO 8442-1 maximum | 40 inclusive | Wikipedia, Grind |
| Knife Steel Nerds test knives | 15 per side (30 inclusive) | Knife Steel Nerds, 48 steels |

The two Wikipedia figures for Western kitchen knives disagree; both are given. Factory angles of individual production pocket knives were not verified and change between models and years (see [Factory Edges](Factory%20Edges.md)).

## What the angle does: the CATRA data

Knife Steel Nerds sharpened 154CM and CPM-154 test knives at 20, 27, 34, 50 and 56 degrees inclusive (checked with a goniometer) and cut 5 per cent silica cardstock on a CATRA machine at a fixed 50 N load. Total card cut rose from under 100 mm at 56 degrees to over 1,000 mm at 20 degrees; the first cut at 50 degrees was only about 20 mm. Initial cutting was much better at low angles and the gap persisted to the end of the test. In a regression across all variables, edge angle contributed more than hardness, thickness behind the edge, steel production route, cryogenic treatment or grit finish.

Larrin Thomas estimated from this that moving a 154CM edge from about 30 to 20 degrees inclusive could equal or beat switching to a steel with about 75 per cent more wear resistance (comparing published CATRA figures of 547 mm for 154CM and 959 mm for M390). His later 48-steel regression assigns about minus 17.8 mm of total card cut per degree of edge angle, against plus 15.8 mm per point of Rockwell hardness. In a 2026 article he notes a CATRA chart in which AUS-6 sharpened at 12.5 degrees per side cut as long as S110V at over 20 degrees per side.

## Why not go lower: stability

A lower angle is a thinner wedge, and thin edges are weak. Knife Steel Nerds explains, following Roman Landes, that thin edges fail by rolling (resisted by hardness) or chipping (resisted by toughness, which large carbides reduce). Landes's suggested angles reported there are about 16 to 25 degrees for fine-carbide steels such as 52100, 25 to 40 degrees for powder steel S60V and 40 to 60 degrees for coarse-carbide ATS-34 (the article does not state the convention; Landes's figures are generally read as inclusive, unverified). In impact tests reported in 2026, an AEB-L edge at 15 degrees per side chipped visibly from a 0.31 ft-lb blow and blew out at 1.36 ft-lb, while a 25 degree per side edge showed only a minor ripple at 1.36 ft-lb. See [Edge Stability](../Materials/Steels/Edge%20Stability.md) and [Edge Geometry versus Steel](Edge%20Geometry%20versus%20Steel.md).

## Angle and thickness

Angle works together with [Behind the Edge Thickness](Behind%20the%20Edge%20Thickness.md): a low edge angle on a thick blade still wedges in deep cuts, and a thin blade with a steep [Microbevel](Microbevel.md) can still cut well. Knife Steel Nerds found thinner edges had a small advantage at every angle.

## How it has changed

Many enthusiasts believe brands moved to thinner, lower-angle factory edges as reviewers pushed them (see [How Reviewers Changed Manufacturers](../Culture/After%20the%20Internet/How%20Reviewers%20Changed%20Manufacturers.md)); I found no dated data (unverified).

## Setting and checking angles

[Guided Sharpening Systems](Guided%20Sharpening%20Systems.md) set the angle mechanically. Freehand, colour the bevel with a marker and check where the stone removes it. Wikipedia notes that angles can be measured with a goniometer or a blade-edge protractor; a laser goniometer reflects light off both bevels.

## See also
[Primary and Secondary Bevels](Primary%20and%20Secondary%20Bevels.md), [Microbevel](Microbevel.md), [Sharpening Fundamentals](Sharpening%20Fundamentals.md), [Grinds and Edges Index](Grinds%20and%20Edges%20Index.md)

## Sources
- https://en.wikipedia.org/wiki/Knife_sharpening : Wikipedia, angle conventions and typical angles
- https://en.wikipedia.org/wiki/Grind : Wikipedia, kitchen knife angles, ISO 8442-1, chisel angles, goniometers
- https://en.wikipedia.org/wiki/Japanese_kitchen_knife : Wikipedia, Japanese-style edge angles
- https://knifesteelnerds.com/2018/06/18/maximizing-edge-retention/ : Knife Steel Nerds CATRA study of edge angle, thickness and finish
- https://knifesteelnerds.com/2020/05/01/testing-the-edge-retention-of-48-knife-steels/ : Knife Steel Nerds, 15 degree test edges and regression coefficients
- https://knifesteelnerds.com/2026/02/23/knife-steel-can-you-tell-the-difference/ : Knife Steel Nerds, AUS-6 versus S110V and AEB-L impact tests
- https://knifesteelnerds.com/2018/08/27/what-is-edge-stability/ : Knife Steel Nerds, Landes's angle recommendations and edge stability
