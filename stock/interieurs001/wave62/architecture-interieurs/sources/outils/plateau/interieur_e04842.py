"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04842'
SCENE='E04842'
ROW={'origin': 'E04842', 'entrance_id': '104842', 'model': 'Cite0', 'sx': '1.196111139', 'sy': '1.087431908', 'sz': '0.897413805', 'shell_width': '19.903289358', 'shell_depth': '9.189517363', 'ground_storey_height': '4.163776774', 'upper_storey_height': '3.381913233', 'storeys': '2', 'door_width': '2.703211175', 'door_height': '2.981738291', 'door_local_x': '0.000000000', 'threshold_x': '996.548674316', 'threshold_z': '2286.691463623', 'outward_x': '0.613458536', 'outward_z': '-0.789726930'}
PROFILE=['Foyer des jardiniers de jardins de musique', 'Foyer des jardiniers de jardins de musique', 'occupants partagent herbier et formes', 'foyer_des_jardiniers_de_jardins_de_musique', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:rake:bell']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
