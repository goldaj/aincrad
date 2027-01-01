"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03108'
SCENE='E03108'
ROW={'origin': 'E03108', 'entrance_id': '103108', 'model': 'Cite2', 'sx': '0.784444453', 'sy': '1.019882202', 'sz': '1.230172432', 'shell_width': '13.053155703', 'shell_depth': '12.596965702', 'ground_storey_height': '4.111145157', 'upper_storey_height': '3.171833649', 'storeys': '2', 'door_width': '1.772844464', 'door_height': '2.796516998', 'door_local_x': '0.000000000', 'threshold_x': '4233.012270203', 'threshold_z': '1968.143392944', 'outward_x': '-0.317139129', 'outward_z': '0.948379024'}
PROFILE=['Cercle des jeux de parcours en promenade', 'Cercle des jeux de parcours en promenade', 'occupants partagent jetons et carte', 'jeux_de_parcours_en_promenade', 'jetons', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:gameboard:routeboard']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
