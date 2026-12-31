"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03739'
SCENE='E03739'
ROW={'origin': 'E03739', 'entrance_id': '103739', 'model': 'Rue6', 'sx': '0.913333358', 'sy': '1.038314581', 'sz': '0.974137933', 'shell_width': '15.197867085', 'shell_depth': '9.975172436', 'ground_storey_height': '3.886411476', 'upper_storey_height': '3.229158347', 'storeys': '3', 'door_width': '1.970060054', 'door_height': '2.771261616', 'door_local_x': '0.000000000', 'threshold_x': '4132.893269196', 'threshold_z': '2105.168404541', 'outward_x': '-0.318132104', 'outward_z': '0.948046394'}
PROFILE=['Les lanternes de cuivre', 'Lanternes de cuivre', 'artisan de luminaires cuivrés', 'estrade', 'lanternes', 'bancs', 'clefs', '563e28', 'a68759', '536775', 'e1d4b6', '8b554a', 'theatre']
INDEX=12
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
