"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04034'
SCENE='E04034'
ROW={'origin': 'E04034', 'entrance_id': '104034', 'model': 'Cite8', 'sx': '0.807777775', 'sy': '0.962914109', 'sz': '0.978448285', 'shell_width': '13.441422171', 'shell_depth': '10.019310441', 'ground_storey_height': '3.686998124', 'upper_storey_height': '2.994662880', 'storeys': '2', 'door_width': '1.825577771', 'door_height': '2.640310488', 'door_local_x': '0.000000000', 'threshold_x': '1197.771818237', 'threshold_z': '2151.921748962', 'outward_x': '0.341692105', 'outward_z': '-0.939811952'}
PROFILE=['Maison des albums de quartier', 'Maison des albums de quartier', 'voisins gardent recueils et notes familiales', 'albums_quartier', 'volumes', 'effets', 'souvenirs', '6a5546', 'ac9674', '6f728a', 'e8e0d2', '554437', 'shelf:ledgeropen:writingcase']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
