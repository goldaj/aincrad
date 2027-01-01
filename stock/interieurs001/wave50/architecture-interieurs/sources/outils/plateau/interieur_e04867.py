"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04867'
SCENE='E04867'
ROW={'origin': 'E04867', 'entrance_id': '104867', 'model': 'Cite6', 'sx': '0.707222246', 'sy': '1.035260916', 'sz': '0.907758612', 'shell_width': '11.768178178', 'shell_depth': '9.295448182', 'ground_storey_height': '4.173136751', 'upper_storey_height': '3.219661448', 'storeys': '2', 'door_width': '1.598322277', 'door_height': '2.838685431', 'door_local_x': '0.000000000', 'threshold_x': '2453.130539551', 'threshold_z': '2297.090058899', 'outward_x': '-0.593699803', 'outward_z': '0.804686613'}
PROFILE=['Atelier des motifs de linge', 'Atelier des motifs de linge', 'occupants partagent formes et graphique', 'atelier_des_motifs_de_linge', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:weavepanel:tilemodel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
