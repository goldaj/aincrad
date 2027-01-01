"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04080'
SCENE='E04080'
ROW={'origin': 'E04080', 'entrance_id': '104080', 'model': 'Cite10', 'sx': '0.787222207', 'sy': '0.967987955', 'sz': '1.199137958', 'shell_width': '13.099377525', 'shell_depth': '12.279172688', 'ground_storey_height': '3.901959445', 'upper_storey_height': '3.010442539', 'storeys': '2', 'door_width': '1.779122188', 'door_height': '2.654222972', 'door_local_x': '0.000000000', 'threshold_x': '2966.305794830', 'threshold_z': '2158.189172363', 'outward_x': '0.341364048', 'outward_z': '-0.939931161'}
PROFILE=['Atelier des reliefs colorés', 'Atelier des reliefs colorés', 'occupants partagent graphique et formes', 'atelier_des_reliefs_colorés', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:tilemodel:beadtray']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
