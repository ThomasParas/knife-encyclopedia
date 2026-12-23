---
type: topic
area: manufacturing
tags: [manufacturing, tolerances, precision, engineering]
aliases: [Manufacturing Tolerances, Tolerance Stack-Up, Precision]
researched: 2026-12
---
# Tolerances

A tolerance is the permitted variation in a dimension. Knives look simple, but a folding knife is a small precision mechanism: pivot hole size, tang thickness, washer thickness, lock face angle and stop position all interact, and the sum of their variations (the **tolerance stack-up**) decides whether a knife has blade play, an off-centre blade, a sticky lock or a gritty action. This note collects typical achievable tolerances by process, with sources, so that a factory can be modelled realistically.

## Typical tolerances by process

| Process | Typical achievable tolerance | Source / note |
|---|---|---|
| [Conventional blanking](Blanking%20and%20Stamping.md) | Fair; roughly ±0.1 mm in ordinary practice | OMAX rates punch press accuracy "fair"; numeric figure approximate, unverified |
| Shaving after blanking | about 0.025 mm | Wikipedia, Blanking and piercing |
| [Fine Blanking](Fine%20Blanking.md) | ±0.008 to ±0.05 mm | Wikipedia |
| [Laser Cutting](Laser%20Cutting.md) | often within 0.025 mm (Wikipedia); job shops often quote ±0.05 to ±0.13 mm | OMAX table ±0.025 mm |
| [Waterjet Cutting](Waterjet%20Cutting.md) | ±0.08 mm average, down to ±0.025 mm (OMAX); accuracy to 0.13 mm, repeatability 0.025 mm (Wikipedia) | Taper under 1 degree |
| [Wire EDM](Wire%20EDM.md) | ±0.01 mm standard, ±0.005 mm with skim passes, ±0.002 mm ultra-precision | Unionfab; OMAX ±0.0025 mm |
| [CNC milling](CNC%20Machining.md) | around ±0.01 to ±0.025 mm on good machines | Approximate, general machining norm |
| [Surface grinding](Double-Disc%20and%20Surface%20Grinding.md) | ±0.002 mm achievable | Wikipedia; Victorinox cites about 0.003 mm for blade flatness grinding (company figure) |
| [Injection Moulding](Injection%20Moulding.md) | about ±0.2 mm on a 25 mm polyethylene part; much tighter with scientific moulding | Wikipedia example |
| [Drop Forging](Drop%20Forging.md) | roughly -0.15/+0.46 mm on a 0.45 kg part | Wikipedia; always ground afterwards |

## Where tolerance matters most in a folder

- **Pivot hole and pivot diameter:** clearance here is felt directly as side-to-side or up-and-down play.
- **Tang thickness versus washers and standoffs:** too thick binds, too thin wobbles; this is why blades are flat ground after heat treatment.
- **Lock face geometry:** a small angle error changes where the lock bar meets the tang (lockup percentage) and whether it sticks or slips.
- **Stop pin position:** decides blade angle when open and whether the lock engages correctly.
- **Handle hole positions:** decide [centring](../Mechanisms/Pivots%20and%20Actions/Blade%20Centring.md).
- **Detent hole and ball:** decide detent strength and flipper feel.

## Stack-up and selective fitting

When each of several parts can vary by a few hundredths, worst cases add up. Factories manage this by tightening the critical tolerances, by machining or EDM-finishing key features after hardening, and by **selective assembly** (sorting parts into size groups and matching them). Mid-tech and custom makers often hand-fit each lock instead.

## What "tight tolerances" means in marketing

"Tight tolerances" is used loosely in knife marketing. Claims rarely give numbers; when they do, check whether they refer to a single process (for example wire EDM) or to the assembled knife. A knife can have very accurate parts and still be poorly tuned.

## See also
- [Fit and Finish](Fit%20and%20Finish.md)
- [Assembly](Assembly.md)
- [Quality Control](Quality%20Control.md)
- [Lock Rock and Blade Play](../Mechanisms/Locks/Lock%20Rock%20and%20Blade%20Play.md)

## Sources
- https://en.wikipedia.org/wiki/Blanking_and_piercing : fine blanking tolerances, shaving accuracy
- https://en.wikipedia.org/wiki/Laser_cutting : laser tolerances
- https://en.wikipedia.org/wiki/Water_jet_cutter : waterjet accuracy, repeatability, taper
- https://www.omax.com/learn/waterjet-cutting-compared : comparison table of accuracy by process
- https://www.unionfab.com/blog/2023/10/wire-edm : wire EDM tolerance tiers
- https://en.wikipedia.org/wiki/Surface_grinding : surface grinding ±0.002 mm
- https://en.wikipedia.org/wiki/Injection_moulding : injection moulding tolerance example
- https://en.wikipedia.org/wiki/Drop_forging : forging tolerances
- https://transa.ch/en/blog/leisure-time/swiss-pocket-knife-victorinox/ : Victorinox 0.003 mm grinding tolerance
