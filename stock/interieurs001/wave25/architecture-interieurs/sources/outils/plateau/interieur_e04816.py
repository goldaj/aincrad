"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04816'
SCENE='E04816'
ROW={'origin': 'E04816', 'entrance_id': '104816', 'model': 'Cite3', 'sx': '1.026666673', 'sy': '0.977161348', 'sz': '1.115517215', 'shell_width': '17.083733433', 'shell_depth': '11.422896284', 'ground_storey_height': '3.508986400', 'upper_storey_height': '3.038971792', 'storeys': '3', 'door_width': '2.320266680', 'door_height': '2.679376416', 'door_local_x': '0.000000000', 'threshold_x': '4982.635987854', 'threshold_z': '2280.485441895', 'outward_x': '-0.617035852', 'outward_z': '-0.786935040'}
PROFILE=['Maison des lettres et objets anciens', 'Maison des lettres et objets anciens', 'occupants partagent lettres et souvenirs', 'lettres_et_objets_anciens', 'lettres', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:writingcase:memorybox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
