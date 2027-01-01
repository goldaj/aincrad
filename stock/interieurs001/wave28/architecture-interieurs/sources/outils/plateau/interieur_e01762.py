"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01762'
SCENE='E01762'
ROW={'origin': 'E01762', 'entrance_id': '101762', 'model': 'Cite8', 'sx': '1.062777824', 'sy': '1.038133264', 'sz': '1.025000049', 'shell_width': '17.684622985', 'shell_depth': '10.496000501', 'ground_storey_height': '3.975012266', 'upper_storey_height': '3.228594450', 'storeys': '2', 'door_width': '2.401877881', 'door_height': '2.846561409', 'door_local_x': '0.000000000', 'threshold_x': '3412.787031784', 'threshold_z': '1708.160462036', 'outward_x': '0.201419839', 'outward_z': '0.979505002'}
PROFILE=['Atelier des maquettes d escaliers', 'Atelier des maquettes d escaliers', 'occupants partagent maquette et plans', 'atelier_des_maquettes_d_escaliers', 'maquette', 'effets', 'plans', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:modelarch:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
