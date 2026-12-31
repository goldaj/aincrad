"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e04712'
SCENE='E04712'
ROW={'origin': 'E04712', 'entrance_id': '104712', 'model': 'Rue4', 'sx': '1.138333351', 'sy': '0.951039076', 'sz': '0.980172400', 'shell_width': '18.941866966', 'shell_depth': '10.036965380', 'ground_storey_height': '3.761359545', 'upper_storey_height': '2.957731526', 'storeys': '2', 'door_width': '2.115023367', 'door_height': '2.538323293', 'door_local_x': '0.000000000', 'threshold_x': '2312.939157410', 'threshold_z': '2264.005463562', 'outward_x': '0.569709930', 'outward_z': '-0.821845847'}
PROFILE=['Librairie des cartes et récits figuratifs', 'Cartes et récits', 'libraire spécialisé en atlas et carnets', 'atlas_bois_deck', 'volumes', 'réserve', 'carte', '674b3b', 'aa926d', '636e8e', 'e3d0b2', '895f50', 'axes']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
