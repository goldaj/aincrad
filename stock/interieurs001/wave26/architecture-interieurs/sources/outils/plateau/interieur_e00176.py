"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00176'
SCENE='E00176'
ROW={'origin': 'E00176', 'entrance_id': '100176', 'model': 'Cite2', 'sx': '1.047777786', 'sy': '1.040854573', 'sz': '0.900862049', 'shell_width': '17.435022366', 'shell_depth': '9.224827384', 'ground_storey_height': '4.195684785', 'upper_storey_height': '3.237057723', 'storeys': '2', 'door_width': '2.367977797', 'door_height': '2.854023240', 'door_local_x': '0.000000000', 'threshold_x': '2214.898056641', 'threshold_z': '1277.675694275', 'outward_x': '0.545955762', 'outward_z': '-0.837814005'}
PROFILE=['Cercle des dessinateurs de jardins clos', 'Cercle des dessinateurs de jardins clos', 'occupants partagent graphique et herbier', 'dessinateurs_de_jardins_clos', 'graphique', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:routeboard:planter']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
