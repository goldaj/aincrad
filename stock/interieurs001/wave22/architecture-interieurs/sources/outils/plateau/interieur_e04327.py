"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04327'
SCENE='E04327'
ROW={'origin': 'E04327', 'entrance_id': '104327', 'model': 'Cite1', 'sx': '1.305555607', 'sy': '1.099215388', 'sz': '0.980172431', 'shell_width': '21.724445308', 'shell_depth': '10.036965697', 'ground_storey_height': '4.107767906', 'upper_storey_height': '3.418559858', 'storeys': '3', 'door_width': '2.950555673', 'door_height': '3.014048595', 'door_local_x': '0.000000000', 'threshold_x': '4121.803536606', 'threshold_z': '2201.765437317', 'outward_x': '0.237855410', 'outward_z': '-0.971300573'}
PROFILE=['Maison des pages au coin du feu', 'Maison des pages au coin du feu', 'couple lecteur conserve volumes et écriture', 'pages_coin_feu', 'volumes', 'effets', 'lettres', '594739', '9b826b', '6c8390', 'e3dac6', '44372c', 'shelf:bookrest:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
