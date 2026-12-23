---
type: topic
area: manufacturing
tags: [manufacturing, edm, precision, cnc]
aliases: [Wire-Cut EDM, Wire Electrical Discharge Machining, WEDM]
researched: 2026-12
---
# Wire EDM

Wire electrical discharge machining cuts conductive metal with a thin, electrically charged wire that never touches the part: thousands of sparks per second erode a narrow path while deionised water flushes the debris away. It is the most accurate of the profile-cutting methods used in knifemaking and the only one that cuts fully hardened steel to final size with almost no cutting force. It is slow and relatively expensive per part, so it is used for precision features rather than bulk blanking.

## What the machine is

A CNC machine with a wire (usually 0.25 mm brass, sometimes coated or as fine as 0.02 mm) running between two guides through the workpiece, submerged in or flushed with deionised water. The wire feeds continuously from a spool so worn wire is constantly replaced. The upper guide can move independently to cut tapers. Wire-cut EDM arose in the 1960s for making dies from hardened steel; the first CNC machines appeared in the mid-1970s (Wikipedia).

## What it can and cannot do

**Can:**
- Hold tolerances of about ±0.01 mm as standard, ±0.005 mm with several skim passes and ±0.002 mm on stabilised parts in temperature-controlled rooms (Unionfab). Machine guides are accurate to around 0.004 mm (Wikipedia). OMAX's comparison table gives ±0.0025 mm.
- Cut hardened tool steel, carbide and titanium, so blades can be cut after [heat treatment](Production%20Heat%20Treatment.md), avoiding distortion of features.
- Produce sharp internal corners (limited only by wire radius), clean square walls and fine finishes (Ra down to about 0.8 µm).
- Cut stacks of plates in one pass (up to about 300 mm thick).

**Cannot, or not well:**
- Cut non-conductive materials ([G-10](../Materials/Handles/G-10.md), [Carbon Fibre](../Materials/Handles/Carbon%20Fibre.md) laminates, plastics, wood).
- Cut quickly: area cut rates are measured in square inches or a few thousand square millimetres per hour; OMAX puts it at 5 to 10 times slower than waterjet.
- Leave an untouched surface: the arc leaves a thin *recast layer* and possible residual tensile stress at the cut face; low-energy finishing passes minimise it (Wikipedia).

## Where it matters in knives

- **Lock geometry:** the lock face of a blade tang, detent tracks and stop-pin pockets, where hundredths of a millimetre decide [lockup](../Mechanisms/Locks/Lock%20Rock%20and%20Blade%20Play.md) and [stick](../Mechanisms/Locks/Lock%20Stick.md).
- **Hardened parts:** cutting hardened [Lock Bar Inserts](../Hardware/Lock%20Bar%20Inserts.md), [stops](../Hardware/Stop%20Pins%20and%20Internal%20Stops.md) and precision springs.
- **Tooling:** most blanking dies, fixtures and injection mould inserts used in knife factories are themselves cut by wire EDM.
- **High-end custom and mid-tech folders:** some makers wire-cut whole blades and frames from hardened stock for accuracy; how many do so is unclear and claims should be checked case by case (unverified).

## Throughput and cost

A single blade profile may take tens of minutes (approximate), compared with seconds for a laser. Machines are commonly priced from around a hundred thousand US dollars upward (approximate, not sourced). Running costs are dominated by wire consumption, filters and resin for the deionised water, and machine time. Per-part cost is rated "medium", above laser and plasma (Unionfab).

## What goes wrong

Wire breaks from poor flushing or excessive speed, taper on thick stacks, corner rounding from wire vibration, and dimension drift with temperature.

## See also
- [Laser Cutting](Laser%20Cutting.md)
- [Waterjet Cutting](Waterjet%20Cutting.md)
- [Tolerances](Tolerances.md)
- [CNC Machining](CNC%20Machining.md)

## Sources
- https://en.wikipedia.org/wiki/Electrical_discharge_machining : wire-cut principle, wire sizes, kerf, guide accuracy, recast layer, history, tool and die use
- https://www.unionfab.com/blog/2023/10/wire-edm : tolerance tiers, surface finish, materials, limits, relative cost
- https://www.omax.com/learn/waterjet-cutting-compared : wire EDM accuracy and speed relative to waterjet and laser
- https://www.bladeforums.com/threads/is-there-really-a-practical-difference-between-laser-and-waterjet-cutting.1918651 : makers mentioning EDM for folder precision
