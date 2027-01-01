"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04843'
SCENE='E04843'
ROW={'origin': 'E04843', 'entrance_id': '104843', 'model': 'Cite1', 'sx': '1.160555543', 'sy': '1.085744381', 'sz': '0.937931012', 'shell_width': '19.311644239', 'shell_depth': '9.604413561', 'ground_storey_height': '4.057426752', 'upper_storey_height': '3.376665025', 'storeys': '3', 'door_width': '2.622855528', 'door_height': '2.977111093', 'door_local_x': '0.000000000', 'threshold_x': '783.496677551', 'threshold_z': '2287.162266541', 'outward_x': '0.601117842', 'outward_z': '-0.799160397'}
PROFILE=['Salle des jeux de mémoire', 'Salle des jeux de mémoire', 'occupants partagent jetons et souvenirs', 'salle_des_jeux_de_mémoire', 'jetons', 'effets', 'souvenirs', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:gameboard:memorybox']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
