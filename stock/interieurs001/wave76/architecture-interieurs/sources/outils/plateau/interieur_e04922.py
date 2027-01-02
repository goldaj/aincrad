"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04922'
SCENE='E04922'
ROW={'origin': 'E04922', 'entrance_id': '104922', 'model': 'Cite5', 'sx': '0.982777787', 'sy': '1.099861145', 'sz': '1.168103492', 'shell_width': '16.353422379', 'shell_depth': '11.961379762', 'ground_storey_height': '4.110181099', 'upper_storey_height': '3.420568161', 'storeys': '3', 'door_width': '2.221077799', 'door_height': '3.015819260', 'door_local_x': '0.000000000', 'threshold_x': '2882.526162262', 'threshold_z': '2309.069545898', 'outward_x': '-0.346771959', 'outward_z': '0.937949470'}
PROFILE=['Maison des chandeliers et coffrets de soin', 'Maison des chandeliers et coffrets de soin', 'occupants partagent effets et formes', 'maison_des_chandeliers_et_coffrets_de_soin', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:candlestand:memorybox']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
