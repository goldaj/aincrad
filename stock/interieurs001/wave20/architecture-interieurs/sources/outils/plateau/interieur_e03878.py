"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e03878'
SCENE='E03878'
ROW={'origin': 'E03878', 'entrance_id': '103878', 'model': 'Cite9', 'sx': '1.072222240', 'sy': '1.105312943', 'sz': '0.867241358', 'shell_width': '17.841778066', 'shell_depth': '8.880551509', 'ground_storey_height': '4.130554470', 'upper_storey_height': '3.437523254', 'storeys': '3', 'door_width': '2.423222261', 'door_height': '3.030768091', 'door_local_x': '0.000000000', 'threshold_x': '2976.373056946', 'threshold_z': '2131.005916138', 'outward_x': '-0.346117054', 'outward_z': '0.938191337'}
PROFILE=['Maison des jeux tournés et gravés', 'Maison des jeux tournés et gravés', 'famille prépare petits jouets de table', 'jeux_tournes_graves', 'jetons', 'effets', 'pions', '6a5546', 'ac9674', '87697e', 'e8e0d2', '554437', 'pairedplinth:top:beadtray']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
