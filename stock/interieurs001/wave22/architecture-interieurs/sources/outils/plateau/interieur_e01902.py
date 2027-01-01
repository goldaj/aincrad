"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e01902'
SCENE='E01902'
ROW={'origin': 'E01902', 'entrance_id': '101902', 'model': 'Cite5', 'sx': '0.739444422', 'sy': '1.064380884', 'sz': '0.987068970', 'shell_width': '12.304355177', 'shell_depth': '10.107586249', 'ground_storey_height': '3.977591364', 'upper_storey_height': '3.310224550', 'storeys': '3', 'door_width': '1.671144393', 'door_height': '2.918532384', 'door_local_x': '0.000000000', 'threshold_x': '1364.443297424', 'threshold_z': '1729.303527222', 'outward_x': '0.612079270', 'outward_z': '-0.790796414'}
PROFILE=['Atelier du carnet du voyageur', 'Atelier du carnet du voyageur', 'compagnons rangent notes et écritures', 'carnet_voyageur', 'lettres', 'effets', 'volumes', '6a5546', 'ac9674', '927b64', 'e8e0d2', '554437', 'framed:ledgeropen:writingcase']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
