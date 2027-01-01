"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03688'
SCENE='E03688'
ROW={'origin': 'E03688', 'entrance_id': '103688', 'model': 'Cite0', 'sx': '1.214444486', 'sy': '1.092515588', 'sz': '1.238793088', 'shell_width': '20.208356243', 'shell_depth': '12.685241225', 'ground_storey_height': '4.183242186', 'upper_storey_height': '3.397723478', 'storeys': '2', 'door_width': '2.744644538', 'door_height': '2.995677742', 'door_local_x': '0.000000000', 'threshold_x': '3887.142947083', 'threshold_z': '2094.578602295', 'outward_x': '-0.280164109', 'outward_z': '0.959952120'}
PROFILE=['Salle des dessins de carreaux de vases à fleurs', 'Salle des dessins de carreaux de vases à fleurs', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux_de_vases_à_fleurs', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:tilemodel:bottle']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
