"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04000'
SCENE='E04000'
ROW={'origin': 'E04000', 'entrance_id': '104000', 'model': 'Cite5', 'sx': '1.338888942', 'sy': '1.093782425', 'sz': '0.915517263', 'shell_width': '22.279111997', 'shell_depth': '9.374896775', 'ground_storey_height': '4.087464922', 'upper_storey_height': '3.401663342', 'storeys': '3', 'door_width': '3.025889009', 'door_height': '2.999151409', 'door_local_x': '0.000000000', 'threshold_x': '2479.866530762', 'threshold_z': '2146.608811035', 'outward_x': '0.573147443', 'outward_z': '-0.819452261'}
PROFILE=['Salle des notes de mesure', 'Salle des notes de mesure', 'occupants partagent plans et volumes', 'salle_des_notes_de_mesure', 'plans', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:measure:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
