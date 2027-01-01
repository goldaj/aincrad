"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04214'
SCENE='E04214'
ROW={'origin': 'E04214', 'entrance_id': '104214', 'model': 'Cite10', 'sx': '1.333333372', 'sy': '0.947927713', 'sz': '1.091379257', 'shell_width': '22.186667311', 'shell_depth': '11.175723588', 'ground_storey_height': '3.821096613', 'upper_storey_height': '2.948055189', 'storeys': '2', 'door_width': '3.013333421', 'door_height': '2.599217790', 'door_local_x': '0.000000000', 'threshold_x': '3158.407496643', 'threshold_z': '2191.842172852', 'outward_x': '-0.304698064', 'outward_z': '0.952448996'}
PROFILE=['Maison des modèles de ponts', 'Maison des modèles de ponts', 'occupants partagent maquette et plans', 'maison_des_modèles_de_ponts', 'maquette', 'effets', 'plans', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bridge:measure']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
