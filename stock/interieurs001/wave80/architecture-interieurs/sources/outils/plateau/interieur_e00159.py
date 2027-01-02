"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00159'
SCENE='E00159'
ROW={'origin': 'E00159', 'entrance_id': '100159', 'model': 'Cite5', 'sx': '0.831666671', 'sy': '0.938056409', 'sz': '1.138793116', 'shell_width': '13.838933413', 'shell_depth': '11.661241505', 'ground_storey_height': '3.505516802', 'upper_storey_height': '2.917355433', 'storeys': '3', 'door_width': '1.879566677', 'door_height': '2.572150674', 'door_local_x': '0.000000000', 'threshold_x': '3113.018215332', 'threshold_z': '1270.900551453', 'outward_x': '-0.621147788', 'outward_z': '-0.783693451'}
PROFILE=['Atelier des clochettes pour métiers à broder', 'Atelier des clochettes pour métiers à broder', 'occupants partagent formes et effets', 'atelier_des_clochettes_pour_métiers_à_broder', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bell:loom']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
