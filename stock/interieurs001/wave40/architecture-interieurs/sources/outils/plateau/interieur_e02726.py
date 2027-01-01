"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02726'
SCENE='E02726'
ROW={'origin': 'E02726', 'entrance_id': '102726', 'model': 'Cite5', 'sx': '1.240555504', 'sy': '0.962109745', 'sz': '1.241379308', 'shell_width': '20.642843593', 'shell_depth': '12.711724109', 'ground_storey_height': '3.595404115', 'upper_storey_height': '2.992161306', 'storeys': '3', 'door_width': '2.803655440', 'door_height': '2.638104920', 'door_local_x': '0.000000000', 'threshold_x': '4122.070504150', 'threshold_z': '1882.243872681', 'outward_x': '0.313163831', 'outward_z': '-0.949699118'}
PROFILE=['Atelier des tablettes gravées', 'Atelier des tablettes gravées', 'occupants partagent graphique et lettres', 'atelier_des_tablettes_gravées', 'graphique', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:slate:quillstand']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
