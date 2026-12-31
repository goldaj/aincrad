"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e00750'
SCENE='E00750'
ROW={'origin': 'E00750', 'entrance_id': '100750', 'model': 'Rue5', 'sx': '1.417777769', 'sy': '1.019041061', 'sz': '1.190517291', 'shell_width': '23.591822076', 'shell_depth': '12.190897059', 'ground_storey_height': '4.016040823', 'upper_storey_height': '3.169217701', 'storeys': '2', 'door_width': '2.634231095', 'door_height': '2.719820593', 'door_local_x': '0.000000000', 'threshold_x': '2791.855992432', 'threshold_z': '1473.276834106', 'outward_x': '0.452123370', 'outward_z': '0.891955413'}
PROFILE=["Le fruitier aux paniers d'accueil", 'Paniers d’accueil', 'fruitier au service des habitants et visiteurs', 'fruit_ilot', 'fruits', 'desserte', 'pots', '75583d', 'bfa676', '778954', 'eddebc', 'a36a4f', 'axes']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
