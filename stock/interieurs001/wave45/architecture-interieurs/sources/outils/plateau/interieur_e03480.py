"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03480'
SCENE='E03480'
ROW={'origin': 'E03480', 'entrance_id': '103480', 'model': 'Cite8', 'sx': '0.854444419', 'sy': '1.059964061', 'sz': '1.012069024', 'shell_width': '14.217955127', 'shell_depth': '10.363586803', 'ground_storey_height': '4.058602389', 'upper_storey_height': '3.296488229', 'storeys': '2', 'door_width': '1.931044386', 'door_height': '2.906421455', 'door_local_x': '0.000000000', 'threshold_x': '1099.207934723', 'threshold_z': '2042.396152954', 'outward_x': '-0.077589098', 'outward_z': '0.996985422'}
PROFILE=['Atelier des plateaux de semis', 'Atelier des plateaux de semis', 'occupants partagent herbier et formes', 'atelier_des_plateaux_de_semis', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:seedbox:gardenlabel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
