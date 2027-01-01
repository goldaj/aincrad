"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0545'
SCENE='L0545'
ROW={'origin': 'L0545', 'entrance_id': '300545', 'model': 'Logette1', 'sx': '1.085940939', 'sy': '0.989099979', 'sz': '1.111347841', 'shell_width': '10.129657077', 'shell_depth': '7.005936790', 'ground_storey_height': '4.004865817', 'upper_storey_height': '3.274910032', 'storeys': '2', 'door_width': '2.004646973', 'door_height': '2.845640641', 'door_local_x': '-3.265424403', 'threshold_x': '3490.300107544', 'threshold_z': '4559.378800555', 'outward_x': '-0.382683949', 'outward_z': '-0.923879319'}
PROFILE=['Logette des petits outils de ménage', 'Logette des petits outils de ménage', 'artisan de peignes et plumeaux', 'house_clean_tools', 'formes', 'effets', 'cordes', '735741', 'b18b5f', '627e78', 'e5dcc9', '59422f', 'framed:comb:duster']
INDEX=13
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
