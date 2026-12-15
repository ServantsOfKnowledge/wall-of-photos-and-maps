"""Hand-picked list of photo archives and map collections for the Wall. Writes data/photomaps.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or building level. Event months are the usual month; `when` is only set where a dated
announcement was checked. Ongoing ways to take part have no month.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

OPEN = E('Open to researchers', 'open')
MUSEUM = E('Open to visitors', 'open')
ONLINE = E('Browse the collection online', 'online')
TALKS = E('Exhibitions and talks', 'exhibition')

A = [
 # South Asia
 ('soi', 'Survey of India', 'survey', 'Dehradun', 'India', SA, 30.3165, 78.0322, 1767, 'https://surveyofindia.gov.in',
  'India’s national mapping agency, which ran the Great Trigonometrical Survey; its headquarters and map records are in Dehradun.', [OPEN, E('Topographic maps online', 'online')]),
 ('natmo', 'National Atlas and Thematic Mapping Organisation', 'survey', 'Kolkata', 'India', SA, 22.5800, 88.4200, 1956, 'https://natmo.gov.in',
  'India’s national atlas makers, who draw thematic maps of the country’s people, land and resources.', [OPEN]),
 ('deendayal', 'Raja Deen Dayal Collection, IGNCA', 'photo', 'New Delhi', 'India', SA, 28.6150, 77.2140, None, 'https://ignca.gov.in',
  'Glass-plate negatives by Lala Deen Dayal, court photographer to the Nizam of Hyderabad, kept by the Indira Gandhi National Centre for the Arts.', [OPEN, TALKS]),
 ('photo-division', 'Photo Division, Ministry of Information and Broadcasting', 'photo', 'New Delhi', 'India', SA, 28.6200, 77.2300, None, None,
  'The Government of India’s own photographers, whose archive follows the country’s public life since independence.', [OPEN]),
 ('alkazi', 'Alkazi Foundation for the Arts', 'photo', 'New Delhi', 'India', SA, 28.5500, 77.2000, None, 'https://alkazifoundation.org',
  'Ebrahim Alkazi’s collection of early photographs of South Asia, from the 1850s on, shown in exhibitions and books.', [TALKS]),
 ('museo-camera', 'Museo Camera', 'museum', 'Gurugram', 'India', SA, 28.4595, 77.0266, 2017, 'https://www.museocamera.org',
  'A museum of cameras and photography started by the photographer Aditya Arya, from wooden box cameras to digital.', [MUSEUM, E('Photography workshops and walks', 'exhibition')]),
 ('map-blr', 'Museum of Art & Photography (MAP)', 'museum', 'Bengaluru', 'India', SA, 12.9757, 77.5995, 2023, 'https://map-india.org',
  'A museum on Kasturba Road with a large collection of Indian photography from the nineteenth century on, beside art, textiles and popular culture.', [MUSEUM, ONLINE]),
 ('drik', 'Drik Picture Library', 'photo', 'Dhaka', 'Bangladesh', SA, 23.7500, 90.3700, 1989, 'https://www.drik.net',
  'A picture agency and archive started by the photographer Shahidul Alam, which also runs the Chobi Mela photography festival.', [E('Chobi Mela, the international photography festival', 'festival')]),
 ('npl', 'Nepal Picture Library', 'digital', 'Lalitpur', 'Nepal', SA, 27.6700, 85.3200, 2011, 'https://nepalpicturelibrary.org',
  'A digital archive of Nepal’s photographs, gathered from family albums and old studios by photo.circle.', [ONLINE, E('Share a family photograph', 'volunteer'), E('Photo Kathmandu festival', 'festival')]),
 ('sl-survey', 'Survey Department of Sri Lanka', 'survey', 'Colombo', 'Sri Lanka', SA, 6.9000, 79.8700, 1800, 'https://www.survey.gov.lk',
  'One of Sri Lanka’s oldest government departments, mapping the island since 1800.', [OPEN]),
 # East and Southeast Asia
 ('topmuseum', 'Tokyo Photographic Art Museum', 'museum', 'Tokyo', 'Japan', EA, 35.6413, 139.7130, 1990, 'https://topmuseum.jp',
  'Japan’s public museum of photography and moving images, in Yebisu Garden Place.', [MUSEUM]),
 ('gsi', 'Geospatial Information Authority of Japan', 'survey', 'Tsukuba', 'Japan', EA, 36.1037, 140.0861, None, 'https://www.gsi.go.jp',
  'Japan’s national survey, with the Science Museum of Map and Survey on its Tsukuba campus.', [MUSEUM]),
 ('three-shadows', 'Three Shadows Photography Art Centre', 'museum', 'Beijing', 'China', EA, 40.0000, 116.4900, 2007, None,
  'A centre for photography in Caochangdi, started by the photographers RongRong and inri.', [MUSEUM, TALKS]),
 # Europe
 ('niepce', 'Musée Nicéphore Niépce', 'museum', 'Chalon-sur-Saône', 'France', EU, 46.7808, 4.8530, 1972, 'https://www.museeniepce.com',
  'A museum of photography in the home town of Nicéphore Niépce, who made the first lasting photograph.', [MUSEUM]),
 ('kahn', 'Musée départemental Albert-Kahn', 'photo', 'Boulogne-Billancourt', 'France', EU, 48.8406, 2.2290, None, 'https://albert-kahn.hauts-de-seine.fr',
  'The banker Albert Kahn’s Archives of the Planet, a colour record of the world before and after the First World War, with his gardens.', [MUSEUM, ONLINE]),
 ('bnf-maps', 'BnF Maps and Plans Department', 'map', 'Paris', 'France', EU, 48.8677, 2.3389, None, 'https://www.bnf.fr',
  'One of the world’s great map collections, in the national library of France, with portolan charts, atlases and globes.', [OPEN, E('Gallica: maps online', 'online', u='https://gallica.bnf.fr')]),
 ('bl-maps', 'British Library Map Collection', 'map', 'London', 'United Kingdom', EU, 51.5299, -0.1277, None, 'https://www.bl.uk',
  'Millions of maps, atlases and globes, from medieval world maps to the King’s Topographical Collection.', [OPEN, ONLINE]),
 ('rgs', 'Royal Geographical Society', 'map', 'London', 'United Kingdom', EU, 51.5013, -0.1749, 1830, 'https://www.rgs.org',
  'The society of explorers in Kensington, with a great map room and the photographs brought back from its expeditions.', [OPEN, TALKS]),
 ('os', 'Ordnance Survey', 'survey', 'Southampton', 'United Kingdom', EU, 50.9380, -1.4710, 1791, 'https://www.ordnancesurvey.co.uk',
  'Great Britain’s national mapping agency, started in 1791 to map the south coast.', [E('Maps and open map data online', 'online')]),
 ('fox-talbot', 'Fox Talbot Museum', 'museum', 'Lacock', 'United Kingdom', EU, 51.4150, -2.1170, 1975, 'https://www.nationaltrust.org.uk/visit/wiltshire/lacock',
  'A museum of the beginnings of photography at Lacock Abbey, home of William Henry Fox Talbot.', [MUSEUM]),
 ('winterthur', 'Fotomuseum Winterthur', 'museum', 'Winterthur', 'Switzerland', EU, 47.4930, 8.7120, 1993, 'https://www.fotomuseum.ch',
  'A museum of photography in a former factory, beside the Swiss Foundation for Photography.', [MUSEUM]),
 ('elysee', 'Photo Elysée', 'museum', 'Lausanne', 'Switzerland', EU, 46.5079, 6.6244, 1985, 'https://elysee.ch',
  'The photography museum of the canton of Vaud, now in the Plateforme 10 arts quarter by Lausanne station.', [MUSEUM]),
 ('nfm', 'Nederlands Fotomuseum', 'museum', 'Rotterdam', 'Netherlands', EU, 51.9070, 4.4870, None, 'https://www.nederlandsfotomuseum.nl',
  'The national photography museum of the Netherlands, which keeps the archives of many Dutch photographers.', [MUSEUM]),
 ('charleroi', 'Musée de la Photographie à Charleroi', 'museum', 'Charleroi', 'Belgium', EU, 50.4200, 4.4300, 1987, 'https://www.museephoto.be',
  'A large museum of photography in a former Carmelite monastery near Charleroi.', [MUSEUM]),
 ('onb-globes', 'Globe Museum, Austrian National Library', 'map', 'Vienna', 'Austria', EU, 48.2085, 16.3667, 1956, 'https://www.onb.ac.at',
  'A museum devoted to globes, beside the map department of Austria’s national library.', [MUSEUM]),
 ('sbb-maps', 'Staatsbibliothek zu Berlin, Map Department', 'map', 'Berlin', 'Germany', EU, 52.5070, 13.3700, None, 'https://staatsbibliothek-berlin.de',
  'One of the largest map collections in the German-speaking world, at the state library on Potsdamer Straße.', [OPEN]),
 ('vatican-maps', 'Gallery of Maps, Vatican Museums', 'map', 'Vatican City', 'Vatican City', EU, 41.9065, 12.4536, 1580, 'https://www.museivaticani.va',
  'A long gallery whose walls are painted with maps of the regions of Italy, designed by the cosmographer Ignazio Danti.', [MUSEUM]),
 ('alinari', 'Alinari Archives', 'photo', 'Florence', 'Italy', EU, 43.7700, 11.2500, 1852, None,
  'The archive of the Fratelli Alinari, one of the oldest photography firms in the world, now kept by a public foundation.', [ONLINE]),
 ('ign-es', 'Instituto Geográfico Nacional', 'survey', 'Madrid', 'Spain', EU, 40.4440, -3.7130, 1870, 'https://www.ign.es',
  'Spain’s national geographic institute, with an old map library and a collection of historic instruments.', [OPEN, E('Maps and aerial photographs online', 'online')]),
 ('icgc', 'Institut Cartogràfic i Geològic de Catalunya', 'survey', 'Barcelona', 'Spain', EU, 41.3700, 2.1530, 1982, 'https://www.icgc.cat',
  'Catalonia’s mapping institute on Montjuïc, home of the Cartoteca de Catalunya, a public map library.', [OPEN, ONLINE]),
 ('cpf', 'Centro Português de Fotografia', 'museum', 'Porto', 'Portugal', EU, 41.1450, -8.6160, 1997, None,
  'Portugal’s national photography centre, in the old Relação prison in Porto, with a collection of cameras.', [MUSEUM]),
 # North America
 ('eastman', 'George Eastman Museum', 'museum', 'Rochester', 'United States', NA, 43.1525, -77.5800, 1947, 'https://www.eastman.org',
  'One of the oldest museums of photography and film, in the house of George Eastman, founder of Kodak.', [MUSEUM, ONLINE]),
 ('loc-maps', 'Library of Congress Geography and Map Division', 'map', 'Washington', 'United States', NA, 38.8868, -77.0047, 1897, 'https://www.loc.gov/maps',
  'Possibly the largest map collection in the world, open to anyone in the Madison Building.', [OPEN, ONLINE]),
 ('rumsey', 'David Rumsey Map Center', 'digital', 'Stanford', 'United States', NA, 37.4270, -122.1670, 2016, 'https://www.davidrumsey.com',
  'David Rumsey’s map collection, given to Stanford, with a very large part of it scanned and free to look at online.', [ONLINE, E('Visit the map centre at Stanford', 'open')]),
 ('osher', 'Osher Map Library', 'map', 'Portland', 'United States', NA, 43.6620, -70.2770, 1994, 'https://oshermaps.org',
  'A map library at the University of Southern Maine, with exhibitions for schools and the public.', [MUSEUM, ONLINE]),
 ('ccp', 'Center for Creative Photography', 'photo', 'Tucson', 'United States', NA, 32.2340, -110.9470, 1975, 'https://ccp.arizona.edu',
  'An archive of American photographers at the University of Arizona, co-founded by Ansel Adams.', [OPEN, TALKS]),
 ('icp', 'International Center of Photography', 'museum', 'New York', 'United States', NA, 40.7220, -73.9900, 1974, 'https://www.icp.org',
  'A museum and school of photography started by Cornell Capa.', [MUSEUM, E('Classes in photography', 'volunteer')]),
 ('usgs', 'U.S. Geological Survey', 'survey', 'Reston', 'United States', NA, 38.9470, -77.3670, 1879, 'https://www.usgs.gov',
  'The United States’ survey of land, water and maps, whose topographic maps cover the whole country.', [E('Download historical topographic maps', 'online')]),
 # Latin America
 ('fototeca', 'Fototeca Nacional del INAH', 'photo', 'Pachuca', 'Mexico', LA, 20.1250, -98.7330, 1976, None,
  'Mexico’s national photo archive, in a former convent in Pachuca, with nearly a million images.', [OPEN, TALKS]),
 ('ims', 'Instituto Moreira Salles', 'photo', 'Rio de Janeiro', 'Brazil', LA, -22.9800, -43.2420, 1992, 'https://ims.com.br',
  'A cultural institute that keeps some of Brazil’s great photography collections, from Marc Ferrez’s nineteenth-century views on.', [MUSEUM, ONLINE]),
 ('chambi', 'Martín Chambi Archive', 'studio', 'Cusco', 'Peru', LA, -13.5170, -71.9790, None, None,
  'The studio negatives of Martín Chambi, the Quechua photographer of Cusco and the Andes, kept by his family.', [TALKS]),
 # Africa and the Middle East
 ('aif', 'Arab Image Foundation', 'photo', 'Beirut', 'Lebanon', AF, 33.8938, 35.5018, 1997, 'https://arabimagefoundation.org',
  'Photographs from family albums and studios across the Arab world, collected by photographers and artists in Beirut.', [ONLINE]),
 # Oceania
 ('nla-maps', 'National Library of Australia Maps', 'map', 'Canberra', 'Australia', OC, -35.2966, 149.1295, None, 'https://www.nla.gov.au',
  'Australia’s national map collection, from Dutch charts of the coast to aerial photographs.', [OPEN, E('Trove: maps and photographs online', 'online', u='https://trove.nla.gov.au')]),
]

# Run by a government, public university or public body; everything else is private (foundations, trusts, families, non-profits, companies).
GOV = {'soi', 'natmo', 'deendayal', 'photo-division', 'sl-survey', 'topmuseum', 'gsi', 'niepce', 'kahn', 'bnf-maps', 'bl-maps', 'os', 'elysee', 'onb-globes',
       'sbb-maps', 'vatican-maps', 'alinari', 'ign-es', 'icgc', 'cpf', 'loc-maps', 'osher', 'ccp', 'usgs', 'fototeca', 'nla-maps'}

# Days for photographs and maps everywhere.
DAYS = [
 E('Wiki Loves Earth: photograph nature for Wikipedia', 'day', 5, None, 'https://wikilovesearth.org'),
 E('World Photography Day (19 August)', 'day', 8),
 E('Wiki Loves Monuments: photograph a monument for Wikipedia', 'day', 9, None, 'https://www.wikilovesmonuments.org'),
 E('World Day for Audiovisual Heritage (27 October)', 'day', 10),
 E('GIS Day (third Wednesday of November)', 'day', 11),
 E('Map your street on OpenStreetMap', 'day', None, None, 'https://www.openstreetmap.org'),
]

# One thing each place keeps that a visitor would not expect: shown on the Treasures deck, Archive of the day and the back of each card.
TREASURE = {
    'soi': 'The records of the Great Trigonometrical Survey, which worked out the height of Everest.',
    'kahn': 'Some 72,000 autochromes, early colour photographs taken in about fifty countries between 1909 and 1931.',
    'loc-maps': 'The 1507 Waldseemüller world map, the first to use the name America.',
    'vatican-maps': 'Forty painted maps of Italy, frescoed along one gallery in the 1580s.',
    'fox-talbot': 'The oriel window of Lacock Abbey: Talbot’s 1835 negative of it is the oldest camera negative known.',
    'bnf-maps': 'The two great Coronelli globes, made for Louis XIV, each about four metres across.',
    'onb-globes': 'Hundreds of globes of the earth, the sky and the moon, made before 1850.',
    'ccp': 'Ansel Adams’ own archive of negatives, prints and letters.',
    'fototeca': 'The Casasola archive: the Mexican Revolution as its press photographers saw it.',
    'deendayal': 'The Nizam’s Hyderabad and the princely India of the 1880s and 1890s, on glass plates.',
}

APPROX = {'natmo': 'city', 'photo-division': 'city', 'alkazi': 'city', 'museo-camera': 'city', 'drik': 'city', 'npl': 'city', 'sl-survey': 'city',
          'three-shadows': 'city', 'nfm': 'city', 'charleroi': 'city', 'alinari': 'city', 'chambi': 'city', 'fototeca': 'city', 'cpf': 'city'}

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    assert not (set(APPROX) - set(ids)), set(APPROX) - set(ids)
    kinds = {'photo', 'studio', 'museum', 'map', 'survey', 'digital'}  # = KINDS in app.js
    for r in rows:
        assert r['kind'] in kinds, r['id']
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'photomaps': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'photo and map archives', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/photomaps.json')
