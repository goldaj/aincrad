"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01298'
SCENE='E01298'
ROW={'origin': 'E01298', 'entrance_id': '101298', 'model': 'Cite8', 'sx': '1.359444477', 'sy': '0.918204844', 'sz': '0.833620689', 'shell_width': '22.621156097', 'shell_depth': '8.536275857', 'ground_storey_height': '3.515806348', 'upper_storey_height': '2.855617065', 'storeys': '2', 'door_width': '3.072344518', 'door_height': '2.517717682', 'door_local_x': '0.000000000', 'threshold_x': '4289.447506256', 'threshold_z': '1604.972800293', 'outward_x': '0.428146667', 'outward_z': '-0.903709263'}
PROFILE=['Maison des modèles de petits escaliers', 'Maison des modèles de petits escaliers', 'occupants partagent maquette et formes', 'modèles_de_petits_escaliers', 'maquette', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:modelarch:measure']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
