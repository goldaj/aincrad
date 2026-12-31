"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03704'
SCENE='E03704'
ROW={'origin': 'E03704', 'entrance_id': '103704', 'model': 'Cite1', 'sx': '0.989999991', 'sy': '1.027001143', 'sz': '1.062068987', 'shell_width': '16.473599854', 'shell_depth': '10.875586430', 'ground_storey_height': '3.837903270', 'upper_storey_height': '3.193973553', 'storeys': '3', 'door_width': '2.237399980', 'door_height': '2.816037133', 'door_local_x': '0.000000000', 'threshold_x': '1396.786433563', 'threshold_z': '2097.013225708', 'outward_x': '-0.373959214', 'outward_z': '0.927445150'}
PROFILE=['Maison du courrier des familles', 'Courrier des familles', 'espace de dépôt et lecture familiale', 'commode', 'lettres', 'bancs', 'sacs', '6a4e42', 'ba9777', '546b88', 'e5d9c0', '80644a', 'cabinet']
INDEX=23
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
