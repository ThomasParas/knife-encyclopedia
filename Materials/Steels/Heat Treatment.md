---
type: topic
area: steels
tags: [steel, heat-treatment, metallurgy]
aliases: [Heat Treat, HT, Hardening and Tempering]
researched: 2026-12
---
# Heat Treatment

Heat treatment is the sequence of heating and cooling that turns soft, machinable steel into a hard, usable blade. It decides where a given steel lands within its potential: hardness, toughness, corrosion resistance and how easily it takes an edge. It is why the "same steel" can perform differently from one maker to another, and it is surrounded by more folklore than any other part of knifemaking.

## The steps

**1. Austenitising.** The blade is heated to a temperature where the steel becomes austenite, typically somewhere between about 790 and 1230 degrees C (1450 to 2250 degrees F) depending on the steel, and held so that carbon and alloy from the carbides dissolve into the matrix. Higher temperatures put more carbon in solution (more potential hardness, and in stainless more chromium in solution for corrosion resistance) but also grow grains and leave more retained austenite after quenching. Temperature matters far more than time; under-soaking is a more common error than over-soaking. High-alloy steels are wrapped in stainless foil or heated in vacuum or salt to prevent scale and decarburisation.

**2. Quenching.** Rapid cooling turns austenite into martensite. Low-alloy steels such as [1095](1095.md), [O1](O1.md) and [52100](52100.md) need water or oil (and low-hardenability steels like 1095 need a fast oil); air-hardening steels such as [A2](A2.md), [D2](D2.md), [440C](440C.md), [CPM S30V](CPM%20S30V.md) and [CPM MagnaCut](CPM%20MagnaCut.md) harden in still air or gas, and custom makers often clamp them between aluminium plates ("plate quenching") for speed and flatness. Too slow a quench costs hardness and toughness and, in stainless, corrosion resistance.

**3. Dealing with retained austenite.** Some austenite does not transform at room temperature, more so with high carbon, high alloy and high austenitising temperatures. It is soft, can lower yield strength, makes burrs hard to remove, and can later transform and change dimensions. A cold treatment (freezer, dry ice or liquid nitrogen) immediately after the quench converts much of it; see [Cryogenic Treatment](Cryogenic%20Treatment.md).

**4. Tempering.** As-quenched martensite is brittle. Reheating, usually twice for one to two hours, relieves stress and trades some hardness for toughness. Most knife steels are tempered around 150 to 250 degrees C (300 to 480 degrees F). High-alloy and high-speed steels can instead be tempered around 500 to 560 degrees C, where secondary hardening occurs; this "high temper" is convenient for industry and for coatings but reduces corrosion resistance in stainless steels and often reduces toughness.

Forged blades also need normalising, grain refinement and annealing beforehand; poorly controlled forge heating was repeatedly linked to low toughness in Knife Steel Nerds testing.

## Why the same steel varies between makers

- **Hardness target.** Factory knives are often run softer than a steel's sweet spot for easier grinding, fewer warranty breakages or easier sharpening. [14C28N](14C28N.md) is frequently cited as being run too soft in production.
- **Austenitising temperature.** A higher temperature can raise hardness but cut toughness; datasheets sometimes recommend temperatures aimed at tooling, not knives.
- **Quench speed.** Large, fully loaded vacuum furnaces with 2 bar gas quenches cool more slowly than plate quenching a single blade. In MagnaCut testing a 2 bar quench gave 0.5 to 1 HRC less than plate quenching, and a 10 bar quench gave better toughness than 2 bar. Low-molybdenum steels such as [AEB-L](AEB-L.md) and 14C28N are especially sensitive.
- **Furnace uniformity.** A loaded furnace can vary 20 to 30 degrees F between centre and corners.
- **Cryo or not, and when.** Industrial treaters often place cryo between tempers to avoid cracking, which reduces its effect.
- **Tempering choice.** High versus low temper changes corrosion resistance dramatically; see [Corrosion Resistance](Corrosion%20Resistance.md).

Knife Steel Nerds' summary of factory versus custom heat treatment is a useful corrective: a competent heat treatment gets roughly 90 to 95 percent of a steel's potential; well-optimised custom treatments typically add 10 to 20 percent on some properties; the biggest differences come from mistakes. In a CATRA comparison of factory and custom knives, the custom knives' advantage came mainly from thinner edges, not heat treatment. The myth that a backyard smith has a secret heat treatment no one can match is, in this view, false.

## Famous heat treaters

- [Paul Bos](Paul%20Bos.md): ran a commercial heat treating firm, set up and later ran heat treatment for [Buck Knives](../../Brands%20and%20Makers/North%20America/Buck%20Knives.md), and gave his name to Buck's "Bos heat treat"; his service continues at Buck under his trainee Paul Farner.
- Peters' Heat Treating: a commercial vacuum heat treater used by many custom makers and the source of the commercially treated samples in several Knife Steel Nerds tests (its MagnaCut used a 2 bar gas quench).
- Production companies either heat treat in house or use contractors; see [Production Heat Treatment](../../Manufacturing/Production%20Heat%20Treatment.md), [Vacuum Furnaces](../../Manufacturing/Vacuum%20Furnaces.md) and [Salt Bath Heat Treatment](../../Manufacturing/Salt%20Bath%20Heat%20Treatment.md). Brand claims about a proprietary heat treatment are rarely backed by published data.

## Myths, briefly
Knife Steel Nerds' list of heat treating myths includes: that heat treatment is the most important factor (geometry probably is); that some steels "need" cryo; that cryo improves toughness (it generally does not); that simple steels are easier to heat treat (they are easier without equipment, but more sensitive to overheating); that a file test checks hardness; and that softer blades are more flexible.

## See also
- [Hardness and the Rockwell Scale](Hardness%20and%20the%20Rockwell%20Scale.md)
- [Cryogenic Treatment](Cryogenic%20Treatment.md)
- [Tempering and Straightening](../../Manufacturing/Tempering%20and%20Straightening.md)
- [Hardness Testing in Production](../../Manufacturing/Hardness%20Testing%20in%20Production.md)

## Sources
- https://knifesteelnerds.com/2024/09/17/introduction-to-knife-steel-heat-treating-from-a-metallurgist/ : steps, temperatures, quenching and tempering
- https://knifesteelnerds.com/2025/03/24/factory-vs-custom-heat-treating-of-knives/ : factory versus custom differences, quench pressures, Paul Bos and Peters' Heat Treating
- https://knifesteelnerds.com/2020/07/13/13-myths-about-heat-treating-knives/ : heat treating myths
- https://knifesteelnerds.com/2025/07/14/corrosion-resistance-vs-hardness-in-knife-steels/ : tempering and corrosion
- https://smkw.com/knife-101-paul-bos : Paul Bos and Buck heat treatment
