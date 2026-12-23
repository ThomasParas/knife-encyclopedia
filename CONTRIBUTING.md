# Contributing

Corrections and additions are welcome as issues or pull requests.

## Rules

1. **Own words only.** Never copy passages from a source. At most one short attributed phrase (under 15 words) where the exact wording matters.
2. **Accuracy over volume.** Only state what a source you opened supports. Give both versions where sources disagree, label folklore and marketing as such, and write `(unverified)` rather than guess.
3. **Date time-sensitive facts**, for example `(as of December 2026)`.
4. **Every factual note ends with `## Sources`**: the URLs used, each with a few words saying what it is. Prefer primary sources.
5. **No images.** Link to pages instead.
6. **British spelling** in prose; keep names and trademarks as their owners spell them.

## File names and links

- One note per topic. The file name is its title, in Title Case and unique across the repository.
- Link with standard Markdown and a relative path, encoding spaces as `%20`: `[drop point](../Blades/Drop%20Point.md)`.
- Add new notes to [INDEX](INDEX.md) and to their area's index note.

Before opening a pull request, run:

```bash
python3 scripts/check.py
```

## Frontmatter

Every note starts with YAML frontmatter. Use only these `type` values:

| type | used for |
|---|---|
| `index` | area overview / map of content notes |
| `topic` | a concept, technique, style, process or cultural subject |
| `mechanism` | a lock, deployment method, pivot system or action |
| `steel` | an individual blade steel or steel family |
| `material` | any non-steel material, a hardware component, or a finish |
| `brand` | a company: production brand, OEM, mill, retailer, parts maker |
| `maker` | an individual person: custom maker, designer, metallurgist, reviewer |
| `product` | a specific knife, multitool or product line |
| `place` | a cutlery centre or region |
| `term` | a glossary entry |
| `timeline` | a timeline note |
| `legal` | trademark, patent, trade dress and law notes |
| `meta` | vault documentation |

Common fields (all notes):

```yaml
type: topic
area: blades            # one of: blades, grinds-and-edges, handles, mechanisms, steels, materials, hardware, finishes, multitools, manufacturing, culture, brands, iconic, legal, glossary, timeline, meta
tags: [blade-shape, tactical]   # lowercase-kebab, 2 to 6 tags
aliases: [Drop-point]           # other names people search for; omit if none
researched: 2026-12
```

Extra fields by type. Use exactly these field names; omit a field you cannot establish, or set it to `unverified`. Years are plain numbers.

```yaml
# type: brand
country: USA                 # country of headquarters or origin
city: Oregon City, Oregon
founded: 1988                # year
founders: [Les de Asis]
status: active               # active | defunct | absorbed | revived | dormant
kind: production             # production | oem | mid-tech | custom-shop | multitool | aftermarket | retailer | mill | sharpening | importer
tier: premium                # budget | mid | premium | high-end | custom | mixed
parent: none                 # current owner if any
made_in: [USA]               # where products are made

# type: maker
country: USA
born: 1929                   # omit if unknown
died: 2010                   # omit if living or unknown
active_since: 1954
kind: custom-maker           # custom-maker | designer | metallurgist | reviewer | executive | writer
known_for: [drop point hunter, tapered tang]

# type: steel
class: pm-stainless          # carbon | low-alloy | tool | pm-tool | high-speed | stainless | pm-stainless | nitrogen-stainless | laminate | pattern-welded | other
maker: Crucible Industries   # mill or originator
country: USA
introduced: 2001
process: powder              # ingot | powder | spray-formed | various
hardness: "58-61 HRC"        # typical in production knives
composition: "C 1.45, Cr 14, V 4, Mo 2"   # nominal weight percent, main elements only
edge_retention: high         # low | moderate | high | very-high | extreme   (relative, qualitative)
toughness: moderate          # low | moderate | high | very-high
corrosion_resistance: high   # low | moderate | high | very-high | extreme
ease_of_sharpening: moderate # easy | moderate | hard | very-hard

# type: material
class: handle                # handle | blade | hardware | finish | coating
family: composite            # natural | composite | polymer | metal | ceramic | coating | surface-finish | component

# type: mechanism
kind: lock                   # lock | deployment | pivot | action | carry
inventor: Michael Walker     # as best established; "disputed" or "traditional" where apt
year: 1980
patent: "US 0,000,000"       # the real number as seen on patents.google.com; omit if none or not checked
patent_status: expired       # active | expired | none | unverified

# type: product
brand: Buck Knives
designer: Al Buck
introduced: 1964
kind: folding-knife          # folding-knife | fixed-blade | multitool | pocket-tool | sharpener | other
status: in-production        # in-production | discontinued

# type: place
country: Germany

# type: timeline
period: "1900-1945"
```

## Note body template

```markdown
# Exact Note Title

One short paragraph that says what this is and why it matters.

## (sections that suit the subject)

For a blade shape: Geometry, Strengths, Weaknesses, History and origin, Development, Notable knives.
For a mechanism: How it works, Strengths and weaknesses, History and inventor, Patents, Notable uses, Variants.
For a steel: Composition and how it is made, Properties, Heat treatment, History, Where you find it, Reputation.
For a brand: Overview, History, Known for, Signature models, Design language and mechanisms, Materials, Ownership, Collaborations, Reputation and controversies.
For a maker: Overview, Career, Signature designs, Influence.

## See also

## Sources
- https://example.com/page : what it is
```

Length: main topic notes 400 to 1,200 words; important entities 300 to 800; minor entities and glossary terms 80 to 300. Index notes are real overviews (600 to 1,500 words) that explain the area and link to every note in it, grouped sensibly.
