---
type: topic
area: steels
tags: [steel, corrosion, stainless, testing]
aliases: [Rust Resistance, Stain Resistance]
researched: 2026-12
---
# Corrosion Resistance

Corrosion resistance is a steel's ability to resist rust and pitting. For knives it matters for food prep, salt water, sweaty pocket carry and neglected storage. It is the property most directly governed by chemistry, but heat treatment can move it surprisingly far, and "stainless" is a range rather than a yes-or-no label.

## How stainless steel resists rust

Chromium dissolved in the steel forms a thin, self-healing chromium oxide (passive) film. Only chromium in solution counts: chromium tied up in carbides does nothing for rust resistance and leaves chromium-depleted zones around each carbide where pits can start. A classic study shows corrosion rates falling as chromium rises to about 12 percent; sources variously give 10.5, 11 or 12 percent as the "stainless" threshold, and resistance keeps improving beyond it. Molybdenum strengthens the passive film and improves pitting resistance. Nitrogen-alloyed steels get hardness from nitrogen rather than carbon, leaving more chromium free.

Knife Steel Nerds' estimates of chromium in solution illustrate the spread:
- [Vanax](Vanax.md) and [LC200N](LC200N.md): over 14 percent; extremely corrosion resistant.
- [Elmax](Elmax.md): about 11.5 percent.
- [CPM MagnaCut](CPM%20MagnaCut.md): about 11 percent, but performs above that because it has no chromium carbides (its carbides are vanadium and niobium).
- [CPM 154](CPM%20154.md): about 9.5 percent, rescued by about 4 percent molybdenum.
- [ZDP-189](ZDP-189.md): about 8.6 percent; very hard but not truly stainless despite 20 percent total chromium.
- [D2](D2.md): about 7.7 percent; "semi-stainless".

## Heat treatment effects

- Higher austenitising temperatures dissolve more chromium carbide, putting more chromium in solution.
- Slow quenching (as in heavily loaded vacuum furnaces) can precipitate carbides and reduce corrosion resistance.
- **Tempering is the big one.** A low temper (around 200 degrees C, 400 degrees F) preserves corrosion resistance. A high temper in the secondary hardening range (above about 400 degrees C, peaking near 500 degrees C) precipitates chromium-rich carbides and sharply reduces it. Many industrial heat treaters temper stainless at 510 to 565 degrees C for convenience (coatings, grinding tolerance). In Knife Steel Nerds testing, Vanax tempered low showed no rust after 24 hours of 1 percent salt spray, while Vanax tempered high rusted significantly. This is a large, under-appreciated reason why the same steel can rust in one brand's knife and not another's.
- Cryo can raise hardness without changing corrosion resistance.

## Testing

The best-known knife-specific dataset is Knife Steel Nerds': heat-treated coupons finished to about 400 grit, sprayed with distilled water, then 1 percent and 3.5 percent salt water. Only Vanax and LC200N were rust-free at 3.5 percent, with MagnaCut close. [M390](M390.md) outperformed [CPM S30V](CPM%20S30V.md), [CPM S35VN](CPM%20S35VN.md), [CPM S90V](CPM%20S90V.md) and [SG2](SG2.md) at 1 percent; [CTS-XHP](CTS-XHP.md) performed poorly. Knife Steel Nerds itself cautions against salt-spray testing knives as an everyday guide, since salt water is close to the harshest environment a knife sees.

Fully rustproof options for divers and sailors include [H1](H1.md) and [H2](H2.md) (precipitation-hardening, essentially non-rusting), LC200N and Vanax, and non-steel options such as [Titanium Blades](../Blade%20Alternatives/Titanium%20Blades.md) or [Cobalt Alloys (Stellite and Talonite)](../Blade%20Alternatives/Cobalt%20Alloys%20%28Stellite%20and%20Talonite%29.md).

## The hardness trade-off

Across steels, more corrosion resistant steels generally reach lower maximum hardness, because chromium lowers the martensite start temperature. Within one steel, hardness and corrosion resistance are not directly linked: a fast quench, cryo and a low temper can give both high hardness and maximum corrosion resistance. Steels that break the trend do so with molybdenum, by avoiding chromium carbides, or with high total carbide volume.

## Practical points
- Finish matters: polished surfaces resist rust better than rough ones; coatings protect until they wear.
- Carbon steels develop patina, a stable oxide that offers some protection; see [Stainless versus Carbon Steel](Stainless%20versus%20Carbon%20Steel.md).
- Many "rust" complaints about stainless knives trace to high tempering or poor finish, not to the steel grade.

## See also
- [Steel Composition and Alloying Elements](Steel%20Composition%20and%20Alloying%20Elements.md)
- [Heat Treatment](Heat%20Treatment.md)

## Sources
- https://knifesteelnerds.com/2025/07/14/corrosion-resistance-vs-hardness-in-knife-steels/ : chromium in solution, tempering effects and salt spray results
- https://knifesteelnerds.com/2021/10/19/knife-steels-rated-by-a-metallurgist-toughness-edge-retention-and-corrosion-resistance/ : corrosion test method and results at 3.5 percent salt
- https://knifesteelnerds.com/2020/06/01/m390-steel-history-and-properties-and-20cv-and-204p/ : M390 corrosion comparison
- https://knifesteelnerds.com/2019/07/29/xhp-steel-history-and-properties/ : XHP corrosion
- https://knifesteelnerds.com/2025/03/24/factory-vs-custom-heat-treating-of-knives/ : commercial high tempering and its effect
