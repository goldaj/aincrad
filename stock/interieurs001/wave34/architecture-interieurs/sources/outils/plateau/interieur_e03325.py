"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03325'
SCENE='E03325'
ROW={'origin': 'E03325', 'entrance_id': '103325', 'model': 'Cite5', 'sx': '0.846111117', 'sy': '1.052206755', 'sz': '1.099137895', 'shell_width': '14.079288994', 'shell_depth': '11.255172041', 'ground_storey_height': '3.932096642', 'upper_storey_height': '3.272363007', 'storeys': '3', 'door_width': '1.912211125', 'door_height': '2.885150921', 'door_local_x': '0.000000000', 'threshold_x': '1371.344548492', 'threshold_z': '2010.010836182', 'outward_x': '-0.377679189', 'outward_z': '0.925936515'}
PROFILE=['Salle des modèles de passerelles', 'Salle des modèles de passerelles', 'occupants partagent maquette et carte', 'salle_des_modèles_de_passerelles', 'maquette', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:bridge:routeboard']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
