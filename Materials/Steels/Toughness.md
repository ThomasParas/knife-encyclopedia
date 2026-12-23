---
type: topic
area: steels
tags: [steel, toughness, testing, chipping]
aliases: [Impact Toughness, Chip Resistance]
researched: 2026-12
---
# Toughness

Toughness is a steel's resistance to cracking and fracture: in a knife, resistance to chipping at the edge and to breaking of the blade or tip. It is distinct from hardness (resistance to deformation) and from strength. A tough steel at a sensible hardness lets a maker use thinner, more acute edges without chipping, which is why toughness matters for slicing knives as well as choppers.

## How it is measured

Metallurgists measure toughness with impact tests, in which a pendulum breaks a standard bar and the absorbed energy is recorded, or with fracture toughness tests on pre-cracked samples. Fracture toughness tests start with a crack, so they miss crack initiation, which is what matters most for chipping at a polished edge. Knife Steel Nerds therefore uses small unnotched Charpy-type specimens, 2.5 x 10 x 55 mm, at least three per condition, reporting absorbed energy in foot-pounds. This test has become the de facto reference dataset for knife steel toughness since about 2018. It measures the steel, not a particular knife's edge, and conventional specimens are much larger than a blade tip, so the chance of a large carbide or inclusion acting as a crack starter differs.

Edge-specific tests exist: pendulum impacts on bevelled edges, Roman Landes's indentation test (see [Edge Stability](Edge%20Stability.md)), and Knife Steel Nerds' own edge impact tests, which found that an [AEB-L](AEB-L.md) edge at 15 degrees per side chipped at about 0.3 ft-lbs and blew out at about 1.4 ft-lbs, while at 25 degrees per side 1.4 ft-lbs caused only a slight ripple. Edge angle is therefore a large part of practical chip resistance.

## What controls toughness

- **Hardness.** Toughness falls as hardness rises, and it falls faster than edge retention rises.
- **Carbide volume and size.** The biggest steel-dependent factor. Carbides are brittle crack starters; more and larger carbides mean less toughness. Carbide hardness has little effect, so steels that use a small amount of very hard vanadium carbide (such as [CPM 3V](CPM%203V.md)) get wear resistance with less toughness penalty.
- **Production route.** [Powder Metallurgy](Powder%20Metallurgy.md) shrinks carbides and raises toughness at a given carbide volume; for example powder [CPM CruWear](CPM%20CruWear.md) and Z-Wear were significantly tougher than conventional CruWear.
- **Heat treatment.** Overheating during austenitising (grain growth, excess carbon in solution) cuts toughness badly: [52100](52100.md) that was overheated in a forge tested at about 7 ft-lbs or less, while a controlled furnace treatment gave about 23 to 28 ft-lbs at 61 to 62 HRC. Slow quenches and some tempering ranges (for example the secondary hardening range for high-alloy steels) also reduce toughness. Retained austenite, impurities and large grain size all hurt.

## Rankings from the data

Knife Steel Nerds' charts plot toughness on a log scale against CATRA edge retention. Broadly:
- **Very high:** low-alloy forging steels such as [8670](8670.md), [5160](5160.md) and [L6](L6.md); tough tool steels such as [CPM 3V](CPM%203V.md) and Z-Tuff.
- **High among stainless:** fine-carbide steels such as [AEB-L](AEB-L.md), [14C28N](14C28N.md) and [Nitro-V](Nitro-V.md), and [LC200N](LC200N.md); [CPM MagnaCut](CPM%20MagnaCut.md) is the toughest of the powder stainless steels.
- **Moderate:** [CPM S35VN](CPM%20S35VN.md), [CPM S30V](CPM%20S30V.md), [8Cr13MoV](8Cr13MoV.md) (better than [440C](440C.md), [VG-10](VG-10.md) and [154CM](154CM.md) in testing).
- **Low:** high-carbide steels such as [M390](M390.md), [CPM S90V](CPM%20S90V.md), [ZDP-189](ZDP-189.md), [CPM Rex 121](CPM%20Rex%20121.md).

Specific examples: AEB-L at 62.2 HRC matched [CPM 154](CPM%20154.md) at 59.8 HRC and at 64 HRC it was tougher than [D2](D2.md), M390 and [Elmax](Elmax.md) at lower hardness. M390's earlier high toughness figures were traced to excess retained austenite from a very high austenitising temperature; retesting at more typical heat treatments gave relatively low toughness.

## Common misunderstandings
- "Stainless is brittle." Old ingot stainless steels with large chromium carbides were, but fine-carbide stainless (AEB-L, 14C28N) is tougher than many carbon tool steels.
- "Rolling means tough, chipping means brittle." Rolling usually means the edge is too soft or too thin for the load.
- "Cryo makes steel tougher." Most studies show cryo slightly reduces toughness at a given condition; see [Cryogenic Treatment](Cryogenic%20Treatment.md).
- "Spine whacks and prying tests measure toughness." They mostly measure geometry and the luck of a single sample; see [Spine Whack Test](../../Culture/After%20the%20Internet/Spine%20Whack%20Test.md) and [Hard-Use and Destruction Testing](../../Culture/After%20the%20Internet/Hard-Use%20and%20Destruction%20Testing.md).

## See also
- [Carbides](Carbides.md)
- [Edge Stability](Edge%20Stability.md)
- [Blade Steel Fundamentals](Blade%20Steel%20Fundamentals.md)

## Sources
- https://knifesteelnerds.com/2021/10/19/knife-steels-rated-by-a-metallurgist-toughness-edge-retention-and-corrosion-resistance/ : test specimen, method and ratings
- https://knifesteelnerds.com/2018/08/13/tests-of-knife-edge-toughness/ : edge toughness tests and factors
- https://knifesteelnerds.com/2026/02/23/knife-steel-can-you-tell-the-difference/ : AEB-L edge impact results
- https://knifesteelnerds.com/2019/03/04/all-about-aeb-l/ : AEB-L toughness comparisons
- https://knifesteelnerds.com/2020/06/01/m390-steel-history-and-properties-and-20cv-and-204p/ : M390 retesting and retained austenite
- https://knifesteelnerds.com/2023/12/17/usa-vs-europe-powder-metallurgy-knife-steels/ : PM versus conventional CruWear
- https://knifesteelnerds.com/2024/01/13/testing-chinese-knife-steel-8cr13mov-8cr14mov/ : 8Cr13MoV toughness ranking
