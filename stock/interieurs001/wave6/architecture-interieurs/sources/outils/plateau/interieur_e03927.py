"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03927'
SCENE='E03927'
ROW={'origin': 'E03927', 'entrance_id': '103927', 'model': 'Cite2', 'sx': '0.829999972', 'sy': '0.956586599', 'sz': '0.893965521', 'shell_width': '13.811199531', 'shell_depth': '9.154206931', 'ground_storey_height': '3.856000582', 'upper_storey_height': '2.974984324', 'storeys': '2', 'door_width': '1.875799936', 'door_height': '2.622960455', 'door_local_x': '0.000000000', 'threshold_x': '3360.619414368', 'threshold_z': '2132.461898499', 'outward_x': '0.235820615', 'outward_z': '-0.971796603'}
PROFILE=['Foyer des amis des jardins miniatures', 'Jardins miniatures', 'amis qui réalisent maquettes décoratives végétales', 'mini_jardins', 'maquette', 'étagères', 'herbier', '613e59', 'b26694', '8f9967', 'deafc6', '576775', 'galerie']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
