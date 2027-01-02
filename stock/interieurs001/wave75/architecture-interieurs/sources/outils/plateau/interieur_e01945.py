"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01945'
SCENE='E01945'
ROW={'origin': 'E01945', 'entrance_id': '101945', 'model': 'Cite7', 'sx': '1.077777744', 'sy': '1.019931197', 'sz': '0.969827587', 'shell_width': '17.934221659', 'shell_depth': '9.931034490', 'ground_storey_height': '3.662572929', 'upper_storey_height': '3.171986023', 'storeys': '3', 'door_width': '2.435777701', 'door_height': '2.796651343', 'door_local_x': '0.000000000', 'threshold_x': '1854.547234497', 'threshold_z': '1748.257368164', 'outward_x': '0.531102841', 'outward_z': '0.847307366'}
PROFILE=['École des croquis de broderie à la chandelle', 'École des croquis de broderie à la chandelle', 'occupants partagent graphique et formes', 'école_des_croquis_de_broderie_à_la_chandelle', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:slate:candlestand']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
