"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04345'
SCENE='E04345'
ROW={'origin': 'E04345', 'entrance_id': '104345', 'model': 'Cite3', 'sx': '1.381666712', 'sy': '1.014591575', 'sz': '1.149999996', 'shell_width': '22.990934091', 'shell_depth': '11.775999958', 'ground_storey_height': '3.643398345', 'upper_storey_height': '3.155379797', 'storeys': '3', 'door_width': '3.122566770', 'door_height': '2.782010098', 'door_local_x': '0.000000000', 'threshold_x': '2080.145708008', 'threshold_z': '2204.641267090', 'outward_x': '-0.488164311', 'outward_z': '-0.872751743'}
PROFILE=['Maison des nettoyeurs de coffres de lecture', 'Maison des nettoyeurs de coffres de lecture', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_coffres_de_lecture', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:memorybox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
