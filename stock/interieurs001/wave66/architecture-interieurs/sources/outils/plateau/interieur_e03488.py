"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03488'
SCENE='E03488'
ROW={'origin': 'E03488', 'entrance_id': '103488', 'model': 'Cite4', 'sx': '1.182222205', 'sy': '1.072764635', 'sz': '0.917241382', 'shell_width': '19.672177490', 'shell_depth': '9.392551751', 'ground_storey_height': '4.107615788', 'upper_storey_height': '3.336298015', 'storeys': '2', 'door_width': '2.671822183', 'door_height': '2.941520629', 'door_local_x': '0.000000000', 'threshold_x': '2575.434003296', 'threshold_z': '2042.824694824', 'outward_x': '0.594963075', 'outward_z': '0.803753034'}
PROFILE=['Cercle des jeux de toupie de cour', 'Cercle des jeux de toupie de cour', 'occupants partagent jetons et formes', 'cercle_des_jeux_de_toupie_de_cour', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:top:candlestand']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
