"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e04707'
SCENE='E04707'
ROW={'origin': 'E04707', 'entrance_id': '104707', 'model': 'Cite4', 'sx': '1.312777764', 'sy': '1.073251367', 'sz': '1.004310358', 'shell_width': '21.844622001', 'shell_depth': '10.284138065', 'ground_storey_height': '4.109479483', 'upper_storey_height': '3.337811750', 'storeys': '2', 'door_width': '2.966877748', 'door_height': '2.942855247', 'door_local_x': '0.000000000', 'threshold_x': '4605.614815063', 'threshold_z': '2272.296550903', 'outward_x': '0.444322514', 'outward_z': '0.895866901'}
PROFILE=['Foyer des familles de voisins lecteurs', 'Familles lectrices', 'familles qui se retrouvent pour lire ensemble', 'lecteurs_ilots', 'manuscrit', 'assises', 'lettres', '725540', 'c0a37b', '788868', 'eadcc1', '8e675a', 'salon']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
