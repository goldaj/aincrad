"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0326'
SCENE='L0326'
ROW={'origin': 'L0326', 'entrance_id': '300326', 'model': 'Logette0', 'sx': '1.299433947', 'sy': '1.008499980', 'sz': '1.236032605', 'shell_width': '12.121119854', 'shell_depth': '7.791949543', 'ground_storey_height': '4.083416419', 'upper_storey_height': '3.339143434', 'storeys': '3', 'door_width': '2.398755065', 'door_height': '2.901454442', 'door_local_x': '0.000000000', 'threshold_x': '3159.141336100', 'threshold_z': '4641.017579398', 'outward_x': '1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Atelier des pochettes de cartes à jouer', 'Pochettes de jeu', 'artisan de pochettes pour jeux figuratifs', 'pochettes_jeu', 'sacs', 'coffres', 'lettres', '475073', '717bbf', '9c6a71', 'b6b6e3', '587557', 'atelier']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
