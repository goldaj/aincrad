"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03097'
SCENE='E03097'
ROW={'origin': 'E03097', 'entrance_id': '103097', 'model': 'Rue7', 'sx': '1.251111127', 'sy': '1.009043932', 'sz': '0.988793107', 'shell_width': '20.818489154', 'shell_depth': '10.125241414', 'ground_storey_height': '4.151206736', 'upper_storey_height': '3.138126628', 'storeys': '2', 'door_width': '2.324564474', 'door_height': '2.693138254', 'door_local_x': '0.000000000', 'threshold_x': '3415.468668137', 'threshold_z': '1954.782313538', 'outward_x': '-0.229370268', 'outward_z': '-0.973339242'}
PROFILE=['Cabinet des épices en petits pots', 'Épices en pots', 'marchand d’épices, échantillons et bols', 'socles', 'pots', 'etagere', 'fioles', '6d594b', 'b7a481', '667466', 'ede2ce', '7e6453', 'cabinet']
INDEX=15
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
