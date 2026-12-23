---
type: topic
area: steels
tags: [steel, metallurgy, alloying]
aliases: [Alloying Elements, Steel Chemistry]
researched: 2026-12
---
# Steel Composition and Alloying Elements

A knife steel's composition, given as weight percent of each element, sets the limits of what heat treatment can achieve: how hard it can get, how much and what kind of carbide it contains, and whether it can resist rust. Composition is a guide, not a verdict. Two steels with similar chemistry can behave differently because of how they were made ([Powder Metallurgy](Powder%20Metallurgy.md) versus ingot) and heat treated, and a datasheet composition says nothing about the edge geometry the maker chose.

## The main elements

**Carbon (C).** The essential hardening element. Carbon dissolved in austenite before the quench becomes the hardness of martensite; carbon beyond what the matrix can hold forms [Carbides](Carbides.md). Simple steels reach near-full hardness at roughly 0.6 percent carbon; more carbon adds carbide (wear resistance) rather than much more matrix hardness. Carbon content alone does not determine hardness, a point that steel ranking articles often get wrong.

**Chromium (Cr).** Adds hardenability at low levels, forms chromium carbides at higher levels (in [D2](D2.md), [440C](440C.md) and many stainless steels), and above roughly 10.5 to 12 percent dissolved in the matrix gives stainless behaviour by forming a passive oxide film. Only the chromium left in solution protects against rust; chromium in carbides does not. Sources differ on the exact stainless threshold (10.5, 11 or 12 percent) and corrosion resistance improves gradually rather than switching on. See [Corrosion Resistance](Corrosion%20Resistance.md).

**Molybdenum (Mo).** Raises hardenability, improves pitting corrosion resistance and resistance to softening on tempering. High-molybdenum stainless such as [154CM](154CM.md) and [CPM 154](CPM%20154.md) (about 4 percent Mo) resists rust better than its chromium-in-solution figure would suggest.

**Vanadium (V).** A strong carbide former. Even small additions (0.1 to 0.3 percent) pin grain size; larger amounts (2 to 10 percent and more) form very hard vanadium carbides that give the high wear resistance of [CPM S30V](CPM%20S30V.md), [CPM S90V](CPM%20S90V.md), [CPM 10V](CPM%2010V.md) and their relatives. In conventional ingot steels, high vanadium produced coarse carbides and poor toughness, which is why high-vanadium knife steels depended on [Powder Metallurgy](Powder%20Metallurgy.md).

**Niobium (Nb).** Forms carbides similar in hardness to vanadium carbide, and unlike vanadium it is not suppressed by high chromium. Used in [CPM S45VN](CPM%20S45VN.md), [CPM MagnaCut](CPM%20MagnaCut.md) and some European steels.

**Tungsten (W).** Forms very hard tungsten carbide when chromium is low (as in [Blue Super](Aogami%20%28Blue%20Paper%20Steel%29.md) and 1.2562), but in steels with roughly 4 percent chromium or more it tends to form softer mixed M6C carbides instead. Important in high-speed steels such as [M2](M2.md).

**Cobalt (Co).** Does not form carbides; used in some steels (for example [VG-10](VG-10.md) and some high-speed steels) to raise tempering resistance and hardness.

**Nitrogen (N).** Behaves like carbon, adding hardness and forming nitrides, but nitrogen-alloyed stainless steels such as [LC200N](LC200N.md) and [Vanax](Vanax.md) use it to get hardness without the chromium carbides that would cost corrosion resistance. Small nitrogen additions appear in [14C28N](14C28N.md), [Nitro-V](Nitro-V.md) and [CPM S30V](CPM%20S30V.md).

**Nickel (Ni).** Adds toughness in low-alloy steels (for example [8670](8670.md) and the bright layer of pattern-welded steel, [15N20](15N20.md)).

**Manganese and silicon.** Present in almost all steels from steelmaking; manganese adds hardenability.

**Phosphorus and sulphur.** Impurities, kept low because they reduce toughness. Oxygen (from oxide inclusions) is a related concern in powder steels.

## Reading a composition

A few quick rules, all approximate:
- Carbon and chromium together decide the carbide volume of a stainless steel; low-carbon stainless (for example [AEB-L](AEB-L.md), about 0.67 C and 13 Cr) has only around 4 to 6 percent fine carbide, while [440C](440C.md) and [CPM 154](CPM%20154.md) have around 16 percent or more.
- Vanadium, niobium and tungsten percentages indicate how much very hard carbide is present, which strongly affects wear resistance and abrasive choice.
- High chromium with low carbon suggests good rust resistance but limited maximum hardness.
- Small amounts of vanadium or niobium are usually there for grain control, not wear resistance.

Knife Steel Nerds has published an empirical equation that predicts [CATRA](CATRA%20Testing.md) edge retention from hardness, edge angle and the volume of each carbide type, which shows why composition alone is insufficient: hardness and angle are in the equation too.

## Common misconceptions
- "More chromium is always better." Beyond what is needed for corrosion resistance, extra chromium mainly forms large, relatively soft carbides and can limit hardness.
- "Vanadium makes a steel tough." Small amounts refine grain; large amounts lower toughness by adding carbide.
- "Same composition means same steel." Production route and heat treatment change the microstructure; conversely, steels of identical composition from different powder producers have tested essentially the same (see [Steel Naming and Equivalents](Steel%20Naming%20and%20Equivalents.md)).

## See also
- [Blade Steel Fundamentals](Blade%20Steel%20Fundamentals.md)
- [Stainless versus Carbon Steel](Stainless%20versus%20Carbon%20Steel.md)

## Sources
- https://knifesteelnerds.com/2019/07/15/carbide-types-in-knife-steels/ : carbide-forming behaviour of Cr, V, Nb, W, Mo and nitrogen
- https://knifesteelnerds.com/2025/07/14/corrosion-resistance-vs-hardness-in-knife-steels/ : chromium in solution, molybdenum and the stainless threshold
- https://knifesteelnerds.com/2018/09/03/ranking-the-steel-ranking-articles/ : common errors about alloying in steel ranking articles
- https://knifesteelnerds.com/2019/03/04/all-about-aeb-l/ : AEB-L composition and carbide volume
- https://knifesteelnerds.com/2021/10/19/knife-steels-rated-by-a-metallurgist-toughness-edge-retention-and-corrosion-resistance/ : CATRA prediction equation
