"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e04575'
SCENE='E04575'
ROW={'origin': 'E04575', 'entrance_id': '104575', 'model': 'Cite0', 'sx': '1.277222265', 'sy': '1.036877275', 'sz': '0.831896560', 'shell_width': '21.252978489', 'shell_depth': '8.518620769', 'ground_storey_height': '3.970203084', 'upper_storey_height': '3.224688324', 'storeys': '2', 'door_width': '2.886522319', 'door_height': '2.843117487', 'door_local_x': '0.000000000', 'threshold_x': '3803.387461853', 'threshold_z': '2250.337564697', 'outward_x': '-0.272951917', 'outward_z': '0.962027677'}
PROFILE=["Maison du club d'images de ciel", 'Images du ciel', 'amateurs de formes célestes figuratives', 'ciel_relief', 'orbe', 'pupitres', 'graphique', '514a44', 'ac926f', '566a8c', 'e4dbcb', '886c55', 'atelier']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
