---
type: topic
area: manufacturing
tags: [manufacturing, heat-treatment, metallurgy, production]
aliases: [Factory Heat Treatment, Commercial Heat Treating, Industrial Heat Treat]
researched: 2026-12
---
# Production Heat Treatment

Production heat treatment hardens hundreds or thousands of blades at once. The metallurgy is the same as in any [Heat Treatment](../Materials/Steels/Heat%20Treatment.md) (austenitise, quench, optionally [cryo](../Materials/Steels/Cryogenic%20Treatment.md), temper), but the equipment, load sizes and economics differ from a custom maker's single-blade furnace, and those differences produce measurable, if often overstated, differences in the result. This note covers how factories and commercial heat treaters do it; the steel science is in the Steels area.

## The steps at factory scale

1. **Load:** blanks are racked or fixtured in baskets, often hung or stood on edge to limit warping. Load size and spacing affect how evenly they heat and how fast they cool.
2. **Austenitise:** heat to roughly 785 to 1,230 °C (1,450 to 2,250 °F) depending on steel, and soak. Victorinox reports hardening its blades in ovens at 1,050 °C (Transa factory report). In a heavily loaded furnace, blades in the corners can see temperature differences of 20 to 30 °F (11 to 17 °C) or more from the centre (Knife Steel Nerds).
3. **Quench:** the biggest factory-versus-custom difference (below).
4. **Cryo (optional):** liquid nitrogen or deep-freeze treatment to convert retained austenite; commercial treaters often do it between tempers, where it is less effective (Knife Steel Nerds).
5. **Temper:** typically twice or more, one to two hours each, in large convection ovens.
6. **Straighten** warped blades and **test hardness** on samples ([Tempering and Straightening](Tempering%20and%20Straightening.md), [Hardness Testing in Production](Hardness%20Testing%20in%20Production.md)).

## Equipment families

| Equipment | How it works | Typical knife use |
|---|---|---|
| [Vacuum Furnaces](Vacuum%20Furnaces.md) with gas quench | Batch heated in vacuum, quenched with pressurised nitrogen (rated in bar) | Most common for air-hardening stainless and powder steels at large treaters (Knife Steel Nerds) |
| Conveyor (belt) furnace | Parts travel through a protective-atmosphere furnace and cool in air or a quench | Paul Bos Heat Treating at [Buck Knives](../Brands%20and%20Makers/North%20America/Buck%20Knives.md) uses a belt furnace with air cooling, which Larrin Thomas judges generally faster than a loaded vacuum quench |
| Atmosphere batch furnace with oil quench | Batch heated in protective gas, dumped into oil | Carbon and oil-hardening steels such as [1095](../Materials/Steels/1095.md), [5160](../Materials/Steels/5160.md), [O1](../Materials/Steels/O1.md) |
| [Salt baths](Salt%20Bath%20Heat%20Treatment.md) | Parts immersed in molten salt for fast, even heating; quench in salt or oil | Historically common in tool and cutlery shops; now less common |
| Induction | Localised heating of an edge or spine | Some kitchen knives and tools (unverified for specific brands) |

## Quench rate: factory versus custom

Custom makers often **plate quench** air-hardening steels between aluminium plates, which is fast and keeps blades flat. Large vacuum furnaces use a pressurised gas quench whose speed depends on the pressure (2 bar is common, higher-pressure furnaces exist) and how full the furnace is. Knife Steel Nerds found commercially 2-bar gas-quenched [CPM MagnaCut](../Materials/Steels/CPM%20MagnaCut.md) typically 0.5 to 1 HRC softer than plate-quenched pieces, with slightly lower toughness, and has heard of up to 2 HRC differences in some air-hardening steels. Steels with molybdenum (MagnaCut, [CPM MagnaMax](../Materials/Steels/CPM%20MagnaMax.md)) are less sensitive to slow quenching than molybdenum-free ones such as [AEB-L](../Materials/Steels/AEB-L.md).

## High temper versus low temper

Factories often temper stainless steels in the high range, around 510 to 565 °C (950 to 1,050 °F), which can reduce corrosion resistance compared with low tempers around 150 to 200 °C (Knife Steel Nerds). Low tempers generally give better toughness and corrosion resistance at the same hardness for many stainless knife steels, so the choice of temper is a meaningful hidden variable between brands.

## In-house versus outsourced

Large brands increasingly run their own heat treatment; many others send blanks to commercial heat treaters such as Peters' Heat Treating or Paul Bos (Bos works at Buck's facility and also treats blades for other production companies and custom makers; Wikipedia, Buck Knives). Many commercial treaters have no metallurgist and rely mainly on hardness testing, which hits a target number but says little about toughness or retained austenite (Knife Steel Nerds).

## Why ranges like "58 to 60 HRC" exist

A production specification quotes a range because furnace position, steel batch chemistry and test scatter all vary. Larrin Thomas notes that ranges such as 61 to 63 HRC account for exactly these effects (Knife Steel Nerds, MagnaMax).

## Common problems

Warping (worse with thin blades and uneven racking), decarburisation in poor atmospheres, overheating and grain growth, excessive retained austenite from too-high austenitising without cryo, soft spots from overloaded furnaces, and cracking in thin tips.

## Capital cost (approximate)

Production vacuum furnaces cost from a few hundred thousand to over a million US dollars (approximate); this is why many mid-size brands outsource. Benchtop furnaces for custom makers cost a few thousand.

## See also
- [Heat Treatment](../Materials/Steels/Heat%20Treatment.md)
- [Hardness and the Rockwell Scale](../Materials/Steels/Hardness%20and%20the%20Rockwell%20Scale.md)
- [Vacuum Furnaces](Vacuum%20Furnaces.md)
- [Tempering and Straightening](Tempering%20and%20Straightening.md)
- [Paul Bos](../Materials/Steels/Paul%20Bos.md)

## Sources
- https://knifesteelnerds.com/2025/03/24/factory-vs-custom-heat-treating-of-knives/ : factory versus custom equipment, belt furnace at Bos, gas quench pressures, hardness differences, high-temper corrosion effect, outsourcing
- https://knifesteelnerds.com/2026/06/01/magnamax-industry-vs-custom-heat-treatment/ : Peters' 2-bar quench results, reasons for hardness ranges
- https://knifesteelnerds.com/?p=8174 : sequence, tempering practice, cryo timing, quench types
- https://en.wikipedia.org/wiki/Buck_Knives : Paul Bos heat treats at Buck for other companies
- https://transa.ch/en/blog/leisure-time/swiss-pocket-knife-victorinox/ : Victorinox hardening at 1,050 °C
- https://en.wikipedia.org/wiki/Knifemaking : heat treatment methods including salt and vacuum
