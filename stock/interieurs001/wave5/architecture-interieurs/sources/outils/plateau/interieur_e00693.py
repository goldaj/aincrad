"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e00693'
SCENE='E00693'
ROW={'origin': 'E00693', 'entrance_id': '100693', 'model': 'Cite7', 'sx': '0.865000018', 'sy': '1.059393764', 'sz': '1.080172450', 'shell_width': '14.393600300', 'shell_depth': '11.060965891', 'ground_storey_height': '3.804283005', 'upper_storey_height': '3.294714605', 'storeys': '3', 'door_width': '1.954900041', 'door_height': '2.904857700', 'door_local_x': '0.000000000', 'threshold_x': '3564.829213715', 'threshold_z': '1446.552347412', 'outward_x': '0.209618558', 'outward_z': '-0.977783238'}
PROFILE=['Le cercle des coutures partagées', 'Coutures partagées', 'voisins qui réparent vêtements et sacs', 'couture_travail', 'textile', 'assises', 'bobines', '665047', 'b59375', '76577f', 'e9d8c0', '638075', 'atelier']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
