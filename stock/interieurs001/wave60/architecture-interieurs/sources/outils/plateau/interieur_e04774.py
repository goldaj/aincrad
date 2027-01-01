"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04774'
SCENE='E04774'
ROW={'origin': 'E04774', 'entrance_id': '104774', 'model': 'Cite4', 'sx': '0.831111095', 'sy': '1.013231993', 'sz': '1.197413839', 'shell_width': '13.829688619', 'shell_depth': '12.261517709', 'ground_storey_height': '3.879665300', 'upper_storey_height': '3.151151497', 'storeys': '2', 'door_width': '1.878311074', 'door_height': '2.778282124', 'door_local_x': '0.000000000', 'threshold_x': '2915.323678131', 'threshold_z': '2272.289342651', 'outward_x': '0.253420294', 'outward_z': '-0.967356271'}
PROFILE=['Maison des nettoyeurs de coffres de halte', 'Maison des nettoyeurs de coffres de halte', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_coffres_de_halte', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:duster:breadboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
