"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02098'
SCENE='E02098'
ROW={'origin': 'E02098', 'entrance_id': '102098', 'model': 'Cite3', 'sx': '1.008888876', 'sy': '1.059803605', 'sz': '1.098275863', 'shell_width': '16.787910889', 'shell_depth': '11.246344835', 'ground_storey_height': '3.805754746', 'upper_storey_height': '3.295989212', 'storeys': '3', 'door_width': '2.280088859', 'door_height': '2.905981485', 'door_local_x': '0.000000000', 'threshold_x': '3797.458076172', 'threshold_z': '1768.502702026', 'outward_x': '0.458494452', 'outward_z': '-0.888697270'}
PROFILE=['Atelier de chandeliers pour paravents', 'Atelier de chandeliers pour paravents', 'occupants partagent formes et effets', 'atelier_de_chandeliers_pour_paravents', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:candlestand:weavepanel']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
