"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l1171'
SCENE='L1171'
ROW={'origin': 'L1171', 'entrance_id': '301171', 'model': 'Logette0', 'sx': '1.598717213', 'sy': '1.095299959', 'sz': '1.536976337', 'shell_width': '14.912834160', 'shell_depth': '9.689098831', 'ground_storey_height': '4.434869535', 'upper_storey_height': '3.626538165', 'storeys': '3', 'door_width': '2.951231975', 'door_height': '3.151177983', 'door_local_x': '0.000000000', 'threshold_x': '2768.197267303', 'threshold_z': '3325.315362694', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des bols et serviettes', 'Bols et serviettes', 'artisan d’accessoires de table domestique', 'bols_serviettes', 'tasses', 'réserve', 'textile', '754e48', 'c79375', '63906d', 'e3c5b6', '5e5675', 'atelier']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
