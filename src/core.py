import math
import re

_HEX_RE = re.compile(r'^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$')
MAX_QUERY = 100
MAX_LIMIT = 50

CULTURES = {
    'japan': 'japan japanese nippon traditional japanese colours',
    'ancient-rome': 'ancient rome roman pompeii',
    'ancient-egypt': 'ancient egypt egyptian pharaoh',
    'norse-viking': 'norse viking scandinavian',
    'medieval-byzantine': 'medieval byzantine byzantium europe european',
    'georgian-regency': 'georgian regency british 18th century',
    'victorian': 'victorian 19th century british industrial',
    'islamic': 'islamic persian arabic ottoman iznik',
}

_RAW = [
    ('Sakura-iro', '#FEEEED', 'japan', 'Traditional (Heian onward)', 'Cherry blossom tint', 'Pale pink of cherry blossom petals, tied to spring and hanami.'),
    ('Kurenai', '#CB1B45', 'japan', 'Traditional', 'Safflower dye', 'Deep crimson from safflower, a prestigious dye in court dress.'),
    ('Akane-iro', '#B7282E', 'japan', 'Traditional', 'Madder root dye', 'Dark red dyed with madder root.'),
    ('Yamabuki-iro', '#F8B500', 'japan', 'Traditional', 'Kerria flower', 'Golden yellow named after the kerria japonica flower.'),
    ('Ai-iro', '#165E83', 'japan', 'Traditional (popular in Edo)', 'Indigo dye', 'Deep indigo blue, the classic dye of Japanese everyday cloth.'),
    ('Asagi-iro', '#00A3AF', 'japan', 'Traditional', 'Light indigo dye', 'Light blue-green, a pale indigo shade.'),
    ('Fuji-iro', '#BBBCDE', 'japan', 'Traditional', 'Wisteria flower', 'Soft blue-violet of wisteria blossoms.'),
    ('Moegi-iro', '#AACF53', 'japan', 'Traditional', 'Plant dye', 'Yellow-green of budding spring shoots.'),
    ('Shu-iro', '#EB6101', 'japan', 'Traditional', 'Cinnabar pigment', 'Vermilion orange-red used for torii gates and seals.'),
    ('Nezumi-iro', '#949495', 'japan', 'Traditional (Edo)', 'Dye or ink', 'Mouse grey, a favourite muted tone in Edo fashion.'),
    ('Sumi-iro', '#595857', 'japan', 'Traditional', 'Soot ink', 'Ink black-grey of sumi ink used in calligraphy.'),
    ('Tyrian purple', '#66023C', 'ancient-rome', 'Antiquity (Roman and Phoenician)', 'Murex sea-snail dye', 'Costly reddish purple reserved for emperors and senators.'),
    ('Cinnabar', '#E34234', 'ancient-rome', 'Antiquity', 'Mercury sulphide pigment', 'Bright red-orange used in wall paintings; toxic.'),
    ('Pompeian red', '#A8372C', 'ancient-rome', 'Antiquity (1st century)', 'Iron oxide or cinnabar', 'Deep red of wall frescoes at Pompeii.'),
    ('Verdigris', '#43B3AE', 'ancient-rome', 'Antiquity onward', 'Corroded copper pigment', 'Blue-green pigment from copper corrosion.'),
    ('Yellow ochre', '#CC7722', 'ancient-rome', 'Prehistoric onward', 'Iron oxide earth', 'Earth pigment used from cave painting to Roman frescoes.'),
    ('Lead white', '#F4F1E8', 'ancient-rome', 'Antiquity onward', 'Basic lead carbonate', 'Standard white pigment and cosmetic; poisonous.'),
    ('Egyptian blue', '#1034A6', 'ancient-egypt', 'c. 3000 BCE onward', 'Calcium copper silicate', 'Oldest known synthetic pigment, used on tomb paintings.'),
    ('Malachite green', '#2E9E6B', 'ancient-egypt', 'Antiquity', 'Ground malachite', 'Green from a copper carbonate mineral, also used as eye paint.'),
    ('Orpiment', '#E6B422', 'ancient-egypt', 'Antiquity', 'Arsenic sulphide', 'Golden yellow mineral pigment; poisonous.'),
    ('Carnelian red', '#B31B1B', 'ancient-egypt', 'Antiquity', 'Semi-precious stone', 'Red-orange stone popular in Egyptian jewellery.'),
    ('Woad blue', '#4B6A9B', 'norse-viking', 'Iron Age to medieval', 'Isatis tinctoria leaves', 'Blue dye from woad, used across northern Europe before indigo.'),
    ('Madder red', '#A63A3A', 'norse-viking', 'Iron Age to medieval', 'Rubia tinctorum roots', 'Red dye used for textiles in northern Europe.'),
    ('Weld yellow', '#D9C23F', 'norse-viking', 'Iron Age to medieval', 'Reseda luteola plant', 'Yellow dye, often overdyed with woad to make green.'),
    ('Lichen purple', '#7A4B7D', 'norse-viking', 'Iron Age to medieval', 'Orchil lichen dye', 'Purple-red from lichens, a cheaper alternative to Tyrian purple.'),
    ('Red ochre', '#8E3B2B', 'norse-viking', 'Prehistoric onward', 'Iron oxide', 'Earthy red used for paint and ritual objects.'),
    ('Walnut brown', '#5C4033', 'norse-viking', 'Iron Age to medieval', 'Walnut husks', 'Brown dye from walnut husks and bark.'),
    ('Byzantine purple', '#702963', 'medieval-byzantine', 'Byzantine (4th to 15th century)', 'Murex dye', 'Imperial purple of the Byzantine court.'),
    ('Ultramarine', '#120A8F', 'medieval-byzantine', 'Medieval to Renaissance', 'Ground lapis lazuli', 'Intense blue that cost more than gold in medieval painting.'),
    ('Lapis lazuli', '#26619C', 'medieval-byzantine', 'Antiquity onward', 'Lapis lazuli stone', 'Deep blue semi-precious stone, the source of ultramarine.'),
    ('Gold leaf', '#D4AF37', 'medieval-byzantine', 'Antiquity onward', 'Beaten gold', 'Metallic gilding on icons and manuscripts.'),
    ('Carmine', '#960018', 'medieval-byzantine', 'Medieval onward', 'Cochineal or kermes insects', 'Deep red lake pigment made from insects.'),
    ('Saffron', '#F4C430', 'medieval-byzantine', 'Antiquity onward', 'Crocus stigmas', 'Yellow-orange used as dye and manuscript yellow.'),
    ('Prussian blue', '#003153', 'georgian-regency', '1700s onward', 'Iron ferrocyanide', 'First modern synthetic pigment, discovered in Berlin in the early 1700s.'),
    ("Scheele's green", '#478800', 'georgian-regency', '1775 onward', 'Copper arsenite', 'Vivid arsenic-based green used in wallpaper and dyes; toxic.'),
    ('Puce', '#CC8899', 'georgian-regency', 'Late 1700s', 'Dye shade', 'Brownish purple-pink fashionable at the French and British courts.'),
    ('Drab', '#967117', 'georgian-regency', 'Regency', 'Undyed or fawn wool', 'Dull yellow-brown cloth colour of coats and breeches.'),
    ('Nankeen', '#C9A66B', 'georgian-regency', 'Regency', 'Buff cotton cloth', 'Pale yellow-buff cotton cloth from China worn in summer.'),
    ('Indian yellow', '#E3A857', 'georgian-regency', '18th to 19th century', 'Imported pigment', 'Luminous yellow pigment imported from India for painters.'),
    ('Mummy brown', '#8B5E3C', 'georgian-regency', 'Renaissance to 1900s', 'Ground mummies and resin', 'Brown pigment made from ground mummies, used by painters.'),
    ('Mauve', '#E0B0FF', 'victorian', '1856', 'Mauveine aniline dye', 'First widely used synthetic dye, made by William Perkin in 1856.'),
    ('Magenta', '#CA1F7B', 'victorian', '1859', 'Fuchsine aniline dye', 'Aniline dye named after the Battle of Magenta.'),
    ('Emerald green', '#50C878', 'victorian', '1814 onward', 'Copper acetoarsenite (Paris green)', 'Arsenic-based vivid green used in paint and wallpaper; toxic.'),
    ('Gamboge', '#E49B0F', 'victorian', '17th century onward', 'Garcinia tree resin', 'Warm yellow watercolour pigment from resin.'),
    ('Turkey red', '#A2231D', 'victorian', '18th to 19th century', 'Madder dye with mordant', 'Colourfast red cotton dye, key to the textile trade.'),
    ('Persian blue', '#1C39BB', 'islamic', 'Medieval onward', 'Cobalt or lapis glaze', 'Rich blue of glazed tiles in Persian mosques.'),
    ('Turquoise', '#30D5C8', 'islamic', 'Antiquity onward', 'Turquoise stone', 'Blue-green stone and tile glaze, central to Persian art.'),
    ('Islamic green', '#009000', 'islamic', 'Medieval onward', 'Symbolic colour', 'Colour long associated with Islam and its banners.'),
    ('Persian green', '#00A693', 'islamic', 'Medieval onward', 'Glaze', 'Blue-green tile glaze of Persian architecture.'),
    ('Iznik red', '#C8381F', 'islamic', '16th century', 'Armenian bole slip', 'Tomato red of Ottoman Iznik ceramics.'),
]

