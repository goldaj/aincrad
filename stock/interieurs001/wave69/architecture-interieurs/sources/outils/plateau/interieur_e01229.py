"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01229'
SCENE='E01229'
ROW={'origin': 'E01229', 'entrance_id': '101229', 'model': 'Cite1', 'sx': '0.794999984', 'sy': '1.116899133', 'sz': '1.201724113', 'shell_width': '13.228799736', 'shell_depth': '12.305654920', 'ground_storey_height': '4.173852059', 'upper_storey_height': '3.473556303', 'storeys': '3', 'door_width': '1.796699964', 'door_height': '3.062537422', 'door_local_x': '0.000000000', 'threshold_x': '3290.519541321', 'threshold_z': '1596.534202271', 'outward_x': '-0.528290147', 'outward_z': '0.849063908'}
PROFILE=['Atelier des signaux tissés de quartier', 'Atelier des signaux tissés de quartier', 'occupants partagent formes et carte', 'atelier_des_signaux_tissés_de_quartier', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:bell:weavepanel']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
