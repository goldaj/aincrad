"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02795'
SCENE='E02795'
ROW={'origin': 'E02795', 'entrance_id': '102795', 'model': 'Cite9', 'sx': '1.341666724', 'sy': '0.970721960', 'sz': '0.992241394', 'shell_width': '22.325334292', 'shell_depth': '10.160551876', 'ground_storey_height': '3.627587965', 'upper_storey_height': '3.018945296', 'storeys': '3', 'door_width': '3.032166797', 'door_height': '2.661719615', 'door_local_x': '0.000000000', 'threshold_x': '2944.824047699', 'threshold_z': '1895.866044922', 'outward_x': '-0.101577195', 'outward_z': '-0.994827660'}
PROFILE=['Maison des veilleuses du soir', 'Maison des veilleuses du soir', 'occupants partagent lettres et formes', 'maison_des_veilleuses_du_soir', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:bell:candlestand']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
