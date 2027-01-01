"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01900'
SCENE='E01900'
ROW={'origin': 'E01900', 'entrance_id': '101900', 'model': 'Cite9', 'sx': '0.770000029', 'sy': '1.024090171', 'sz': '0.884482760', 'shell_width': '12.812800479', 'shell_depth': '9.057103457', 'ground_storey_height': '3.827024969', 'upper_storey_height': '3.184920431', 'storeys': '3', 'door_width': '1.740200065', 'door_height': '2.808055248', 'door_local_x': '0.000000000', 'threshold_x': '1177.760792542', 'threshold_z': '1736.784569092', 'outward_x': '0.521307545', 'outward_z': '0.853368879'}
PROFILE=['Maison des copistes de partitions', 'Maison des copistes de partitions', 'occupants partagent lettres et graphique', 'maison_des_copistes_de_partitions', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:writingcase:slate']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
