"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04216'
SCENE='E04216'
ROW={'origin': 'E04216', 'entrance_id': '104216', 'model': 'Cite7', 'sx': '1.412222194', 'sy': '1.033158183', 'sz': '0.900862062', 'shell_width': '23.499377312', 'shell_depth': '9.224827515', 'ground_storey_height': '3.710071036', 'upper_storey_height': '3.213121949', 'storeys': '3', 'door_width': '3.191622159', 'door_height': '2.832919738', 'door_local_x': '0.000000000', 'threshold_x': '3219.621543579', 'threshold_z': '2191.148793030', 'outward_x': '-0.279326308', 'outward_z': '0.960196237'}
PROFILE=['Salle des relevés de passage', 'Salle des relevés de passage', 'occupants partagent carte et graphique', 'salle_des_relevés_de_passage', 'carte', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:bridge:tilemodel']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
