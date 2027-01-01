"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03109'
SCENE='E03109'
ROW={'origin': 'E03109', 'entrance_id': '103109', 'model': 'Cite9', 'sx': '0.944444464', 'sy': '1.022773266', 'sz': '1.197413827', 'shell_width': '15.715555887', 'shell_depth': '12.261517593', 'ground_storey_height': '3.822103694', 'upper_storey_height': '3.180824857', 'storeys': '3', 'door_width': '2.134444489', 'door_height': '2.804444295', 'door_local_x': '0.000000000', 'threshold_x': '4286.292260590', 'threshold_z': '1968.062998047', 'outward_x': '-0.322596119', 'outward_z': '0.946536710'}
PROFILE=["Maison d'essai des ponts pour chariots", "Maison d'essai des ponts pour chariots", 'occupants partagent carte et formes', "maison_d'essai_des_ponts_pour_chariots", 'carte', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bridge:top']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
