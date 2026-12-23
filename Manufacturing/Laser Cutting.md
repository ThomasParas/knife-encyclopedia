---
type: topic
area: manufacturing
tags: [manufacturing, laser, blanking, cnc]
aliases: [Laser Blanking, Fibre Laser Cutting, Laser-Cut Blanks]
researched: 2026-12
---
# Laser Cutting

Laser cutting is the dominant way modern production knife companies cut blade blanks from sheet steel, especially the hard, highly alloyed [powder steels](../Materials/Steels/Powder%20Metallurgy.md) that cannot be economically stamped. A focused beam melts a narrow path through the sheet and a jet of assist gas blows the melt out. The process needs no die, so a new blade shape is just a new program, which suits short runs and frequent model changes. [Benchmade](../Brands%20and%20Makers/North%20America/Benchmade.md) has been described as the first knife company to employ laser cutters (AmmoLand factory tour, 2021, repeating company history; not independently verified).

## What the machine is

A CNC gantry carrying a cutting head over a sheet table, fed by a CO2 laser or, increasingly, a fibre laser. Fibre lasers (around 1,064 nm) focus to a much smaller spot, cut reflective metals better and are roughly 20 to 30 per cent efficient versus 5 to 10 per cent for CO2 (Wikipedia, Laser cutting). Metals are usually cut by *fusion cutting* ("melt and blow") using high-pressure gas; nitrogen gives a cleaner, less oxidised edge on stainless, oxygen speeds cutting of carbon steel by burning it.

## What it can and cannot do

**Can:**
- Cut any blade steel in the annealed state regardless of carbide content, including [CPM S30V](../Materials/Steels/CPM%20S30V.md), [M390](../Materials/Steels/M390.md), [CPM S90V](../Materials/Steels/CPM%20S90V.md), [CPM MagnaCut](../Materials/Steels/CPM%20MagnaCut.md), plus [Titanium](../Materials/Handles/Titanium.md) for frame-lock handles and liners.
- Cut fast: thin stainless sheet is cut at tens of centimetres per second, many times faster than [Waterjet Cutting](Waterjet%20Cutting.md) or [Wire EDM](Wire%20EDM.md).
- Hold good accuracy: Wikipedia cites tolerances often within about 0.025 mm depending on geometry and machine; job shops commonly quote feature tolerances around ±0.05 mm and positional tolerances around ±0.13 mm (unverified). OMAX's comparison table gives ±0.025 mm. In knife practice, blanks are cut slightly oversize and finished by grinding or machining, so the laser tolerance is rarely the limiting factor.
- Produce a narrow kerf (as little as 0.1 mm), so blades nest tightly on the sheet and steel waste is low.

**Cannot, or not well:**
- Avoid a **heat-affected zone (HAZ)**. The cut edge is melted and rapidly cooled by the surrounding steel, which in a hardenable knife steel leaves a thin, hard, sometimes cracked or decarburised band. Forum makers report widths from roughly 0.1 mm with nitrogen assist and tuned settings up to 0.25 to 0.5 mm, more in thicker and higher-carbon steel (unverified: figures from forum posts not individually checked). The usual practice is to grind it off when the profile is finished or to anneal before machining holes; a forum claim that [Busse Combat](../Brands%20and%20Makers/North%20America/Busse%20Combat.md) deliberately grinds about 0.4 mm off the laser-cut edge is unverified. Holes intended for tapping or reaming are where the HAZ hurts most, because the hardened rim eats drills and taps.
- Cut thick material well. Most industrial lasers are economical below about 10 to 13 mm; for knife stock (2.5 to 6 mm) that is not a limit.
- Cut non-metal handle laminates cleanly: [G-10](../Materials/Handles/G-10.md) and [Carbon Fibre](../Materials/Handles/Carbon%20Fibre.md) burn and give off hazardous fumes, so handle materials are usually [waterjet](Waterjet%20Cutting.md) cut or machined.

## Why laser and not stamping for premium folders

Highly alloyed steels destroy blanking dies; laser cutting has no tool to wear. Runs of a few hundred to a few thousand blades per model do not justify a die. Laser blanks also allow cheap geometry changes between batches. The trade-off, the HAZ, is irrelevant if the edge zone is ground away later, which it always is because the bevels and edge are ground after [heat treatment](Production%20Heat%20Treatment.md).

## Throughput and batch behaviour

One sheet carries dozens of nested blanks; whole sheets are cut unattended. Laser time per blade is typically seconds to a minute (approximate). Batches are defined by sheet and steel grade rather than die changes.

## Capital cost (approximate)

Industrial fibre laser cutters range very roughly from the low hundreds of thousands of US dollars upward for production machines (approximate, not sourced); OMAX states that its waterjets are typically one third or less of the capital cost of a laser system. Many smaller brands and custom makers buy laser-cut blanks from job shops rather than owning a laser.

## What goes wrong

HAZ cracking on tight inside corners; dross clinging to the underside; tapered or striated edges from worn nozzles or wrong focus; warping of thin sheet from heat; hardened rims around small holes.

## Who uses it

Most American, European and Chinese production folder makers for blade blanks (Benchmade by its own account via the tour; others by common report), job shops that supply custom makers, and frame-lock makers for titanium handles.

## See also
- [Waterjet Cutting](Waterjet%20Cutting.md)
- [Wire EDM](Wire%20EDM.md)
- [Blanking and Stamping](Blanking%20and%20Stamping.md)
- [Stock Removal](Stock%20Removal.md)
- [Laser Marking and Engraving](Laser%20Marking%20and%20Engraving.md)

## Sources
- https://en.wikipedia.org/wiki/Laser_cutting : laser types, efficiencies, fusion cutting, tolerances, kerf, speeds, thickness limits
- https://www.omax.com/learn/waterjet-cutting-compared : accuracy comparison, HAZ, cost ratio of waterjet to laser
- https://www.ammoland.com/2021/12/benchmade-knives-story-of-success-and-factory-tour : Benchmade laser cuts blanks because steel is too hard to stamp; first knife company with lasers (company claim)
- https://www.bladeforums.com/threads/is-there-really-a-practical-difference-between-laser-and-waterjet-cutting.1918651 : makers' discussion of HAZ, cost, edge finish, stacking
- https://en.wikipedia.org/wiki/Knifemaking : production blanks by waterjet, laser or electron beam for harder materials
