"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e00658'
SCENE='E00658'
ROW={'origin': 'E00658', 'entrance_id': '100658', 'model': 'Cite6', 'sx': '1.007222194', 'sy': '0.988125324', 'sz': '1.065517259', 'shell_width': '16.760177314', 'shell_depth': '10.910896729', 'ground_storey_height': '3.983133182', 'upper_storey_height': '3.073069758', 'storeys': '2', 'door_width': '2.276322159', 'door_height': '2.709439639', 'door_local_x': '0.000000000', 'threshold_x': '4021.747622986', 'threshold_z': '1436.991127319', 'outward_x': '0.501812708', 'outward_z': '-0.864976304'}
PROFILE=['Salle des jeux du dimanche', 'Salle des jeux du dimanche', 'familles jouent aux plateaux sans pari', 'jeux_dimanche', 'jetons', 'effets', 'pions', '63503c', 'a48764', '6d795e', 'e9dfcf', '504033', 'lowcase:gameboard:beadtray']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
