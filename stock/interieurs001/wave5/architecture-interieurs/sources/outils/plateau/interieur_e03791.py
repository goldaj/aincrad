"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e03791'
SCENE='E03791'
ROW={'origin': 'E03791', 'entrance_id': '103791', 'model': 'Cite10', 'sx': '0.899999971', 'sy': '1.023391366', 'sz': '1.235344824', 'shell_width': '14.975999519', 'shell_depth': '12.649930996', 'ground_storey_height': '4.125290596', 'upper_storey_height': '3.182747148', 'storeys': '2', 'door_width': '2.033999935', 'door_height': '2.806139126', 'door_local_x': '0.000000000', 'threshold_x': '2084.872124023', 'threshold_z': '2116.005122070', 'outward_x': '-0.236838153', 'outward_z': '0.971549118'}
PROFILE=['Maison des souvenirs végétaux', 'Souvenirs végétaux', 'voisins qui conservent graines et feuilles', 'herbier_cadres', 'herbier', 'étagères', 'fioles', '635740', 'b3a078', '718957', 'e2d9ba', '956d55', 'galerie']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
