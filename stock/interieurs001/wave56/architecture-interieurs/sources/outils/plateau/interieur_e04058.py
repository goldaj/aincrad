"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04058'
SCENE='E04058'
ROW={'origin': 'E04058', 'entrance_id': '104058', 'model': 'Cite8', 'sx': '0.779444426', 'sy': '1.038399220', 'sz': '1.225862052', 'shell_width': '12.969955257', 'shell_depth': '12.552827413', 'ground_storey_height': '3.976030612', 'upper_storey_height': '3.229421573', 'storeys': '2', 'door_width': '1.761544404', 'door_height': '2.847290660', 'door_local_x': '0.000000000', 'threshold_x': '3371.971457062', 'threshold_z': '2153.772088013', 'outward_x': '0.261515404', 'outward_z': '-0.965199302'}
PROFILE=['Salle des dessins de carreaux de porche', 'Salle des dessins de carreaux de porche', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux_de_porche', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:slate:measure']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
