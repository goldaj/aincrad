"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1176'
SCENE='L1176'
ROW={'origin': 'L1176', 'entrance_id': '301176', 'model': 'Logette1', 'sx': '1.602608442', 'sy': '0.981199980', 'sz': '1.529217005', 'shell_width': '14.949131550', 'shell_depth': '9.640183998', 'ground_storey_height': '3.972878718', 'upper_storey_height': '3.248753133', 'storeys': '2', 'door_width': '2.958415184', 'door_height': '2.822912342', 'door_local_x': '-4.819043586', 'threshold_x': '2541.754686883', 'threshold_z': '3869.560082233', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des tresses de bois', 'Logette des tresses de bois', 'artisan réalise petits motifs tressés', 'braids_home', 'cordes', 'effets', 'formes', '735741', 'b18b5f', '627e78', 'e5dcc9', '59422f', 'framed:braidframe:moulding']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
