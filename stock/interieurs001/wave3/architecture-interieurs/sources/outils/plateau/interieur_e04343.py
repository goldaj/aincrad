"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e04343'
SCENE='E04343'
ROW={'origin': 'E04343', 'entrance_id': '104343', 'model': 'Rue7', 'sx': '1.419444477', 'sy': '0.968234718', 'sz': '1.224137923', 'shell_width': '23.619556092', 'shell_depth': '12.535172333', 'ground_storey_height': '3.983317629', 'upper_storey_height': '3.011209973', 'storeys': '2', 'door_width': '2.637327838', 'door_height': '2.584218462', 'door_local_x': '0.000000000', 'threshold_x': '2521.040355530', 'threshold_z': '2204.684042053', 'outward_x': '0.630269386', 'outward_z': '-0.776376520'}
PROFILE=['Épicerie des poudres de cuisine', 'Poudres de cuisine', "marchand d'épices en coupelles variées", 'epices_niches', 'fioles', 'comptoir', 'pots', '6d4e3b', 'a99164', '937153', 'e4d7ac', '5b715b', 'cabinet']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
