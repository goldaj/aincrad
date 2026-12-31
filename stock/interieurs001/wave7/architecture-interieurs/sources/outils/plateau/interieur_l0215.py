"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0215'
SCENE='L0215'
ROW={'origin': 'L0215', 'entrance_id': '300215', 'model': 'Logette3', 'sx': '1.332513992', 'sy': '1.039000034', 'sz': '1.256729032', 'shell_width': '12.429690515', 'shell_depth': '7.922419815', 'ground_storey_height': '4.206911139', 'upper_storey_height': '3.440129114', 'storeys': '3', 'door_width': '2.459820829', 'door_height': '2.989203099', 'door_local_x': '0.000000000', 'threshold_x': '2294.361693052', 'threshold_z': '4353.162867067', 'outward_x': '-0.526807068', 'outward_z': '0.849984890'}
PROFILE=['Logette des coupelles à encre', 'Coupelles à encre', 'potier de petits récipients décoratifs', 'coupelles_encre', 'fioles', 'étagères', 'pots', '567548', '74b86c', '4c546e', 'bce3b6', '75565c', 'atelier']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
