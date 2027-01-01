"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04016'
SCENE='E04016'
ROW={'origin': 'E04016', 'entrance_id': '104016', 'model': 'Cite8', 'sx': '0.957222228', 'sy': '1.091355801', 'sz': '1.031896544', 'shell_width': '15.928177873', 'shell_depth': '10.566620613', 'ground_storey_height': '4.178801361', 'upper_storey_height': '3.394116540', 'storeys': '2', 'door_width': '2.163322235', 'door_height': '2.992497605', 'door_local_x': '0.000000000', 'threshold_x': '3004.211474152', 'threshold_z': '2158.673486328', 'outward_x': '-0.285521101', 'outward_z': '0.958372423'}
PROFILE=['Foyer des herboristes des cours de lecture', 'Foyer des herboristes des cours de lecture', 'occupants partagent herbier et lettres', 'foyer_des_herboristes_des_cours_de_lecture', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:herbbox:bookrest']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
