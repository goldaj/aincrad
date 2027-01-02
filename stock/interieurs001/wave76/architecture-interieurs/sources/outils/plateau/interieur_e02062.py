"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02062'
SCENE='E02062'
ROW={'origin': 'E02062', 'entrance_id': '102062', 'model': 'Cite5', 'sx': '0.998888903', 'sy': '1.034891248', 'sz': '1.066379290', 'shell_width': '16.621511345', 'shell_depth': '10.919723926', 'ground_storey_height': '3.867388593', 'upper_storey_height': '3.218511781', 'storeys': '3', 'door_width': '2.257488921', 'door_height': '2.837671801', 'door_local_x': '0.000000000', 'threshold_x': '3628.022629852', 'threshold_z': '1762.976672974', 'outward_x': '0.374121072', 'outward_z': '-0.927379870'}
PROFILE=["Cabinet des écritoires pour registres d'étagères", "Cabinet des écritoires pour registres d'étagères", 'occupants partagent lettres et formes', "cabinet_des_écritoires_pour_registres_d'étagères", 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:rack']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
