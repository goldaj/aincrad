"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01883'
SCENE='E01883'
ROW={'origin': 'E01883', 'entrance_id': '101883', 'model': 'Cite9', 'sx': '0.809444426', 'sy': '1.013594508', 'sz': '1.186206929', 'shell_width': '13.469155244', 'shell_depth': '12.146758951', 'ground_storey_height': '3.787802677', 'upper_storey_height': '3.152278920', 'storeys': '3', 'door_width': '1.829344402', 'door_height': '2.779276141', 'door_local_x': '0.000000000', 'threshold_x': '1230.042359619', 'threshold_z': '1732.682864380', 'outward_x': '0.537152407', 'outward_z': '0.843485205'}
PROFILE=['Atelier des figurines de pont', 'Atelier des figurines de pont', 'occupants partagent formes et graphique', 'atelier_des_figurines_de_pont', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bridge:tilemodel']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
