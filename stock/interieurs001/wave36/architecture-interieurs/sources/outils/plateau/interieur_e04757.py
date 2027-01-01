"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04757'
SCENE='E04757'
ROW={'origin': 'E04757', 'entrance_id': '104757', 'model': 'Cite8', 'sx': '1.119999969', 'sy': '0.979075432', 'sz': '1.200862041', 'shell_width': '18.636799481', 'shell_depth': '12.296827304', 'ground_storey_height': '3.748879828', 'upper_storey_height': '3.044924593', 'storeys': '2', 'door_width': '2.531199930', 'door_height': '2.684624834', 'door_local_x': '0.000000000', 'threshold_x': '1412.003947601', 'threshold_z': '2281.689052734', 'outward_x': '-0.345789544', 'outward_z': '0.938312097'}
PROFILE=['Maison des herbiers du soir', 'Maison des herbiers du soir', 'occupants partagent herbier et volumes', 'maison_des_herbiers_du_soir', 'herbier', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:herbariumopen:candlestand']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
