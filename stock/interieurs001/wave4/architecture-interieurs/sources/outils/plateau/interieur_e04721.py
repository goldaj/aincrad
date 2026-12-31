"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e04721'
SCENE='E04721'
ROW={'origin': 'E04721', 'entrance_id': '104721', 'model': 'Rue6', 'sx': '0.994444462', 'sy': '1.040813327', 'sz': '1.126724167', 'shell_width': '16.547555851', 'shell_depth': '11.537655470', 'ground_storey_height': '3.895764282', 'upper_storey_height': '3.236929446', 'storeys': '3', 'door_width': '2.145016705', 'door_height': '2.777930769', 'door_local_x': '0.000000000', 'threshold_x': '3877.309290314', 'threshold_z': '2274.958590698', 'outward_x': '-0.234124147', 'outward_z': '0.972206708'}
PROFILE=['Atelier des crochets décoratifs', 'Crochets décoratifs', 'artisan du cuivre qui expose ferrures de maison', 'crochets_panneaux', 'cles', 'étagères', 'cachets', '504c43', 'ad9668', '627881', 'e5d3b8', '967052', 'galerie']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
