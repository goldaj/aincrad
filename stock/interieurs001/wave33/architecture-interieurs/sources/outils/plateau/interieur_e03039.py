"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03039'
SCENE='E03039'
ROW={'origin': 'E03039', 'entrance_id': '103039', 'model': 'Cite9', 'sx': '1.134999944', 'sy': '1.109308481', 'sz': '1.133620631', 'shell_width': '18.886399075', 'shell_depth': '11.608275262', 'ground_storey_height': '4.145485794', 'upper_storey_height': '3.449949377', 'storeys': '3', 'door_width': '2.565099874', 'door_height': '3.041723855', 'door_local_x': '0.000000000', 'threshold_x': '3547.914975204', 'threshold_z': '1953.793212280', 'outward_x': '0.155917303', 'outward_z': '0.987770112'}
PROFILE=['Atelier des modèles de poutres', 'Atelier des modèles de poutres', 'occupants partagent maquette et formes', 'atelier_des_modèles_de_poutres', 'maquette', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bridge:moulding']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
