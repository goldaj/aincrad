"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02592'
SCENE='E02592'
ROW={'origin': 'E02592', 'entrance_id': '102592', 'model': 'Cite4', 'sx': '0.903333328', 'sy': '0.930601656', 'sz': '0.837931053', 'shell_width': '15.031466580', 'shell_depth': '8.580413978', 'ground_storey_height': '3.563273742', 'upper_storey_height': '2.894171152', 'storeys': '2', 'door_width': '2.041533322', 'door_height': '2.551709742', 'door_local_x': '0.000000000', 'threshold_x': '2211.272342834', 'threshold_z': '1860.682505798', 'outward_x': '0.478385342', 'outward_z': '-0.878150024'}
PROFILE=['Cabinet des artisans du peigne pour textiles', 'Cabinet des artisans du peigne pour textiles', 'occupants partagent formes et effets', 'cabinet_des_artisans_du_peigne_pour_textiles', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:comb:rake']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
