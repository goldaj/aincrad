"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01296'
SCENE='E01296'
ROW={'origin': 'E01296', 'entrance_id': '101296', 'model': 'Cite3', 'sx': '1.355000005', 'sy': '1.004548073', 'sz': '0.902586221', 'shell_width': '22.547200075', 'shell_depth': '9.242482902', 'ground_storey_height': '3.607332129', 'upper_storey_height': '3.124144506', 'storeys': '3', 'door_width': '3.062300010', 'door_height': '2.754470816', 'door_local_x': '0.000000000', 'threshold_x': '3247.817026520', 'threshold_z': '1603.840753479', 'outward_x': '0.029666243', 'outward_z': '-0.999559860'}
PROFILE=['Salle des maquettes de ponts et relevés de sons', 'Salle des maquettes de ponts et relevés de sons', 'occupants partagent carte et formes', 'salle_des_maquettes_de_ponts_et_relevés_de_sons', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bridge:bell']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
