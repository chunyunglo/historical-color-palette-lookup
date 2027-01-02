# Historical Color Palette Lookup

Historical Color Palette Lookup returns named historical colours (Roman, Japanese, Viking, Regency, Victorian, Islamic and more) with hex codes, RGB, period, material and context, for US$0.002 per lookup. Use it as a historical colour name to hex converter, a period-accurate palette finder or a nearest-historical-colour matcher.

## What you can do (colour name lookup, period colour finder, hex to historical name)

- Search by colour name: `Tyrian purple`, `indigo`, `sakura`.
- Search by keyword or culture: `roman`, `toxic`, `kimono`.
- Match a hex code to the nearest historical colours: `#66023C`.
- List a whole culture palette: query `*` with a culture.

## Input

```json
{"query": "Tyrian purple", "culture": "any", "limit": 5}
```

- `query` (required): name, keyword, a hex code starting with `#` (#RRGGBB or #RGB), or `*` to list the culture. Max 100 characters.
- `culture`: `any`, `japan`, `ancient-rome`, `ancient-egypt`, `norse-viking`, `medieval-byzantine`, `georgian-regency`, `victorian`, `islamic`.
- `limit`: 1 to 50 (default 5).

## Output

```json
{"status":"ok","query":"Tyrian purple","name":"Tyrian purple","nameNative":null,"hex":"#66023C","rgb":"rgb(102, 2, 60)","culture":"ancient-rome","period":"Antiquity (Roman and Phoenician)","material":"Murex sea-snail dye","context":"Costly reddish purple reserved for emperors and senators.","matchType":"name","distance":null}
```

`status` is `ok` or `not_found` (one row with empty fields when nothing matches). `matchType` is `name`, `keyword`, `nearestHex` or `list`. `distance` is the CIE Lab colour difference (only for hex searches; lower is closer). Invalid input fails with a clear error message.

## For AI agents (MCP)

Copy-paste input:

```json
{"query": "#2E5090", "culture": "any", "limit": 3}
```

One call is one lookup and costs US$0.002. Check `status` first: `not_found` means the archive has no match, not that the call failed.

## Pricing

US$0.002 per lookup (one call, any number of result rows up to 50).

## Limits

- The built-in archive is a compact curated set of about 50 colours across 8 cultures, not a complete historical record.
- Hex values are representative modern screen approximations of historical dyes and pigments, not measured samples. Use them for design and writing inspiration, not conservation work.
- No network access is used; results are deterministic.

## Credits

No upstream open-source project is wrapped. The archive was compiled for this Actor from general public knowledge, using well-known reference values for several named colours. It is not affiliated with Colour Memory or any other colour archive service. Colour distance uses the standard sRGB to CIE Lab conversion (D65).


---
**Hosted version:** [Apify Store](https://apify.com/chun_yung_lo/historical-color-palette-lookup) · **Docs:** [https://chunyunglo.github.io/afw-tools/historical-color-palette-lookup/](https://chunyunglo.github.io/afw-tools/historical-color-palette-lookup/)
