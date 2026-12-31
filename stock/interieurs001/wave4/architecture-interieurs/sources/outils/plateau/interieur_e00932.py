"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e00932'
SCENE='E00932'
ROW={'origin': 'E00932', 'entrance_id': '100932', 'model': 'Cite1', 'sx': '0.864444453', 'sy': '1.103693128', 'sz': '1.012068970', 'shell_width': '14.384355690', 'shell_depth': '10.363586251', 'ground_storey_height': '4.124501218', 'upper_storey_height': '3.432485627', 'storeys': '3', 'door_width': '1.953644463', 'door_height': '3.026326556', 'door_local_x': '0.000000000', 'threshold_x': '3478.864632874', 'threshold_z': '1520.253257446', 'outward_x': '-0.568418245', 'outward_z': '0.822739751'}
PROFILE=['Cercle des auteurs de devinettes', 'Devinettes', 'amis qui inventent des jeux de texte figuratifs', 'enigmes_treillis', 'manuscrit', 'banquettes', 'formes', '705142', 'b99d71', '637c64', 'e5d5ba', '8b5a56', 'salon']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
