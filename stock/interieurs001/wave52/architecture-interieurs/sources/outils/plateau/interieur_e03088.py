"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03088'
SCENE='E03088'
ROW={'origin': 'E03088', 'entrance_id': '103088', 'model': 'Cite2', 'sx': '1.307222239', 'sy': '0.923011303', 'sz': '0.923275829', 'shell_width': '21.752178062', 'shell_depth': '9.454344485', 'ground_storey_height': '3.720658562', 'upper_storey_height': '2.870565152', 'storeys': '2', 'door_width': '2.954322261', 'door_height': '2.530896993', 'door_local_x': '0.000000000', 'threshold_x': '3222.511108398', 'threshold_z': '1954.006239929', 'outward_x': '0.548147261', 'outward_z': '-0.836381838'}
PROFILE=['Atelier des navettes ornées', 'Atelier des navettes ornées', 'occupants partagent formes et graphique', 'atelier_des_navettes_ornées', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:shuttle:pigmenttray']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
