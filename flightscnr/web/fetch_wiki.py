#!/usr/bin/env python3
# Local personal-use import; upstream attribution retained.
from pathlib import Path
import subprocess,tempfile,shutil,json,re,html
import markdown
from optimize_guide_images import optimize_images
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parent/'static'/'guide'; repo='https://github.com/yashmulgaonkar/FlightScnr_Pi'
with tempfile.TemporaryDirectory() as tmp:
 w=Path(tmp)/'wiki'; subprocess.run(['git','clone','--depth','1',repo+'.wiki.git',str(w)],check=True)
 out=root/'wiki'; out.mkdir(exist_ok=True)
 if (w/'assets').exists():
  shutil.copytree(w/'assets',out/'assets',dirs_exist_ok=True)
  for src in (out/'assets'/'images').rglob('*'):
   if src.is_file() and src.suffix.lower() in {'.jpg','.jpeg','.png'}:
    counterpart = src.with_suffix('.webp')
    if counterpart.exists():
     counterpart.unlink()
 pages=[]; previews={k:v for k,v in {'dark': 'wiki/assets/images/features/IMG_3367_carto_darkmap.jpg', 'osm': 'wiki/assets/images/features/IMG_4909_dark_OSM.jpg', 'stadia_dark': 'wiki/assets/images/features/IMG_4910_dark_stadia.jpg', 'black': 'wiki/assets/images/features/IMG_4908_dark_flat.jpg', 'light': 'wiki/assets/images/features/IMG_4911_light_carto.jpg', 'toner': 'wiki/assets/images/features/IMG_4912_light_toner.jpg', 'vfr': 'wiki/assets/images/features/IMG_3411_VFR_map.jpg', 'seamap': 'wiki/assets/images/features/IMG_4917_nautical_seamap.jpg', 'streets': 'wiki/assets/images/features/IMG_4913_street_ESRI.jpg', 'voyager': 'wiki/assets/images/features/IMG_3401_voyager_map.jpg', 'satellite': 'wiki/assets/images/features/IMG_4914_satellite_ESRI.jpg'}.items() if (root/v).is_file()}; labels={'carto dark map':'dark','dark osm basemap':'osm','dark stadia basemap':'stadia_dark','dark flat basemap':'black','light carto basemap':'light','light toner basemap':'toner','faa vfr sectional':'vfr','nautical seamap':'seamap','street esri basemap':'streets','voyager map':'voyager','satellite esri basemap':'satellite','clock and weather':'clock_digital'}
 for f in sorted(w.glob('*.md')):
  if f.name.startswith('_'): continue
  soup=BeautifulSoup(markdown.markdown(re.sub(r'\[\[([^|\]\n]+)(?:\|([^\]\n]+))?\]\]', lambda m: '['+m.group(1)+']('+ (m.group(2) or m.group(1)).replace(' ', '-') +')', f.read_text(encoding="utf-8")),extensions=['tables','fenced_code','toc']), 'html.parser')
  for im in soup.find_all('img'):
   src=im.get('src',''); prefix=repo+'/wiki/'
   if src.startswith(prefix): src=src[len(prefix):]
   src=src.removeprefix('./'); im['src']=src
   if not (out/src).is_file(): im.replace_with(soup.new_string('[Image unavailable offline]')); continue
   key=labels.get(im.get('alt','').lower().strip());
   if f.stem=='Features' and key: previews[key]='wiki/'+src
  for a in soup.find_all('a',href=True):
   h=a['href']; path,sep,anchor=h.partition('#'); name=path.removeprefix(repo+'/wiki/').removesuffix('.md');
   if (w/(name+'.md')).is_file(): a['href']=name+'.html'+sep+anchor
  for tag in soup.find_all(['script','iframe','object','embed','link']): tag.decompose()
  title=f.stem.replace('-',' '); dest=f.stem+'.html'; pages.append({'title':title,'path':'wiki/'+dest})
  (out/dest).write_text('<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="../guide.css"><style>img{max-width:100%;height:auto}table{display:block;overflow:auto}td,th{padding:8px;border:1px solid #456252}pre{overflow:auto}</style><body class="guide-page"><main><p><a href="/guide">← User Guide</a></p>'+str(soup)+'<hr><p>FlightScnr Pi by Yash Mulgaonkar · <a href="'+repo+'/wiki/'+f.stem+'">Original wiki</a> · <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>; third-party assets retain their respective terms. Adapted for offline display.</p></main></body></html>', encoding='utf-8')
 (root/'wiki-pages.json').write_text(json.dumps(pages,indent=2), encoding='utf-8'); (root/'previews.json').write_text(json.dumps(previews,indent=2), encoding='utf-8'); print('Imported',len(pages),'pages; matched previews:',', '.join(previews)); print('Unmatched map styles:',set(labels.values())-set(previews))

# Optimize imported images and rewrite offline references.
optimize_images()
