"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02138'
SCENE='E02138'
ROW={'origin': 'E02138', 'entrance_id': '102138', 'model': 'Cite6', 'sx': '0.892222236', 'sy': '0.971300066', 'sz': '0.855172388', 'shell_width': '14.846578002', 'shell_depth': '8.756965255', 'ground_storey_height': '3.915310564', 'upper_storey_height': '3.020743204', 'storeys': '2', 'door_width': '2.016422253', 'door_height': '2.663304780', 'door_local_x': '0.000000000', 'threshold_x': '2112.857371674', 'threshold_z': '1776.037527771', 'outward_x': '0.483587948', 'outward_z': '-0.875295776'}
PROFILE=['Atelier des reliefs de boiserie', 'Atelier des reliefs de boiserie', 'occupants partagent graphique et formes', 'atelier_des_reliefs_de_boiserie', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:tilemodel:braidframe']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
