"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03965'
SCENE='E03965'
ROW={'origin': 'E03965', 'entrance_id': '103965', 'model': 'Cite4', 'sx': '1.171111061', 'sy': '1.065044999', 'sz': '1.112068976', 'shell_width': '19.487288049', 'shell_depth': '11.387586318', 'ground_storey_height': '4.078057302', 'upper_storey_height': '3.312289947', 'storeys': '2', 'door_width': '2.646710997', 'door_height': '2.920353388', 'door_local_x': '0.000000000', 'threshold_x': '3176.202201538', 'threshold_z': '2148.207744141', 'outward_x': '-0.266565578', 'outward_z': '0.963816784'}
PROFILE=['Salle des dessins de carreaux de vases', 'Salle des dessins de carreaux de vases', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux_de_vases', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:tilemodel:bottle']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
