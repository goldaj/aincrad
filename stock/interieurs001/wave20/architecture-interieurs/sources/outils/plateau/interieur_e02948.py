"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e02948'
SCENE='E02948'
ROW={'origin': 'E02948', 'entrance_id': '102948', 'model': 'Cite8', 'sx': '1.122222233', 'sy': '1.058601141', 'sz': '0.905172429', 'shell_width': '18.673777951', 'shell_depth': '9.268965677', 'ground_storey_height': '4.053383769', 'upper_storey_height': '3.292249548', 'storeys': '2', 'door_width': '2.536222246', 'door_height': '2.902684329', 'door_local_x': '0.000000000', 'threshold_x': '3540.628386154', 'threshold_z': '1925.174245605', 'outward_x': '-0.205350199', 'outward_z': '-0.978688559'}
PROFILE=['Cercle des ornements textiles', 'Cercle des ornements textiles', 'voisins préparent motifs de broderie et fils', 'ornements_textiles', 'textile', 'effets', 'formes', '574b41', '988776', '9a7567', 'e5dcc9', '463b33', 'framed:embroidery:shuttle']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
