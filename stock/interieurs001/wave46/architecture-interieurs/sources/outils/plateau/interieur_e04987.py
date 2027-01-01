"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04987'
SCENE='E04987'
ROW={'origin': 'E04987', 'entrance_id': '104987', 'model': 'Cite3', 'sx': '1.115000040', 'sy': '1.059848905', 'sz': '1.018965500', 'shell_width': '18.553600659', 'shell_depth': '10.434206722', 'ground_storey_height': '3.805917416', 'upper_storey_height': '3.296130093', 'storeys': '3', 'door_width': '2.519900089', 'door_height': '2.906105696', 'door_local_x': '0.000000000', 'threshold_x': '2921.818976135', 'threshold_z': '2319.464404297', 'outward_x': '-0.255108245', 'outward_z': '0.966912500'}
PROFILE=['Maison des gardiens des parterres', 'Maison des gardiens des parterres', 'occupants partagent herbier et carte', 'maison_des_gardiens_des_parterres', 'herbier', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:rake:bridge']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
