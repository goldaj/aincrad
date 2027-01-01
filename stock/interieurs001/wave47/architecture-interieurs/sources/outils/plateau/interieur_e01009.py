"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01009'
SCENE='E01009'
ROW={'origin': 'E01009', 'entrance_id': '101009', 'model': 'Cite4', 'sx': '1.054444450', 'sy': '1.083754659', 'sz': '1.203448246', 'shell_width': '17.545955646', 'shell_depth': '12.323310042', 'ground_storey_height': '4.149696588', 'upper_storey_height': '3.370476989', 'storeys': '2', 'door_width': '2.383044457', 'door_height': '2.971655274', 'door_local_x': '0.000000000', 'threshold_x': '3438.040780334', 'threshold_z': '1530.423731384', 'outward_x': '0.607098477', 'outward_z': '-0.794626603'}
PROFILE=['Maison des jardiniers de porches', 'Maison des jardiniers de porches', 'occupants partagent herbier et carte', 'maison_des_jardiniers_de_porches', 'herbier', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:planter:bridge']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
