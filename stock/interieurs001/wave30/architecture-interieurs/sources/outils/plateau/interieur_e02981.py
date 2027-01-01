"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02981'
SCENE='E02981'
ROW={'origin': 'E02981', 'entrance_id': '102981', 'model': 'Cite2', 'sx': '0.817222227', 'sy': '0.983186066', 'sz': '1.210344853', 'shell_width': '13.598577862', 'shell_depth': '12.393931290', 'ground_storey_height': '3.963223033', 'upper_storey_height': '3.057708666', 'storeys': '2', 'door_width': '1.846922234', 'door_height': '2.695896193', 'door_local_x': '0.000000000', 'threshold_x': '2591.138441772', 'threshold_z': '1933.061517334', 'outward_x': '-0.642520157', 'outward_z': '-0.766268783'}
PROFILE=['Cercle des jeux en famille', 'Cercle des jeux en famille', 'occupants partagent jetons et souvenirs', 'cercle_des_jeux_en_famille', 'jetons', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:gameboard:memorybox']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
