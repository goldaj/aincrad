"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01271'
SCENE='E01271'
ROW={'origin': 'E01271', 'entrance_id': '101271', 'model': 'Cite8', 'sx': '0.732777787', 'sy': '1.070312738', 'sz': '0.991379282', 'shell_width': '12.193422370', 'shell_depth': '10.151723852', 'ground_storey_height': '4.098227475', 'upper_storey_height': '3.328672616', 'storeys': '2', 'door_width': '1.656077798', 'door_height': '2.934797529', 'door_local_x': '0.000000000', 'threshold_x': '1350.503596191', 'threshold_z': '1607.018762207', 'outward_x': '-0.615936492', 'outward_z': '0.787795810'}
PROFILE=['Bureau des repères de promenade nocturne', 'Bureau des repères de promenade nocturne', 'occupants partagent carte et formes', 'bureau_des_repères_de_promenade_nocturne', 'carte', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:routeboard:candlestand']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
