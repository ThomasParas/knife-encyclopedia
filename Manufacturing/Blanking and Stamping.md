---
type: topic
area: manufacturing
tags: [manufacturing, blanking, stamping, press-work]
aliases: [Stamping, Punching, Die Cutting, Press Blanking]
researched: 2026-12
---
# Blanking and Stamping

Blanking is the cheapest and fastest way to turn steel strip or sheet into flat blade, liner, spring and tool profiles: a hardened punch drives the outline out of the stock through a matching die in a single press stroke. It is the backbone of high-volume knife and multitool making ([Victorinox](../Brands%20and%20Makers/Europe/Victorinox.md), [Opinel](../Brands%20and%20Makers/Europe/Opinel.md), [Morakniv](../Brands%20and%20Makers/Europe/Morakniv.md), budget folders, kitchen cutlery) and the reason those products can be sold at their prices. It is also the process that modern premium folders mostly do *not* use, for reasons of steel hardness and tooling cost explained below.

## What the machine is

- **Press:** a mechanical (crank or eccentric) or hydraulic press, from small bench presses for one-off liners up to large automatic presses fed from coil. Mechanical presses are fastest; hydraulic presses give controllable force over the stroke.
- **Tooling:** a punch and die set, usually of hardened tool steel or carbide. *Piercing* punches in the same tool make the pivot hole, lock-bar cut-outs, [thumb holes](../Mechanisms/Deployment/Opening%20Hole.md) and lanyard holes in the same stroke or in a following station of a *progressive die*, where the strip steps through several stations and a finished part drops out at the end.
- **Feed:** coil or strip is fed automatically; one Victorinox account describes blades and small parts punched from 3 mm strip at 300 to 500 parts per minute in Ibach (Transa factory report). That figure is for small Swiss Army Knife parts, not large blades.

## What it can and cannot do

**Can:**
- Produce enormous volumes at very low cost per part once the die exists.
- Pierce holes and slots in the same stroke, which locks hole position to outline very consistently.
- Handle thin, relatively soft (annealed) steels well: carbon steels, [420 and 420J2](../Materials/Steels/420%20and%20420J2.md), [420HC](../Materials/Steels/420HC.md), [1.4116 (X50CrMoV15)](../Materials/Steels/1.4116%20%28X50CrMoV15%29.md), [12C27](../Materials/Steels/12C27.md) and similar strip steels.

**Cannot, or not well:**
- Cut hard or highly alloyed steels economically. Blanking relies on the steel shearing and then fracturing; steels full of hard [Carbides](../Materials/Steels/Carbides.md) (the vanadium-rich [powder steels](../Materials/Steels/Powder%20Metallurgy.md) such as [CPM S30V](../Materials/Steels/CPM%20S30V.md), [M390](../Materials/Steels/M390.md), [CPM S90V](../Materials/Steels/CPM%20S90V.md)) wear punches and dies quickly and tend to crack or chip at the sheared edge. A Benchmade factory tour report puts it simply: the steel they use is too hard to stamp, so blanks are laser cut (AmmoLand tour, 2021). Whether the limit is absolute or economic depends on grade and thickness; it is not physically impossible to blank annealed powder steel, it is just rarely worth it.
- Give a clean edge. A conventional blanked edge has a rounded *die roll*, a short sheared band (about 10 per cent of thickness in the classic description) and then a torn fracture zone ending in a burr (Wikipedia, Blanking and piercing). Knife blanks therefore always need deburring, usually by [tumbling](Tumbling%20and%20Vibratory%20Finishing.md) and edge grinding.
- Change shape cheaply. Every new profile needs a new die.

## Tolerances

Precision depends on die quality, clearance and wear. Clearance between punch and die in conventional blanking is typically a few per cent to around 15 per cent of material thickness, compared with roughly 0.5 to 1.2 per cent for [Fine Blanking](Fine%20Blanking.md), (those percentage ranges unverified), and burr height is used as an indicator of tool wear (Wikipedia). Practical outline tolerance for ordinary blanked knife parts is commonly quoted around a tenth of a millimetre (unverified for knife work specifically). Where better is needed the part can be *shaved* afterwards, which Wikipedia gives as capable of about 0.025 mm, or fine blanked instead.

Thickness is set by the strip, not the press, so a blanked blade is only as flat and even as the coil it came from; production lines then [surface or double-disc grind](Double-Disc%20and%20Surface%20Grinding.md) to final thickness.

## Throughput and batch behaviour

Blanking is a set-up-then-run process. Changing a die takes time, so it suits long runs of the same part. Once running it is hard to beat: hundreds of parts a minute from a progressive die versus minutes per part for laser or waterjet. Swiss Army Knife layer tools, [Liners](../Hardware/Liners.md), [backsprings](../Hardware/Springs.md), [wire and stamped clips](../Handles/Pocket%20Clips.md), [Washers](../Mechanisms/Pivots%20and%20Actions/Washers.md) and similar small flat parts are classic blanked items even in otherwise laser-cut knives.

## Capital and tooling cost (approximate)

Rough orders of magnitude only (approximate, not from a single source): a simple blanking die for one knife blade may cost in the low thousands of US dollars; progressive dies for complex multitool parts run to tens of thousands; automatic presses with coil feed run from tens to hundreds of thousands. The economics only work at volumes in the many thousands per design.

## What goes wrong

- Burrs and die roll that must be ground or tumbled away.
- Edge cracking in harder or poorly annealed steel.
- Die wear causing creeping dimensions and rising burr (burr height is used as a tool-wear indicator).
- Slug pulling and misfeeds that scrap parts or damage dies.

## Who uses it

Swiss and German pocket knife and cutlery factories, Scandinavian makers of carbon and Sandvik-steel knives, traditional slip-joint makers, Chinese mass-market factories in [Yangjiang](../Culture/Places/Yangjiang.md), and multitool makers for internal parts. Premium modern folder makers use it for small hardware but blank their blades by [Laser Cutting](Laser%20Cutting.md), [Waterjet Cutting](Waterjet%20Cutting.md) or [Wire EDM](Wire%20EDM.md).

## See also
- [Fine Blanking](Fine%20Blanking.md)
- [Knife Manufacturing Overview](Knife%20Manufacturing%20Overview.md)
- [Stock Removal](Stock%20Removal.md)
- [Multitool Steel and Materials](../Multitools/Multitool%20Steel%20and%20Materials.md)

## Sources
- https://en.wikipedia.org/wiki/Blanking_and_piercing : blanking process, die roll, burr, shaving accuracy, fine blanking comparison
- https://transa.ch/en/blog/leisure-time/swiss-pocket-knife-victorinox/ : Victorinox factory report, punching from 3 mm strip at 300 to 500 parts per minute
- https://www.ammoland.com/2021/12/benchmade-knives-story-of-success-and-factory-tour : Benchmade tour, steel too hard to stamp so laser cut
- https://www.omax.com/learn/waterjet-cutting-compared : comparison table rating punch press accuracy "fair" and unsuitable for hardened or brittle material
- https://en.wikipedia.org/wiki/Knifemaking : production shops stamp thin low-alloy sheet, cut harder materials by waterjet or laser
