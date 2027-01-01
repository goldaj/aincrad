"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04233'
SCENE='E04233'
ROW={'origin': 'E04233', 'entrance_id': '104233', 'model': 'Cite0', 'sx': '1.168333327', 'sy': '1.096378326', 'sz': '0.906896525', 'shell_width': '19.441066567', 'shell_depth': '9.286620415', 'ground_storey_height': '4.198032612', 'upper_storey_height': '3.409736595', 'storeys': '2', 'door_width': '2.640433320', 'door_height': '3.006269371', 'door_local_x': '0.000000000', 'threshold_x': '3548.648078918', 'threshold_z': '2192.411857910', 'outward_x': '-0.661573655', 'outward_z': '0.749880190'}
PROFILE=['Foyer des herboristes des cours de promenade', 'Foyer des herboristes des cours de promenade', 'occupants partagent herbier et carte', 'foyer_des_herboristes_des_cours_de_promenade', 'herbier', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:herbbox:routeboard']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
