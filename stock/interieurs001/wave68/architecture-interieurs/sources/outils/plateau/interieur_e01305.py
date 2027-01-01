"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01305'
SCENE='E01305'
ROW={'origin': 'E01305', 'entrance_id': '101305', 'model': 'Cite11', 'sx': '0.946111111', 'sy': '1.034005523', 'sz': '1.228448264', 'shell_width': '15.743288886', 'shell_depth': '12.579310224', 'ground_storey_height': '3.713113832', 'upper_storey_height': '3.215757176', 'storeys': '3', 'door_width': '2.138211111', 'door_height': '2.835243143', 'door_local_x': '0.000000000', 'threshold_x': '3705.591930847', 'threshold_z': '1604.922553711', 'outward_x': '0.590183066', 'outward_z': '-0.807269440'}
PROFILE=['Salle de pesée des semences de jardin', 'Salle de pesée des semences de jardin', 'occupants partagent herbier et formes', 'salle_de_pesée_des_semences_de_jardin', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:scale:planter']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
