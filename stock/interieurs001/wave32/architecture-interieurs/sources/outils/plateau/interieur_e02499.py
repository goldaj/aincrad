"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02499'
SCENE='E02499'
ROW={'origin': 'E02499', 'entrance_id': '102499', 'model': 'Cite5', 'sx': '1.249999947', 'sy': '1.118646741', 'sz': '1.024137873', 'shell_width': '20.799999119', 'shell_depth': '10.487171821', 'ground_storey_height': '4.180382871', 'upper_storey_height': '3.478991364', 'storeys': '3', 'door_width': '2.824999880', 'door_height': '3.067329364', 'door_local_x': '0.000000000', 'threshold_x': '1168.964085312', 'threshold_z': '1842.296844482', 'outward_x': '0.012217001', 'outward_z': '-0.999925370'}
PROFILE=['Salle des outils de bois', 'Salle des outils de bois', 'occupants partagent formes et plans', 'salle_des_outils_de_bois', 'formes', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:duster:measure']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
