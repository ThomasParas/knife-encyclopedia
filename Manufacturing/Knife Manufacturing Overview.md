---
type: topic
area: manufacturing
tags: [manufacturing, overview, production, process-flow]
aliases: [How Knives Are Made, Knife Production Process]
researched: 2026-12
---
# Knife Manufacturing Overview

This note walks through how a modern production knife goes from steel sheet or bar to a boxed product, which machines do each step, and where the main choices lie. It is written so that a factory could be modelled from it: each step links to a detailed note with tolerances, throughput, costs and failure modes. The flow shown is for a premium-to-mid-range folding knife; fixed blades and traditional knives skip or simplify steps.

## The flow

| # | Step | Main options | Detail |
|---|---|---|---|
| 1 | Material in | Annealed steel sheet or bar from mills or distributors; handle materials in sheet, plate or pellets | [Steels Index](../Materials/Steels/Steels%20Index.md), [Handle Materials Index](../Materials/Handles/Handle%20Materials%20Index.md) |
| 2 | Blanking | Stamping (soft, simple steels, high volume), fine blanking (precision small parts), laser (most premium blades), waterjet (no heat-affected zone, composites), wire EDM (precision features) | [Blanking and Stamping](Blanking%20and%20Stamping.md), [Fine Blanking](Fine%20Blanking.md), [Laser Cutting](Laser%20Cutting.md), [Waterjet Cutting](Waterjet%20Cutting.md), [Wire EDM](Wire%20EDM.md) |
| 3 | Forming (some knives) | Hand or drop forging for bolstered or heavy blades | [Forging](Forging.md), [Drop Forging](Drop%20Forging.md) |
| 4 | Machining soft | Pivot and screw holes, detent, jimping, lightening holes | [CNC Machining](CNC%20Machining.md) |
| 5 | Flattening | Surface or double-disc grinding to thickness | [Double-Disc and Surface Grinding](Double-Disc%20and%20Surface%20Grinding.md) |
| 6 | Rough bevel (optional) | Pre-grind before hardening | [Blade Grinding](Blade%20Grinding.md) |
| 7 | Heat treatment | Vacuum furnace with gas quench, belt furnace, atmosphere furnace with oil, salt bath; cryo; tempering; straightening; hardness test | [Production Heat Treatment](Production%20Heat%20Treatment.md), [Vacuum Furnaces](Vacuum%20Furnaces.md), [Salt Bath Heat Treatment](Salt%20Bath%20Heat%20Treatment.md), [Tempering and Straightening](Tempering%20and%20Straightening.md), [Hardness Testing in Production](Hardness%20Testing%20in%20Production.md) |
| 8 | Hard finishing | Flat grind again, ream pivot, finish lock face | [Double-Disc and Surface Grinding](Double-Disc%20and%20Surface%20Grinding.md), [Wire EDM](Wire%20EDM.md) |
| 9 | Primary grinding | Hand belt, fixtures, CNC or robotic grinding | [Blade Grinding](Blade%20Grinding.md), [Belt Grinding](Belt%20Grinding.md), [CNC Grinding](CNC%20Grinding.md) |
| 10 | Surface finish | Satin, stonewash, blast, polish | [Tumbling and Vibratory Finishing](Tumbling%20and%20Vibratory%20Finishing.md), [Media Blasting](Media%20Blasting.md) |
| 11 | Coating | PVD, DLC, Cerakote, black oxide | [Coating Processes](Coating%20Processes.md) |
| 12 | Marking | Laser marking, etching, stamping | [Laser Marking and Engraving](Laser%20Marking%20and%20Engraving.md) |
| 13 | Handles | Injection moulding (FRN), CNC machining and 3D contouring (G-10, titanium, aluminium), anodising | [Injection Moulding](Injection%20Moulding.md), [Handle Machining and Contouring](Handle%20Machining%20and%20Contouring.md) |
| 14 | Hardware | Bought in or turned in-house: pivots, screws, standoffs, clips, springs | [Hardware Index](../Hardware/Hardware%20Index.md) |
| 15 | Assembly and tuning | Pivot, detent, centring, lockup, action | [Assembly](Assembly.md) |
| 16 | Sharpening | Hand belt, wheel, CNC or robotic | [Sharpening in Production](Sharpening%20in%20Production.md) |
| 17 | Inspection | Function, cosmetics, sharpness | [Quality Control](Quality%20Control.md), [Fit and Finish](Fit%20and%20Finish.md) |
| 18 | Packing and shipping | Box, sheath, paperwork, origin marking | [Country of Origin and Made-In Labels](Country%20of%20Origin%20and%20Made-In%20Labels.md) |

