"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03552'
SCENE='E03552'
ROW={'origin': 'E03552', 'entrance_id': '103552', 'model': 'Cite10', 'sx': '0.993888914', 'sy': '1.019890070', 'sz': '1.134482755', 'shell_width': '16.538311532', 'shell_depth': '11.617103411', 'ground_storey_height': '4.111176872', 'upper_storey_height': '3.171858118', 'storeys': '2', 'door_width': '2.246188946', 'door_height': '2.796538572', 'door_local_x': '0.000000000', 'threshold_x': '2550.009228210', 'threshold_z': '2050.558943787', 'outward_x': '-0.652627525', 'outward_z': '-0.757678899'}
PROFILE=['Salle des registres des échanges', 'Salle des registres des échanges', 'occupants partagent volumes et formes', 'salle_des_registres_des_échanges', 'volumes', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:ledgeropen:scale']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
