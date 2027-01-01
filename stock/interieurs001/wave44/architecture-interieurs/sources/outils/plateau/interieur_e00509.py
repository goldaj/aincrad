"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00509'
SCENE='E00509'
ROW={'origin': 'E00509', 'entrance_id': '100509', 'model': 'Cite2', 'sx': '1.187222236', 'sy': '0.973818362', 'sz': '1.032758598', 'shell_width': '19.755378008', 'shell_depth': '10.575448040', 'ground_storey_height': '3.925461816', 'upper_storey_height': '3.028575105', 'storeys': '2', 'door_width': '2.683122254', 'door_height': '2.670209948', 'door_local_x': '0.000000000', 'threshold_x': '1729.657889099', 'threshold_z': '1391.055090027', 'outward_x': '-0.611250802', 'outward_z': '-0.791436957'}
PROFILE=["Salle des jeux d'adresse de voyage", "Salle des jeux d'adresse de voyage", 'occupants partagent jetons et carte', "salle_des_jeux_d'adresse_de_voyage", 'jetons', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:gameboard:bridge']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
