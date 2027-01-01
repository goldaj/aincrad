"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03436'
SCENE='E03436'
ROW={'origin': 'E03436', 'entrance_id': '103436', 'model': 'Cite8', 'sx': '1.403888844', 'sy': '1.013331532', 'sz': '1.240517267', 'shell_width': '23.360710357', 'shell_depth': '12.702896815', 'ground_storey_height': '3.880046438', 'upper_storey_height': '3.151461066', 'storeys': '2', 'door_width': '3.172788786', 'door_height': '2.778555062', 'door_local_x': '0.000000000', 'threshold_x': '2126.917998734', 'threshold_z': '2035.096635742', 'outward_x': '-0.189266821', 'outward_z': '0.981925695'}
PROFILE=['Salle des dessins de carreaux de jardin de fête', 'Salle des dessins de carreaux de jardin de fête', 'occupants partagent graphique et herbier', 'salle_des_dessins_de_carreaux_de_jardin_de_fête', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:slate:planter']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
