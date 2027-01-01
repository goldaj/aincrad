"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04460'
SCENE='E04460'
ROW={'origin': 'E04460', 'entrance_id': '104460', 'model': 'Cite0', 'sx': '1.193333335', 'sy': '1.056420922', 'sz': '1.134482742', 'shell_width': '19.857066699', 'shell_depth': '11.617103275', 'ground_storey_height': '4.045035711', 'upper_storey_height': '3.285469068', 'storeys': '2', 'door_width': '2.696933338', 'door_height': '2.896706169', 'door_local_x': '0.000000000', 'threshold_x': '2856.574346924', 'threshold_z': '2223.639217529', 'outward_x': '-0.589760271', 'outward_z': '-0.807578369'}
PROFILE=['Cabinet de navettes de cordage pour jardins', 'Cabinet de navettes de cordage pour jardins', 'occupants partagent formes et herbier', 'cabinet_de_navettes_de_cordage_pour_jardins', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:shuttle:rake']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
