"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02317'
SCENE='E02317'
ROW={'origin': 'E02317', 'entrance_id': '102317', 'model': 'Cite8', 'sx': '1.227777729', 'sy': '1.008171916', 'sz': '1.086206954', 'shell_width': '20.430221414', 'shell_depth': '11.122759211', 'ground_storey_height': '3.860290266', 'upper_storey_height': '3.135414659', 'storeys': '2', 'door_width': '2.774777668', 'door_height': '2.764407394', 'door_local_x': '0.000000000', 'threshold_x': '2900.363341370', 'threshold_z': '1818.551532593', 'outward_x': '0.133640268', 'outward_z': '0.991029908'}
PROFILE=['Maison des collecteurs de feuilles de tissage', 'Maison des collecteurs de feuilles de tissage', 'occupants partagent herbier et formes', 'maison_des_collecteurs_de_feuilles_de_tissage', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:herbariumopen:loom']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
