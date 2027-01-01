"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03979'
SCENE='E03979'
ROW={'origin': 'E03979', 'entrance_id': '103979', 'model': 'Cite1', 'sx': '0.959444419', 'sy': '1.001947165', 'sz': '0.893965533', 'shell_width': '15.965155135', 'shell_depth': '9.154207062', 'ground_storey_height': '3.744276554', 'upper_storey_height': '3.116055682', 'storeys': '3', 'door_width': '2.168344387', 'door_height': '2.747339125', 'door_local_x': '0.000000000', 'threshold_x': '1339.300002747', 'threshold_z': '2142.140550537', 'outward_x': '0.360485267', 'outward_z': '-0.932764907'}
PROFILE=['Atelier des échantillons de teintes végétales', 'Atelier des échantillons de teintes végétales', 'occupants partagent herbier et graphique', 'échantillons_de_teintes_végétales', 'herbier', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:herbariumopen:pigmenttray']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
