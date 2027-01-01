"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04691'
SCENE='E04691'
ROW={'origin': 'E04691', 'entrance_id': '104691', 'model': 'Cite5', 'sx': '1.152222222', 'sy': '0.950168729', 'sz': '1.015517223', 'shell_width': '19.172977780', 'shell_depth': '10.398896361', 'ground_storey_height': '3.550780540', 'upper_storey_height': '2.955024747', 'storeys': '3', 'door_width': '2.604022223', 'door_height': '2.605362654', 'door_local_x': '0.000000000', 'threshold_x': '713.242252808', 'threshold_z': '2260.485961914', 'outward_x': '0.558179646', 'outward_z': '-0.829720123'}
PROFILE=['Foyer des jardiniers de jardins de musique nocturne', 'Foyer des jardiniers de jardins de musique nocturne', 'occupants partagent herbier et formes', 'foyer_des_jardiniers_de_jardins_de_musique_nocturne', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:rake:bell']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
