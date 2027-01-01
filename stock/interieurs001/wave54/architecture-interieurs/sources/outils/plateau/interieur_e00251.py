"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00251'
SCENE='E00251'
ROW={'origin': 'E00251', 'entrance_id': '100251', 'model': 'Cite10', 'sx': '0.907777751', 'sy': '1.030238628', 'sz': '1.242241371', 'shell_width': '15.105421784', 'shell_depth': '12.720551642', 'ground_storey_height': '4.152891911', 'upper_storey_height': '3.204042134', 'storeys': '2', 'door_width': '2.051577718', 'door_height': '2.824914319', 'door_local_x': '0.000000000', 'threshold_x': '2905.322189026', 'threshold_z': '1316.964649353', 'outward_x': '0.615111175', 'outward_z': '0.788440386'}
PROFILE=['Maison des registres de petites auberges', 'Maison des registres de petites auberges', 'occupants partagent lettres et formes', 'maison_des_registres_de_petites_auberges', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:ledgeropen:breadboard']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
