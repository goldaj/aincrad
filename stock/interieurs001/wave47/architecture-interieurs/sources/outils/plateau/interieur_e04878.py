"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04878'
SCENE='E04878'
ROW={'origin': 'E04878', 'entrance_id': '104878', 'model': 'Cite2', 'sx': '1.181111114', 'sy': '0.999094367', 'sz': '1.115517215', 'shell_width': '19.653688930', 'shell_depth': '11.422896284', 'ground_storey_height': '4.027349393', 'upper_storey_height': '3.107183481', 'storeys': '2', 'door_width': '2.669311117', 'door_height': '2.739516754', 'door_local_x': '0.000000000', 'threshold_x': '3354.475831604', 'threshold_z': '2300.014558105', 'outward_x': '-0.617035849', 'outward_z': '0.786935042'}
PROFILE=['Maison des courtiers aux semis', 'Maison des courtiers aux semis', 'occupants partagent herbier et lettres', 'maison_des_courtiers_aux_semis', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:planter:ledgeropen']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
