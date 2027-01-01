"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02495'
SCENE='E02495'
ROW={'origin': 'E02495', 'entrance_id': '102495', 'model': 'Cite3', 'sx': '1.324999966', 'sy': '1.029256225', 'sz': '1.027586235', 'shell_width': '22.047999436', 'shell_depth': '10.522483046', 'ground_storey_height': '3.696059103', 'upper_storey_height': '3.200986859', 'storeys': '3', 'door_width': '2.994499923', 'door_height': '2.822220568', 'door_local_x': '0.000000000', 'threshold_x': '4236.782289581', 'threshold_z': '1841.260207520', 'outward_x': '0.405301158', 'outward_z': '-0.914183226'}
PROFILE=['Maison des collections de petites pierres', 'Maison des collections de petites pierres', 'occupants partagent graphique et formes', 'maison_des_collections_de_petites_pierres', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:tilemodel:beadtray']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
