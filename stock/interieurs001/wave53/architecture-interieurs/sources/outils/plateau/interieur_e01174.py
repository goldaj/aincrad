"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01174'
SCENE='E01174'
ROW={'origin': 'E01174', 'entrance_id': '101174', 'model': 'Cite9', 'sx': '1.356111065', 'sy': '1.122610092', 'sz': '1.083620671', 'shell_width': '22.565688128', 'shell_depth': '11.096275668', 'ground_storey_height': '4.195193914', 'upper_storey_height': '3.491317387', 'storeys': '3', 'door_width': '3.064811008', 'door_height': '3.078196873', 'door_local_x': '0.000000000', 'threshold_x': '3337.086704102', 'threshold_z': '1582.236170654', 'outward_x': '-0.517877726', 'outward_z': '0.855454652'}
PROFILE=['Salle des initiations aux jeux de table', 'Salle des initiations aux jeux de table', 'occupants partagent jetons et graphique', 'salle_des_initiations_aux_jeux_de_table', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:gameboard:tilemodel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
