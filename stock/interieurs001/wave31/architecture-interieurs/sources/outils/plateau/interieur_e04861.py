"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04861'
SCENE='E04861'
ROW={'origin': 'E04861', 'entrance_id': '104861', 'model': 'Cite3', 'sx': '1.362222221', 'sy': '1.059033632', 'sz': '0.995689628', 'shell_width': '22.667377749', 'shell_depth': '10.195861793', 'ground_storey_height': '3.802989774', 'upper_storey_height': '3.293594596', 'storeys': '3', 'door_width': '3.078622218', 'door_height': '2.903870220', 'door_local_x': '0.000000000', 'threshold_x': '4146.864626770', 'threshold_z': '2287.643024292', 'outward_x': '-0.177600042', 'outward_z': '-0.984102751'}
PROFILE=['Atelier des petits modèles tressés', 'Atelier des petits modèles tressés', 'occupants partagent textile et maquette', 'atelier_des_petits_modèles_tressés', 'textile', 'effets', 'maquette', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:weavepanel:modelarch']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
