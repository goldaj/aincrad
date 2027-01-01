"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03018'
SCENE='E03018'
ROW={'origin': 'E03018', 'entrance_id': '103018', 'model': 'Cite0', 'sx': '1.198888907', 'sy': '1.038202763', 'sz': '0.987931027', 'shell_width': '19.949511412', 'shell_depth': '10.116413720', 'ground_storey_height': '3.975278378', 'upper_storey_height': '3.228810592', 'storeys': '2', 'door_width': '2.709488930', 'door_height': '2.846751975', 'door_local_x': '0.000000000', 'threshold_x': '1302.351194363', 'threshold_z': '1937.723794556', 'outward_x': '0.027921637', 'outward_z': '-0.999610115'}
PROFILE=["Cabinet des flacons d'étalonnage colorés", "Cabinet des flacons d'étalonnage colorés", 'occupants partagent graphique et formes', "cabinet_des_flacons_d'étalonnage_colorés", 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:bottle:tilemodel']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
