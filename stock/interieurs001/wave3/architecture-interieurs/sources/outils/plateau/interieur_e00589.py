"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e00589'
SCENE='E00589'
ROW={'origin': 'E00589', 'entrance_id': '100589', 'model': 'Cite2', 'sx': '0.720555580', 'sy': '0.977225721', 'sz': '1.170689668', 'shell_width': '11.990044857', 'shell_depth': '11.987862205', 'ground_storey_height': '3.939196881', 'upper_storey_height': '3.039171992', 'storeys': '2', 'door_width': '1.628455612', 'door_height': '2.679552927', 'door_local_x': '0.000000000', 'threshold_x': '2394.995682373', 'threshold_z': '1424.404242859', 'outward_x': '-0.552955340', 'outward_z': '0.833210893'}
PROFILE=['Foyer des voyageurs au long cours', 'Voyageurs au long cours', 'famille qui garde cartes et souvenirs de route', 'bagages_jumeles', 'sacs', 'coffres', 'manuscrit', '62493c', 'a98761', '67748a', 'e7d8b7', '946653', 'cabinet']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
