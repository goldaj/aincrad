"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04222'
SCENE='E04222'
ROW={'origin': 'E04222', 'entrance_id': '104222', 'model': 'Cite4', 'sx': '1.126111099', 'sy': '1.070976257', 'sz': '0.869827612', 'shell_width': '18.738488686', 'shell_depth': '8.907034745', 'ground_storey_height': '4.100768089', 'upper_storey_height': '3.330736160', 'storeys': '2', 'door_width': '2.545011084', 'door_height': '2.936616898', 'door_local_x': '0.000000000', 'threshold_x': '2439.283923340', 'threshold_z': '2191.035648499', 'outward_x': '-0.639036371', 'outward_z': '0.769176519'}
PROFILE=['Salle des outils de coiffure', 'Salle des outils de coiffure', 'occupants partagent formes et textile', 'salle_des_outils_de_coiffure', 'formes', 'effets', 'textile', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:comb:shuttle']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
