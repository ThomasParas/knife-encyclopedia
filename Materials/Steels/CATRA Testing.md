---
type: topic
area: steels
tags: [steel, testing, edge-retention, catra]
aliases: [CATRA, CATRA Edge Retention Test, TCC]
researched: 2026-12
---
# CATRA Testing

CATRA testing is the standard machine test for slicing [Edge Retention](Edge%20Retention.md). The machine and the method come from CATRA, the Cutlery and Allied Trades Research Association, a British cutlery industry research body. The machine pulls a knife edge back and forth through a stack of test card impregnated with silica (sand) under a fixed load and records how much card is cut. Because the conditions are fixed and repeatable, CATRA results let steels, hardnesses and edge angles be compared far more cleanly than hand cutting tests.

## How it works

As described by Knife Steel Nerds, a typical plain-edge test runs 60 cutting strokes at a 50 newton load and 50 mm per second through card containing 5 percent silica, taking about 15 minutes. Two numbers are usually reported:
- **Initial cutting performance**: how much card the first strokes cut, a measure of initial sharpness and geometry.
- **Total card cut (TCC)**: the sum over all strokes, in millimetres, used as the edge retention figure.

The test is associated with the international cutlery standard ISO 8442-5 (unverified in the sources opened for this note). Mills and knife companies have run their own CATRA tests for marketing for decades; Böhler-Uddeholm and Latrobe both published CATRA data for M390 and 20CV, often expressed relative to [440C](440C.md) as 100.

## The Knife Steel Nerds dataset

From about 2018, [Larrin Thomas](Larrin%20Thomas.md) began publishing CATRA results with every variable that matters recorded: same knife shape, 15 degrees per side edge, sharpened on a 400 grit CBN stone, measured hardness. Some key findings:
- Edge angle dominated: in a [154CM](154CM.md) and [CPM 154](CPM%20154.md) study, a 20 degree inclusive edge cut over 1,000 mm, a 56 degree edge under 100 mm.
- Hardness, carbide volume and carbide type explained most of the remaining variation, leading to a predictive equation for TCC.
- Across steels at standard geometry, results range from under 300 mm (simple low-alloy steels such as [8670](8670.md)) to about 1,150 mm ([CPM Rex 121](CPM%20Rex%20121.md) at 70 HRC).
- Mill marketing data for [M390](M390.md) were somewhat higher than Knife Steel Nerds' own results for the same steel, which the author considered more reliable.
- Production knives tested on CATRA showed edge angle predicting performance strongly enough to mask steel and heat treatment differences (the "Quantified Knife Project" referred to by Knife Steel Nerds).

## Strengths and limits

Strengths:
- Repeatable, controlled, quantitative; good for isolating one variable.
- Correlates reasonably with rope-cutting tests (R squared roughly 0.5 to 0.84 across three enthusiast datasets).

Limits:
- It measures abrasive wear in slicing. It does not measure chipping, rolling, push cutting, or performance in cardboard with staples or in wood.
- Results depend heavily on edge angle and sharpening; comparing numbers from different sources with different set-ups is unsafe.
- High-carbide steels can rank well on CATRA while chipping at thin edges in real use, a point raised repeatedly by users.
- The machine is expensive and rare, so most data come from a few sources, notably Knife Steel Nerds and mill marketing departments.

## Why it changed the conversation

Before public CATRA data, edge retention claims rested on manufacturer marketing and hand rope tests (see [Community Steel Testing](Community%20Steel%20Testing.md)). Systematic CATRA data showed both that steels genuinely differ, sometimes by several times, and that geometry routinely outweighs those differences. Both findings undermined simple tier lists; see [Steel Tier Lists and Their Problems](Steel%20Tier%20Lists%20and%20Their%20Problems.md).

## See also
- [Edge Retention](Edge%20Retention.md)
- [Cut Tests and Rope Cutting](../../Culture/After%20the%20Internet/Cut%20Tests%20and%20Rope%20Cutting.md)
- [Sharpness Testing](../../Grinds%20and%20Edges/Sharpness%20Testing.md)

## Sources
- https://knifesteelnerds.com/2018/06/18/maximizing-edge-retention/ : CATRA machine description, parameters and edge angle study
- https://knifesteelnerds.com/2021/10/19/knife-steels-rated-by-a-metallurgist-toughness-edge-retention-and-corrosion-resistance/ : standard test set-up and prediction equation
- https://knifesteelnerds.com/2019/02/11/can-catra-predict-rope-cutting-performance/ : CATRA versus rope cutting
- https://knifesteelnerds.com/2020/06/01/m390-steel-history-and-properties-and-20cv-and-204p/ : mill CATRA marketing data
- https://knifesteelnerds.com/2025/03/24/factory-vs-custom-heat-treating-of-knives/ : production knives, Quantified Knife Project
- https://knifesteelnerds.com/2026/02/23/knife-steel-can-you-tell-the-difference/ : range of CATRA results
