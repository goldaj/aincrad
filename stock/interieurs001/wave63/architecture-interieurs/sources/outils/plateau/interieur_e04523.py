"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04523'
SCENE='E04523'
ROW={'origin': 'E04523', 'entrance_id': '104523', 'model': 'Cite8', 'sx': '1.274444449', 'sy': '1.069747567', 'sz': '1.045689661', 'shell_width': '21.206755629', 'shell_depth': '10.707862130', 'ground_storey_height': '4.096063435', 'upper_storey_height': '3.326914934', 'storeys': '2', 'door_width': '2.880244454', 'door_height': '2.933247829', 'door_local_x': '0.000000000', 'threshold_x': '4091.318067627', 'threshold_z': '2233.227200928', 'outward_x': '0.264882989', 'outward_z': '-0.964280562'}
PROFILE=["Salle des moulures de panneaux de jardin d'automne", "Salle des moulures de panneaux de jardin d'automne", 'occupants partagent formes et herbier', "salle_des_moulures_de_panneaux_de_jardin_d'automne", 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:moulding:rake']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
