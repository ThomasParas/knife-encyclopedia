---
type: topic
area: grinds-and-edges
tags: [geometry, steel, cutting, edge-angle, debate]
aliases: [Geometry over steel, Geometry beats steel, Steel versus geometry]
researched: 2026-12
---
# Edge Geometry versus Steel

"Geometry matters more than steel" is one of the most repeated claims in the knife world. The best available data, mostly CATRA testing published by Knife Steel Nerds, broadly support it for cutting performance, but they also show that steel is not irrelevant: steels differ by large factors, and the steel decides how far the geometry can be pushed before the edge fails.

## What the data say about geometry

Knife Steel Nerds (the site of metallurgist [Larrin Thomas](../Materials/Steels/Larrin%20Thomas.md)) treats cutting ability as a function of three geometric numbers: [Edge Angle](Edge%20Angle.md), [Behind the Edge Thickness](Behind%20the%20Edge%20Thickness.md) and apex width ("sharpness"). Apex width governs how easily a cut starts; angle and thickness govern how hard it is to finish it.

Key results from his CATRA work (cardstock with 5 per cent silica, 50 N load):

- **Edge angle dominates.** With the same steel, total card cut rose from under 100 mm at 56 degrees inclusive to over 1,000 mm at 20 degrees. In the regression, angle contributed more than any other variable tested.
- **Angle can outweigh steel.** Thomas estimated that taking 154CM from about 30 to 20 degrees inclusive would match or beat a steel with about 75 per cent more wear resistance (M390 at 959 mm versus 154CM at 547 mm in a Böhler-Uddeholm test). In a 2026 article he cites a chart in which AUS-6 at 12.5 degrees per side lasted as long as S110V at over 20 degrees per side.
- **Thinner is slightly better.** Blades ground to 0.010 inch behind the edge outlasted 0.020 inch ones at every angle, a smaller effect than angle.
- **Finish matters less.** A 600 grit edge did marginally better than 320 or 8,000 grit (see [Toothy versus Polished Edges](Toothy%20versus%20Polished%20Edges.md)).
- **Regression coefficients.** His 48-steel study gives about plus 15.8 mm of card cut per Rockwell point and minus 17.8 mm per degree of edge angle, alongside terms for each carbide type.

## What the data say about steel

The same source is emphatic that steels genuinely differ. In "Knife Steel: Can You Tell the Difference?" (2026), Thomas notes CATRA results ranging from under 300 mm to about 1,150 mm across steels at equal geometry, that steels in different classes (for example 8670 and S125V) differ massively while those in the same class (S30V and M390) differ only slightly, and that thick, obtuse factory edges can make a premium steel look no better than a cheap one, leading buyers to wrongly conclude steel is hype. His conclusion is that geometry, heat treatment and use often matter as much as or more than steel, but that dismissing steel differences entirely is unsupported.

## Where steel comes back in: stability

Thin, low-angle edges are weak, because deflection resistance falls with the cube of thickness. Knife Steel Nerds, drawing on Roman Landes, calls the resistance to rolling and chipping "edge stability" (see [Edge Stability](../Materials/Steels/Edge%20Stability.md)). Rolling is resisted by hardness; chipping by toughness, which large or plentiful carbides reduce (see [Carbides](../Materials/Steels/Carbides.md), [Toughness](../Materials/Steels/Toughness.md)). Landes's suggested minimum edge angles reported on Knife Steel Nerds are about 16 to 25 degrees for fine-carbide 52100, 25 to 40 for powder S60V and 40 to 60 for coarse-carbide ATS-34. These are one metallurgist's recommendations, not universal figures; the first-pass version of this note wrongly attributed them to a generic Knife Steel Nerds discussion.

Landes's indentation experiments, reported in "Edge Stability Part 2", found hardness the strongest single control, with low-carbide steels deforming and high-carbide steels fracturing in a brittle way. Thomas's 2026 impact tests on AEB-L showed that a 15 degree per side edge chipped from a blow that barely marked a 25 degree edge.

## Heat treatment and sharpening damage

Geometry and steel are both undermined by a bad edge. Knife Steel Nerds reports CATRA's Roger Hamby finding that over 75 per cent of tested knives showed some edge softening from sharpening, nearly all of them factory-sharpened rather than hand-sharpened, and Landes measured hardness drops of up to 5 Rockwell points at belt-sharpened edges (see [Powered Sharpeners](Powered%20Sharpeners.md), [Heat Treatment](../Materials/Steels/Heat%20Treatment.md)).

## Putting it together

- For a given steel, a thinner, lower-angle edge cuts better and longer, up to the point of failure.
- A harder, tougher or finer-carbide steel lets the edge go thinner safely.
- Within one class of steel, geometry and heat treatment usually outweigh the steel choice; between classes, steel differences are large.
- The test matters: cardstock on a CATRA machine, rope, cardboard and wood stress an edge differently ([CATRA Testing](../Materials/Steels/CATRA%20Testing.md), [Community Steel Testing](../Materials/Steels/Community%20Steel%20Testing.md), [Edge Retention](../Materials/Steels/Edge%20Retention.md)).

## Makers' views

Makers disagree on priorities. In Blade magazine, Bob Dozier put geometry first, Jim Crowell ranked heat treatment, then geometry, then steel, and Walter Brend ranked steel first, then heat treatment, then geometry.

## Forum debate

The argument runs through [BladeForums](../Culture/After%20the%20Internet/BladeForums.md) and the wider community ([Steel Snobbery](../Culture/After%20the%20Internet/Steel%20Snobbery.md), [Steel Tier Lists and Their Problems](../Materials/Steels/Steel%20Tier%20Lists%20and%20Their%20Problems.md)).

## See also
[Blade Grind Fundamentals](Blade%20Grind%20Fundamentals.md), [Sharpness Testing](Sharpness%20Testing.md), [Grinds and Edges Index](Grinds%20and%20Edges%20Index.md)

## Sources
- https://knifesteelnerds.com/2018/08/27/what-is-edge-stability/ : Knife Steel Nerds, geometry parameters, edge stability, Landes's angles
- https://knifesteelnerds.com/2018/06/18/maximizing-edge-retention/ : Knife Steel Nerds CATRA study of angle, thickness, finish and hardness
- https://knifesteelnerds.com/2020/05/01/testing-the-edge-retention-of-48-knife-steels/ : Knife Steel Nerds, 48-steel CATRA test and regression
- https://knifesteelnerds.com/2026/02/23/knife-steel-can-you-tell-the-difference/ : Knife Steel Nerds, steel differences, AUS-6 versus S110V, AEB-L impact tests
- https://knifesteelnerds.com/2018/09/24/edge-stability-part-2/ : Knife Steel Nerds, Landes's edge stability experiments
- https://knifesteelnerds.com/2019/04/08/does-sharpening-with-a-grinder-ruin-your-edge/ : Knife Steel Nerds, edge softening from powered sharpening
- https://blademag.com/knifemaking/whats-best-kind-knife-grind : Blade magazine, makers' priorities
