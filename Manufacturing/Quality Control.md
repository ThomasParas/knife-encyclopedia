---
type: topic
area: manufacturing
tags: [manufacturing, quality-control, inspection, production]
aliases: [QC, Inspection, Quality Assurance]
researched: 2026-12
---
# Quality Control

Quality control (QC) is the set of checks that keeps bad blades, handles and finished knives from reaching customers. In the knife world the phrase is also used informally by buyers and reviewers ("QC issues") to mean any visible flaw or functional defect in a new knife. Because enthusiasts inspect knives minutely and share photos online, QC lapses have outsized effects on brand reputation (see [How Reviewers Changed Manufacturers](../Culture/After%20the%20Internet/How%20Reviewers%20Changed%20Manufacturers.md)).

## Checkpoints in a typical factory

| Stage | Typical checks |
|---|---|
| Incoming steel and materials | Mill certificate, chemistry verification (handheld XRF cannot read carbon, so LIBS is preferred for carbon checks before blades are formed; Thermo Fisher blog via search, unverified), sheet thickness, handle material grade |
| Blanks | Profile and hole positions against gauges or vision systems; scrapped if out of tolerance (Benchmade's process includes measuring blanks and scrapping failures, per a search summary of the AmmoLand tour; unverified in the text read) |
| Heat treatment | [Hardness tests](Hardness%20Testing%20in%20Production.md) on samples per load; visual check for warping and cracks |
| Grinding | Thickness, bevel symmetry, plunge lines, burn marks |
| Finishing and coating | Colour and coverage, adhesion, cosmetic flaws |
| Assembly | [Centring](../Mechanisms/Pivots%20and%20Actions/Blade%20Centring.md), lockup, [blade play](../Mechanisms/Locks/Lock%20Rock%20and%20Blade%20Play.md), [detent](../Mechanisms/Pivots%20and%20Actions/Detent.md), action |
| Final | Sharpness, function, cosmetic inspection, packaging; Benchmade describes a final inspector checking every knife for sharpness and function (AmmoLand), Victorinox describes filtering out knives with minor flaws (Transa) |

## Methods

- **Go/no-go gauges** and fixtures for holes and profiles.
- **Coordinate measuring machines (CMM)** and optical comparators for first-article inspection of new batches.
- **Vision systems** for automated profile checks (larger factories).
- **Statistical process control:** measuring samples and tracking trends to catch tool wear before parts go out of tolerance.
- **Functional tests:** lock engagement under load, flick tests, sharpness tests on paper or media.
- **Lock testing** on samples for new designs (see [Lock Strength and Lock Testing](../Mechanisms/Locks/Lock%20Strength%20and%20Lock%20Testing.md)).

## Seconds and blems

Knives with cosmetic flaws are sold by some brands as "seconds" or "blems" at a discount, scrapped, or reworked. Policies differ; some brands never sell seconds to protect reputation and pricing.

## Trade-offs

Every extra inspection costs labour. Budget knives are often checked on samples rather than individually; premium and mid-tech knives are individually handled and tuned. Strict cosmetic standards raise scrap rates and price. Buyers' tolerance differs by price point: an off-centre blade on a cheap knife is accepted, on a premium knife it becomes a warranty claim.

## See also
- [Fit and Finish](Fit%20and%20Finish.md)
- [Tolerances](Tolerances.md)
- [Warranty and Service](Warranty%20and%20Service.md)
- [Assembly](Assembly.md)

## Sources
- https://www.ammoland.com/2021/12/benchmade-knives-story-of-success-and-factory-tour : final inspection of every knife for sharpness and function
- https://transa.ch/en/blog/leisure-time/swiss-pocket-knife-victorinox/ : quality control filtering knives with minor flaws
- https://knifesteelnerds.com/2025/03/24/factory-vs-custom-heat-treating-of-knives/ : hardness testing as heat treaters' main QC measurement
- https://en.wikipedia.org/wiki/Rockwell_scale : hardness test method
