"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02349'
SCENE='E02349'
ROW={'origin': 'E02349', 'entrance_id': '102349', 'model': 'Cite7', 'sx': '0.898888884', 'sy': '0.952475548', 'sz': '1.150862079', 'shell_width': '14.957511035', 'shell_depth': '11.784827686', 'ground_storey_height': '3.420339692', 'upper_storey_height': '2.962198954', 'storeys': '3', 'door_width': '2.031488879', 'door_height': '2.611687952', 'door_local_x': '0.000000000', 'threshold_x': '1236.488808899', 'threshold_z': '1815.051449585', 'outward_x': '0.680337247', 'outward_z': '-0.732899195'}
PROFILE=['Atelier des décors de poteries en bandes', 'Atelier des décors de poteries en bandes', 'occupants partagent formes et graphique', 'atelier_des_décors_de_poteries_en_bandes', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:braidframe:bottle']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
