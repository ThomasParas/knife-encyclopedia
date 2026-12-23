---
type: topic
area: steels
tags: [steel, edge-stability, metallurgy, theory]
aliases: [Schneidkantenstabilität]
researched: 2026-12
---
# Edge Stability

Edge stability is the ability of a very thin, acute edge to resist both rolling and chipping. The term and the test associated with it come from the German metallurgist [Roman Landes](Roman%20Landes.md), who developed it in his thesis work on the stability of knife edges and in his 2006 book *Messerklingen und Stahl*. It matters because the thinnest edges cut best but are the most fragile: a steel that can hold a stable edge at a low angle can outperform a more wear-resistant steel that must be sharpened more obtusely.

## The idea

At the apex, a knife edge is only a few microns wide, comparable to or smaller than the carbides in many steels. Landes's argument was that at this scale:
- **Hardness** (yield strength) is needed to stop the edge rolling.
- **Toughness** is needed to stop it chipping, and rising hardness lowers toughness.
- **Large carbides** (he suggested above about 10 microns) and **high carbide volume** make the edge fracture, since the carbides are brittle and the apex cannot support them.

From this he recommended very different minimum edge angles by steel: roughly 16 to 25 degrees for a fine-carbide steel like [52100](52100.md), 25 to 40 for a high-carbide powder steel like [CPM S60V](CPM%20S60V.md), and 40 to 60 for [ATS-34](ATS-34.md) with its large chromium carbides. These recommendations, if correct, mean that the wear advantage of high-carbide steels is partly given back because they must be sharpened more obtusely.

## The test

Landes pressed a 2 mm titanium nitride-coated rod into a 20 degree single-bevel edge with a 1 kg load for 10 seconds, ten times per edge, and converted the resulting damage into a height h; edge stability was expressed as 1/h. A similar method had been used by Heinz Klemm in 1957.

## What the data showed

Knife Steel Nerds analysed Landes's data in 2018:
- **Hardness** was the clearest factor: harder steels had higher stability.
- **Carbides:** high-carbide steels fractured where low-carbide steels deformed, which supports the qualitative picture. But once hardness was accounted for, carbide volume had no clear effect on the stability number. A high-tungsten-carbide steel (1.2562) scored well.
- **Austenitising temperature:** higher temperatures reduced stability, plausibly through grain growth and more retained austenite.
- **Lower tempering temperature** gave slightly better stability within the range tested.

Caveats: the 20 degree single-bevel test edge may be too obtuse to show carbide effects; Landes reported clearer carbide effects at 10 degrees in unpublished work; many steels had a single heat treatment. Some forum participants note that Landes's test and his broader theory are not the same thing, and that the theory goes further than the published data.

## Status of the concept

Edge stability is widely cited and intuitively persuasive, and later Knife Steel Nerds work on edge impacts and on [AEB-L](AEB-L.md) at different edge angles supports the general point that thin edges need adequate hardness and toughness and that fine-carbide steels suit very acute edges. The specific angle recommendations by steel remain Landes's view rather than an established measured result (as of December 2026). The concept is one reason for the renewed interest in fine-carbide steels such as AEB-L, [14C28N](14C28N.md) and the Japanese carbon steels.

## See also
- [Toughness](Toughness.md)
- [Carbides](Carbides.md)
- [Edge Angle](../../Grinds%20and%20Edges/Edge%20Angle.md)
- [Edge Geometry versus Steel](../../Grinds%20and%20Edges/Edge%20Geometry%20versus%20Steel.md)

## Sources
- https://knifesteelnerds.com/2018/08/27/what-is-edge-stability/ : definition, Landes's book and test, angle recommendations
- https://knifesteelnerds.com/2018/09/24/edge-stability-part-2/ : analysis of Landes's experimental results
- https://knifesteelnerds.com/2018/08/13/tests-of-knife-edge-toughness/ : edge toughness tests including Landes's method
- https://knifesteelnerds.com/2019/03/04/all-about-aeb-l/ : Landes's 2006 book and AEB-L
