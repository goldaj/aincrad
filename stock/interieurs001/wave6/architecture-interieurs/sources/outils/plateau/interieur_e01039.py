"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e01039'
SCENE='E01039'
ROW={'origin': 'E01039', 'entrance_id': '101039', 'model': 'Cite7', 'sx': '1.266111058', 'sy': '1.163542986', 'sz': '0.928448251', 'shell_width': '21.068088009', 'shell_depth': '9.507310090', 'ground_storey_height': '4.178282862', 'upper_storey_height': '3.618618686', 'storeys': '3', 'door_width': '2.861410992', 'door_height': '3.190434867', 'door_local_x': '0.000000000', 'threshold_x': '3261.763626633', 'threshold_z': '1538.249853516', 'outward_x': '0.118577276', 'outward_z': '-0.992944827'}
PROFILE=['Maison des petits plats de voyage', 'Plats de voyage', 'voisins qui partagent encas décoratifs', 'plats_voyage', 'tasses', 'desserte', 'fruits', '4d613e', '83c26e', '4f6177', 'b5deaf', '75575c', 'axes']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
