"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04477'
SCENE='E04477'
ROW={'origin': 'E04477', 'entrance_id': '104477', 'model': 'Cite4', 'sx': '1.180555552', 'sy': '0.953513861', 'sz': '0.958620705', 'shell_width': '19.644444385', 'shell_depth': '9.816276017', 'ground_storey_height': '3.651004573', 'upper_storey_height': '2.965428107', 'storeys': '2', 'door_width': '2.668055548', 'door_height': '2.614535006', 'door_local_x': '0.000000000', 'threshold_x': '2467.061989136', 'threshold_z': '2226.291365051', 'outward_x': '0.577002662', 'outward_z': '-0.816742266'}
PROFILE=['Foyer des herboristes des cours de jeux', 'Foyer des herboristes des cours de jeux', 'occupants partagent herbier et jetons', 'foyer_des_herboristes_des_cours_de_jeux', 'herbier', 'effets', 'jetons', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:herbbox:gameboard']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
