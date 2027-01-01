"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03740'
SCENE='E03740'
ROW={'origin': 'E03740', 'entrance_id': '103740', 'model': 'Cite5', 'sx': '0.844444456', 'sy': '0.995533288', 'sz': '1.158620716', 'shell_width': '14.051555741', 'shell_depth': '11.864276127', 'ground_storey_height': '3.720307895', 'upper_storey_height': '3.096108524', 'storeys': '3', 'door_width': '1.908444470', 'door_height': '2.729752274', 'door_local_x': '0.000000000', 'threshold_x': '4388.335304413', 'threshold_z': '2094.892757568', 'outward_x': '0.349880397', 'outward_z': '-0.936794378'}
PROFILE=["Bureau des bouteilles pour carnet d'herbes", "Bureau des bouteilles pour carnet d'herbes", 'occupants partagent herbier et lettres', "bureau_des_bouteilles_pour_carnet_d'herbes", 'herbier', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:bottle:herbariumopen']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
