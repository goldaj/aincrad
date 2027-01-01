"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02226'
SCENE='E02226'
ROW={'origin': 'E02226', 'entrance_id': '102226', 'model': 'Cite8', 'sx': '1.006111145', 'sy': '1.029130340', 'sz': '0.979310322', 'shell_width': '16.741689449', 'shell_depth': '10.028137695', 'ground_storey_height': '3.940540070', 'upper_storey_height': '3.200595356', 'storeys': '2', 'door_width': '2.273811187', 'door_height': '2.821875391', 'door_local_x': '0.000000000', 'threshold_x': '1138.628228302', 'threshold_z': '1791.738015137', 'outward_x': '-0.506936717', 'outward_z': '-0.861983274'}
PROFILE=['Salle des plans de passerelles démontables', 'Salle des plans de passerelles démontables', 'occupants partagent carte et formes', 'salle_des_plans_de_passerelles_démontables', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bridge:tilemodel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
