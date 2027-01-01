"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04963'
SCENE='E04963'
ROW={'origin': 'E04963', 'entrance_id': '104963', 'model': 'Cite9', 'sx': '0.720555545', 'sy': '0.938689828', 'sz': '0.949137919', 'shell_width': '11.990044262', 'shell_depth': '9.719172286', 'ground_storey_height': '3.507883887', 'upper_storey_height': '2.919325365', 'storeys': '3', 'door_width': '1.628455531', 'door_height': '2.573887508', 'door_local_x': '0.000000000', 'threshold_x': '4925.961763306', 'threshold_z': '2305.804328308', 'outward_x': '-0.639573184', 'outward_z': '-0.768730215'}
PROFILE=['Foyer des jardiniers de jardins de musique de chambre', 'Foyer des jardiniers de jardins de musique de chambre', 'occupants partagent herbier et formes', 'foyer_des_jardiniers_de_jardins_de_musique_de_chambre', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:rake:bell']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
