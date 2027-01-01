"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04237'
SCENE='E04237'
ROW={'origin': 'E04237', 'entrance_id': '104237', 'model': 'Cite1', 'sx': '1.330555588', 'sy': '1.028947592', 'sz': '0.878448271', 'shell_width': '22.140444989', 'shell_depth': '8.995310296', 'ground_storey_height': '3.845177150', 'upper_storey_height': '3.200027010', 'storeys': '3', 'door_width': '3.007055630', 'door_height': '2.821374297', 'door_local_x': '0.000000000', 'threshold_x': '2978.228015900', 'threshold_z': '2185.827517090', 'outward_x': '0.268583592', 'outward_z': '-0.963256380'}
PROFILE=['Cabinet des navettes et outils de carton', 'Cabinet des navettes et outils de carton', 'occupants partagent formes et graphique', 'cabinet_des_navettes_et_outils_de_carton', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:shuttle:modelarch']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
