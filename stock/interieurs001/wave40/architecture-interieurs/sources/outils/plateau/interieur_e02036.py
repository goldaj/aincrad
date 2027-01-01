"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02036'
SCENE='E02036'
ROW={'origin': 'E02036', 'entrance_id': '102036', 'model': 'Cite2', 'sx': '0.775000005', 'sy': '0.935657918', 'sz': '0.999137959', 'shell_width': '12.896000082', 'shell_depth': '10.231172704', 'ground_storey_height': '3.771637069', 'upper_storey_height': '2.909896126', 'storeys': '2', 'door_width': '1.751500011', 'door_height': '2.565574012', 'door_local_x': '0.000000000', 'threshold_x': '2469.740771179', 'threshold_z': '1767.863899841', 'outward_x': '0.092023005', 'outward_z': '0.995756881'}
PROFILE=['Salle des essais de sonnettes', 'Salle des essais de sonnettes', 'occupants partagent formes et graphique', 'salle_des_essais_de_sonnettes', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bell:candlestand']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