## Key principles

- **Hard steels are cut thermally or by water, not stamped.** Powder steels full of carbides wear dies, so premium blades are laser or waterjet cut; a Benchmade tour describes laser cutting because its steel is too hard to stamp (AmmoLand). Simple stainless and carbon steels in volume products are stamped; Victorinox punches parts from 3 mm strip at 300 to 500 parts a minute (Transa).
- **Blades are ground after heat treatment.** Hardening warps and changes size, and leaves a decarburised or oxidised skin; grinding afterwards fixes thickness, removes distortion and sets edge geometry. Grinding must be kept cool to protect the temper (Wikipedia, Knifemaking).
- **The heat-affected zone does not matter if it is ground away.** Laser edges carry a thin hardened band that is removed during profiling and bevel grinding.
- **Factory heat treatment is good but slower-quenched.** Large vacuum furnaces with 2-bar gas quench typically yield 0.5 to 1 HRC less than a custom plate quench in some steels, with slightly lower toughness (Knife Steel Nerds); the bigger performance difference between factory and custom knives is usually edge geometry.
- **Assembly and tuning decide perceived quality.** Tolerance stack-up shows up as play, centring and action problems ([Tolerances](Tolerances.md)).

## Who does what

Production brands may do all of this in-house (for example Benchmade describes making every knife in its Oregon City factory), or outsource blanks, heat treatment, coatings and even whole knives to [OEMs](OEM%20Manufacturing.md) ([Who Makes What for Whom](Who%20Makes%20What%20for%20Whom.md)). Small shops buy most services ([Small Shop Economics](Small%20Shop%20Economics.md)).

## Typical capital profile (approximate)

| Equipment | Rough order of magnitude (US dollars, approximate) |
|---|---|
| Fibre laser cutter | low hundreds of thousands |
| Abrasive waterjet | tens to a few hundred thousand (OMAX claims a third or less of a laser's cost) |
| Wire EDM | around a hundred thousand upward |
| CNC machining centre | tens to hundreds of thousands each |
| Vacuum furnace | several hundred thousand to over a million |
| CNC or robotic grinding cell | around a hundred thousand to several hundred thousand |
| Injection moulding machine and mould | machine tens to hundreds of thousands; knife handle mould thousands to tens of thousands |
| Blanking press and dies | press tens to hundreds of thousands; dies thousands each |

These are rough indications only and were not taken from price lists.

## See also
- [Manufacturing Index](Manufacturing%20Index.md)
- [Production versus Mid-Tech versus Custom](Production%20versus%20Mid-Tech%20versus%20Custom.md)
- [Cost Structure of a Knife](Cost%20Structure%20of%20a%20Knife.md)
- [Cutlery Factory History](Cutlery%20Factory%20History.md)

## Sources
- https://www.ammoland.com/2021/12/benchmade-knives-story-of-success-and-factory-tour : Benchmade process sequence, laser cutting, hand edges, assembly, inspection
- https://transa.ch/en/blog/leisure-time/swiss-pocket-knife-victorinox/ : Victorinox process: punching, deburring, grinding, hardening, assembly, QC
- https://knifesteelnerds.com/2025/03/24/factory-vs-custom-heat-treating-of-knives/ : factory heat treatment and its differences from custom
- https://en.wikipedia.org/wiki/Knifemaking : blanking methods, grinding, heat treatment, finishing overview
- https://www.omax.com/learn/waterjet-cutting-compared : process comparison of cutting methods
