"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e01578'
SCENE='E01578'
ROW={'origin': 'E01578', 'entrance_id': '101578', 'model': 'Rue6', 'sx': '1.192222275', 'sy': '1.063192368', 'sz': '0.940517251', 'shell_width': '19.838578649', 'shell_depth': '9.630896653', 'ground_storey_height': '3.979529032', 'upper_storey_height': '3.306528263', 'storeys': '3', 'door_width': '2.571623446', 'door_height': '2.837660429', 'door_local_x': '0.000000000', 'threshold_x': '3480.258554306', 'threshold_z': '1674.375961609', 'outward_x': '0.142974420', 'outward_z': '0.989726384'}
PROFILE=['Cabinet des luminaires en cuivre', 'Luminaires cuivre', 'artisan de petits luminaires et supports', 'cuivre_bougeoirs', 'lanternes', 'réserve', 'cles', '4e4941', 'a9926b', '597275', 'e3d6b7', '8d6047', 'galerie']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