_JP = {
    'Sakura-iro': '桜色', 'Kurenai': '紅', 'Akane-iro': '茜色', 'Yamabuki-iro': '山吹色',
    'Ai-iro': '藍色', 'Asagi-iro': '浅葱色', 'Fuji-iro': '藤色', 'Moegi-iro': '萌黄色',
    'Shu-iro': '朱色', 'Nezumi-iro': '鼠色', 'Sumi-iro': '墨色',
}


def _norm(s):
    return re.sub(r'[\s\-_]+', ' ', s.lower()).strip()


def _parse_hex(s):
    m = _HEX_RE.match(s)
    if not m:
        return None
    h = m.group(1)
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _lab(rgb):
    def lin(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    def f(t):
        return t ** (1.0 / 3.0) if t > 0.008856 else 7.787 * t + 16.0 / 116.0

    r, g, b = [lin(c) for c in rgb]
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883
    fx, fy, fz = f(x), f(y), f(z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def _build():
    out = []
    for name, hexv, culture, period, material, context in _RAW:
        rgb = _parse_hex(hexv)
        native = _JP.get(name, '')
        blob = _norm(' '.join([name, native, CULTURES[culture], culture, period, material, context]))
        out.append({
            'name': name, 'nameNative': native, 'hex': hexv, 'rgb': rgb, 'lab': _lab(rgb),
            'culture': culture, 'period': period, 'material': material, 'context': context,
            'nameN': _norm(name + ' ' + native), 'blob': blob,
        })
    return out


ENTRIES = _build()


def _row(status, query, e=None, match=None, dist=None):
    row = {
        'status': status, 'query': query, 'name': None, 'nameNative': None, 'hex': None,
        'rgb': None, 'culture': None, 'period': None, 'material': None, 'context': None,
        'matchType': match, 'distance': dist,
    }
    if e is not None:
        row.update({
            'name': e['name'], 'nameNative': e['nameNative'] or None, 'hex': e['hex'],
            'rgb': 'rgb(%d, %d, %d)' % e['rgb'], 'culture': e['culture'], 'period': e['period'],
            'material': e['material'], 'context': e['context'],
        })
    return row


def run(data: dict) -> list[dict]:
    if not isinstance(data, dict):
        raise ValueError('input must be an object')
    query = data.get('query')
    if not isinstance(query, str) or not query.strip():
        raise ValueError('"query" must be a non-empty string')
    query = query.strip()
    if len(query) > MAX_QUERY:
        raise ValueError('"query" is longer than %d characters' % MAX_QUERY)
    culture = data.get('culture', 'any')
    if culture != 'any' and culture not in CULTURES:
        raise ValueError('"culture" must be any or one of: ' + ', '.join(CULTURES))
    limit = data.get('limit', 5)
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= MAX_LIMIT:
        raise ValueError('"limit" must be an integer between 1 and %d' % MAX_LIMIT)

    pool = [e for e in ENTRIES if culture == 'any' or e['culture'] == culture]
    rows = []

    if query.startswith('#'):
        rgb = _parse_hex(query)
        if rgb is None:
            raise ValueError('hex colour must look like #RRGGBB or #RGB')
        target = _lab(rgb)
        scored = []
        for e in pool:
            d = math.sqrt(sum((a - b) ** 2 for a, b in zip(target, e['lab'])))
            scored.append((d, e['name'], e))
        scored.sort(key=lambda t: (t[0], t[1]))
        for d, _, e in scored[:limit]:
            rows.append(_row('ok', query, e, 'nearestHex', round(d, 2)))
    elif query == '*':
        for e in sorted(pool, key=lambda x: x['name'])[:limit]:
            rows.append(_row('ok', query, e, 'list'))
    else:
        q = _norm(query)
        tokens = q.split()
        scored = []
        for e in pool:
            if e['nameN'] == q:
                s, m = 100, 'name'
            elif q in e['nameN']:
                s, m = 80, 'name'
            elif all(t in e['nameN'] for t in tokens):
                s, m = 60, 'name'
            elif all(t in e['blob'] for t in tokens):
                s, m = 30, 'keyword'
            else:
                continue
            scored.append((-s, e['name'], m, e))
        scored.sort(key=lambda t: (t[0], t[1]))
        for _, _, m, e in scored[:limit]:
            rows.append(_row('ok', query, e, m))

    if not rows:
        rows.append(_row('not_found', query))
    return rows
