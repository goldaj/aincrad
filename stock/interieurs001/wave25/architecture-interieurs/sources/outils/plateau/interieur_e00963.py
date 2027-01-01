"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00963'
SCENE='E00963'
ROW={'origin': 'E00963', 'entrance_id': '100963', 'model': 'Cite11', 'sx': '1.010555552', 'sy': '1.150891542', 'sz': '0.993965509', 'shell_width': '16.815644390', 'shell_depth': '10.178206810', 'ground_storey_height': '4.132851529', 'upper_storey_height': '3.579272697', 'storeys': '3', 'door_width': '2.283855548', 'door_height': '3.155744609', 'door_local_x': '0.000000000', 'threshold_x': '3533.142244263', 'threshold_z': '1519.821388550', 'outward_x': '0.529030886', 'outward_z': '-0.848602570'}
PROFILE=['Cercle des tisserands de petits galons', 'Cercle des tisserands de petits galons', 'occupants partagent textile et cordes', 'tisserands_de_petits_galons', 'textile', 'effets', 'cordes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:weavepanel:shuttle']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
