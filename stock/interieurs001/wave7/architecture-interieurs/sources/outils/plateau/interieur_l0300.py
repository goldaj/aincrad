"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0300'
SCENE='L0300'
ROW={'origin': 'L0300', 'entrance_id': '300300', 'model': 'Logette1', 'sx': '1.231799896', 'sy': '1.039100051', 'sz': '1.317454558', 'shell_width': '11.490229428', 'shell_depth': '8.305233532', 'ground_storey_height': '4.207316106', 'upper_storey_height': '3.440460269', 'storeys': '2', 'door_width': '2.273902608', 'door_height': '2.989490847', 'door_local_x': '-3.704022287', 'threshold_x': '2221.045388167', 'threshold_z': '3850.216879566', 'outward_x': '0.588631821', 'outward_z': '-0.808401249'}
PROFILE=['Atelier des caches pots sculptés', 'Caches pots', 'artisan de vases et caches pots décoratifs', 'caches_pots', 'pots', 'étagères', 'herbier', '48755b', '68b096', '7a6390', 'b6e3d1', '756756', 'atelier']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
