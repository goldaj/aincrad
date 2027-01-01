"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01965'
SCENE='E01965'
ROW={'origin': 'E01965', 'entrance_id': '101965', 'model': 'Cite0', 'sx': '1.151666710', 'sy': '0.970147431', 'sz': '1.152586200', 'shell_width': '19.163734049', 'shell_depth': '11.802482692', 'ground_storey_height': '3.714694513', 'upper_storey_height': '3.017158510', 'storeys': '2', 'door_width': '2.602766764', 'door_height': '2.660144256', 'door_local_x': '0.000000000', 'threshold_x': '3952.208787231', 'threshold_z': '1753.627315674', 'outward_x': '-0.376385954', 'outward_z': '0.926462959'}
PROFILE=['Salle des jeux à règles écrites', 'Salle des jeux à règles écrites', 'amis jouent aux plateaux sans pari et consignent règles', 'jeux_regles_ecrites', 'jetons', 'effets', 'volumes', '63503c', 'a48764', '6d795e', 'e5dcc9', '504033', 'desk:gameboard:ledgeropen']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
