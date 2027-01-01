"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00782'
SCENE='E00782'
ROW={'origin': 'E00782', 'entrance_id': '100782', 'model': 'Cite0', 'sx': '0.932222221', 'sy': '0.967040062', 'sz': '0.973275851', 'shell_width': '15.512177763', 'shell_depth': '9.966344719', 'ground_storey_height': '3.702796397', 'upper_storey_height': '3.007494593', 'storeys': '2', 'door_width': '2.106822220', 'door_height': '2.651623850', 'door_local_x': '0.000000000', 'threshold_x': '3996.768103180', 'threshold_z': '1482.859506531', 'outward_x': '-0.488012010', 'outward_z': '0.872836914'}
PROFILE=['Cabinet de croquis de navettes', 'Cabinet de croquis de navettes', 'occupants partagent graphique et lettres', 'cabinet_de_croquis_de_navettes', 'graphique', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:shuttle:quillstand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
