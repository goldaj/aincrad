"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01701'
SCENE='E01701'
ROW={'origin': 'E01701', 'entrance_id': '101701', 'model': 'Cite9', 'sx': '0.753888881', 'sy': '0.941568136', 'sz': '1.218103410', 'shell_width': '12.544710975', 'shell_depth': '12.473378921', 'ground_storey_height': '3.518640125', 'upper_storey_height': '2.928276904', 'storeys': '3', 'door_width': '1.703788870', 'door_height': '2.581779830', 'door_local_x': '0.000000000', 'threshold_x': '3253.387830582', 'threshold_z': '1699.002523804', 'outward_x': '0.190466333', 'outward_z': '0.981693728'}
PROFILE=['Atelier des teintes de poteries', 'Atelier des teintes de poteries', 'occupants partagent graphique et formes', 'atelier_des_teintes_de_poteries', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:bottle:pigmenttray']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
