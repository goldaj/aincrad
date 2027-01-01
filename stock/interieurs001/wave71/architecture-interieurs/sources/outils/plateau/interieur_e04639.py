"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04639'
SCENE='E04639'
ROW={'origin': 'E04639', 'entrance_id': '104639', 'model': 'Cite3', 'sx': '1.388333367', 'sy': '1.031385422', 'sz': '1.055172409', 'shell_width': '23.101867226', 'shell_depth': '10.804965472', 'ground_storey_height': '3.703705050', 'upper_storey_height': '3.207608662', 'storeys': '3', 'door_width': '3.137633409', 'door_height': '2.828058826', 'door_local_x': '0.000000000', 'threshold_x': '2900.894506226', 'threshold_z': '2261.439099731', 'outward_x': '-0.258313251', 'outward_z': '0.966061212'}
PROFILE=['Salle des modèles de ponts en relief pour tisserands', 'Salle des modèles de ponts en relief pour tisserands', 'occupants partagent formes et graphique', 'salle_des_modèles_de_ponts_en_relief_pour_tisserands', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bridge:braidframe']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
