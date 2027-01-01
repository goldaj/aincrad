"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04902'
SCENE='E04902'
ROW={'origin': 'E04902', 'entrance_id': '104902', 'model': 'Cite11', 'sx': '0.922777780', 'sy': '1.000856400', 'sz': '0.858620669', 'shell_width': '15.355022265', 'shell_depth': '8.792275652', 'ground_storey_height': '3.594075331', 'upper_storey_height': '3.112663403', 'storeys': '3', 'door_width': '2.085477784', 'door_height': '2.744348248', 'door_local_x': '0.000000000', 'threshold_x': '4236.657395172', 'threshold_z': '2296.593961182', 'outward_x': '0.345134382', 'outward_z': '-0.938553279'}
PROFILE=['Maison des réparateurs de fils', 'Maison des réparateurs de fils', 'occupants partagent formes et lettres', 'maison_des_réparateurs_de_fils', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:shuttle:comb']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
