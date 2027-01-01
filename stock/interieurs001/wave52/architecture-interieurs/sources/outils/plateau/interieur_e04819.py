"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04819'
SCENE='E04819'
ROW={'origin': 'E04819', 'entrance_id': '104819', 'model': 'Cite8', 'sx': '0.987222218', 'sy': '1.044852972', 'sz': '1.161206889', 'shell_width': '16.427377706', 'shell_depth': '11.890758547', 'ground_storey_height': '4.000742030', 'upper_storey_height': '3.249492743', 'storeys': '2', 'door_width': '2.231122212', 'door_height': '2.864986849', 'door_local_x': '0.000000000', 'threshold_x': '3663.723100891', 'threshold_z': '2290.950121460', 'outward_x': '0.436173677', 'outward_z': '0.899862502'}
PROFILE=['Bureau des sentiers des parcs', 'Bureau des sentiers des parcs', 'occupants partagent carte et herbier', 'bureau_des_sentiers_des_parcs', 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:rake:routeboard']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
