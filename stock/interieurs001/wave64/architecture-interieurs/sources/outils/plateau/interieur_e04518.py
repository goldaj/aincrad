"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04518'
SCENE='E04518'
ROW={'origin': 'E04518', 'entrance_id': '104518', 'model': 'Cite1', 'sx': '1.076666709', 'sy': '1.064771295', 'sz': '1.134482760', 'shell_width': '17.915734030', 'shell_depth': '11.617103458', 'ground_storey_height': '3.979050328', 'upper_storey_height': '3.311438726', 'storeys': '3', 'door_width': '2.433266761', 'door_height': '2.919602890', 'door_local_x': '0.000000000', 'threshold_x': '1993.432972107', 'threshold_z': '2232.134049072', 'outward_x': '-0.333477788', 'outward_z': '-0.942757957'}
PROFILE=['Foyer des herboristes des cours de danse de printemps', 'Foyer des herboristes des cours de danse de printemps', 'occupants partagent herbier et lettres', 'foyer_des_herboristes_des_cours_de_danse_de_printemps', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:herbbox:quillstand']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
