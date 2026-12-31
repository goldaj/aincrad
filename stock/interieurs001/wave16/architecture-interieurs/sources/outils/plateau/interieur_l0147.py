"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0147'
SCENE='L0147'
ROW={'origin': 'L0147', 'entrance_id': '300147', 'model': 'Logette3', 'sx': '1.315972381', 'sy': '0.954900026', 'sz': '1.297295133', 'shell_width': '12.275390374', 'shell_depth': '8.178148516', 'ground_storey_height': '3.866390207', 'upper_storey_height': '3.161673987', 'storeys': '3', 'door_width': '2.429285016', 'door_height': '2.747247376', 'door_local_x': '0.000000000', 'threshold_x': '3284.200968882', 'threshold_z': '4348.918427732', 'outward_x': '-0.987878765', 'outward_z': '0.155227397'}
PROFILE=['Foyer de la lecture de recettes', 'Foyer de la lecture de recettes', 'cuisinier partage ses notes domestiques', 'recipe_reader', 'volumes', 'effets', 'pain', '735741', 'b18b5f', '927b64', 'e5dcc9', '59422f', 'framed:bookrest:breadboard']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
