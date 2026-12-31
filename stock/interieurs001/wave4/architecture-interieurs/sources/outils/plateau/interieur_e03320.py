"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03320'
SCENE='E03320'
ROW={'origin': 'E03320', 'entrance_id': '103320', 'model': 'Cite3', 'sx': '1.197777762', 'sy': '1.051279902', 'sz': '1.066379309', 'shell_width': '19.931021952', 'shell_depth': '10.919724125', 'ground_storey_height': '3.775146130', 'upper_storey_height': '3.269480497', 'storeys': '3', 'door_width': '2.706977741', 'door_height': '2.882609493', 'door_local_x': '0.000000000', 'threshold_x': '1578.821095581', 'threshold_z': '2008.497769775', 'outward_x': '0.527697261', 'outward_z': '0.849432517'}
PROFILE=['Maison des amis des petits mécanismes', 'Petits mécanismes', 'amateurs de mécanismes décoratifs inertes', 'objets_roues', 'boussoles', 'pupitres', 'formes', '514b41', 'b19768', '607c89', 'e0d9c0', '8c6b55', 'atelier']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
