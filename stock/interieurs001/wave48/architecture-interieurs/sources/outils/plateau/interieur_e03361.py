"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03361'
SCENE='E03361'
ROW={'origin': 'E03361', 'entrance_id': '103361', 'model': 'Cite2', 'sx': '1.257777741', 'sy': '1.041355610', 'sz': '0.876724153', 'shell_width': '20.929421612', 'shell_depth': '8.977655324', 'ground_storey_height': '4.197704463', 'upper_storey_height': '3.238615947', 'storeys': '2', 'door_width': '2.842577695', 'door_height': '2.855397082', 'door_local_x': '0.000000000', 'threshold_x': '4070.959048767', 'threshold_z': '2016.717463989', 'outward_x': '-0.303201607', 'outward_z': '0.952926432'}
PROFILE=['Cercle des jeux au tintement', 'Cercle des jeux au tintement', 'occupants partagent jetons et formes', 'cercle_des_jeux_au_tintement', 'jetons', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:bell:top']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
