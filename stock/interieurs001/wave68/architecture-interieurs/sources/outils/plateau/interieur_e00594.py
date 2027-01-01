"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00594'
SCENE='E00594'
ROW={'origin': 'E00594', 'entrance_id': '100594', 'model': 'Cite1', 'sx': '0.847222202', 'sy': '1.063258767', 'sz': '1.181896532', 'shell_width': '14.097777438', 'shell_depth': '12.102620490', 'ground_storey_height': '3.973398013', 'upper_storey_height': '3.306734766', 'storeys': '3', 'door_width': '1.914722176', 'door_height': '2.915455539', 'door_local_x': '0.000000000', 'threshold_x': '2144.115617981', 'threshold_z': '1416.177886353', 'outward_x': '0.496671040', 'outward_z': '-0.867938868'}
PROFILE=['Maison des copistes de sonneries civiles', 'Maison des copistes de sonneries civiles', 'occupants partagent lettres et graphique', 'maison_des_copistes_de_sonneries_civiles', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bell:slate']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
