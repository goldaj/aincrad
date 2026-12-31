"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0472'
SCENE='L0472'
ROW={'origin': 'L0472', 'entrance_id': '300472', 'model': 'Logette1', 'sx': '1.130528479', 'sy': '0.973699987', 'sz': '1.127386152', 'shell_width': '10.545569651', 'shell_depth': '7.107042303', 'ground_storey_height': '3.942511247', 'upper_storey_height': '3.223920657', 'storeys': '2', 'door_width': '2.086955572', 'door_height': '2.801334862', 'door_local_x': '-3.399499136', 'threshold_x': '2289.322678447', 'threshold_z': '3766.514694513', 'outward_x': '-0.545370448', 'outward_z': '0.838195129'}
PROFILE=['Logette des motifs de rideau', 'Logette des motifs de rideau', 'artisan des attaches pour rideaux', 'curtain_motifs', 'textile', 'effets', 'cordes', '63503c', 'a48764', '9a7567', 'e5dcc9', '504033', 'counter:rack:braidframe']
INDEX=15
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
