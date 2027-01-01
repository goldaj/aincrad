"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01858'
SCENE='E01858'
ROW={'origin': 'E01858', 'entrance_id': '101858', 'model': 'Cite10', 'sx': '0.713333310', 'sy': '1.010529041', 'sz': '1.131034498', 'shell_width': '11.869866287', 'shell_depth': '11.581793265', 'ground_storey_height': '4.073442565', 'upper_storey_height': '3.142745318', 'storeys': '2', 'door_width': '1.612133282', 'door_height': '2.770870631', 'door_local_x': '0.000000000', 'threshold_x': '4037.824416504', 'threshold_z': '1718.372192078', 'outward_x': '0.596505088', 'outward_z': '-0.802609294'}
PROFILE=['Maison des coffres de courriers', 'Maison des coffres de courriers', 'occupants partagent formes et lettres', 'maison_des_coffres_de_courriers', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:memorybox:bookrest']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
