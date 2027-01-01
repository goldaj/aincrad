"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01243'
SCENE='E01243'
ROW={'origin': 'E01243', 'entrance_id': '101243', 'model': 'Cite6', 'sx': '1.410555591', 'sy': '1.012959719', 'sz': '1.026724152', 'shell_width': '23.471645033', 'shell_depth': '10.513655315', 'ground_storey_height': '4.083240626', 'upper_storey_height': '3.150304725', 'storeys': '2', 'door_width': '3.187855635', 'door_height': '2.777535549', 'door_local_x': '0.000000000', 'threshold_x': '2010.673224182', 'threshold_z': '1600.033443909', 'outward_x': '-0.499697661', 'outward_z': '0.866199889'}
PROFILE=['Atelier des modèles de portes', 'Atelier des modèles de portes', 'occupants partagent maquette et formes', 'atelier_des_modèles_de_portes', 'maquette', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:modelarch:moulding']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
