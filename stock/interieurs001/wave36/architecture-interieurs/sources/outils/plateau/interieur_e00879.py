"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00879'
SCENE='E00879'
ROW={'origin': 'E00879', 'entrance_id': '100879', 'model': 'Cite8', 'sx': '0.879999977', 'sy': '1.036385894', 'sz': '0.985344816', 'shell_width': '14.643199620', 'shell_depth': '10.089930912', 'ground_storey_height': '3.968321587', 'upper_storey_height': '3.223160130', 'storeys': '2', 'door_width': '1.988799948', 'door_height': '2.841770121', 'door_local_x': '0.000000000', 'threshold_x': '4043.365099182', 'threshold_z': '1498.437004395', 'outward_x': '0.446978629', 'outward_z': '-0.894544635'}
PROFILE=['Maison des lectures aux bougeoirs', 'Maison des lectures aux bougeoirs', 'occupants partagent volumes et lettres', 'maison_des_lectures_aux_bougeoirs', 'volumes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:bookrest']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
