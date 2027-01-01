"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01481'
SCENE='E01481'
ROW={'origin': 'E01481', 'entrance_id': '101481', 'model': 'Cite2', 'sx': '1.206111092', 'sy': '1.023989677', 'sz': '0.843965493', 'shell_width': '20.069688576', 'shell_depth': '8.642206653', 'ground_storey_height': '4.127702390', 'upper_storey_height': '3.184607897', 'storeys': '2', 'door_width': '2.725811069', 'door_height': '2.807779696', 'door_local_x': '0.000000000', 'threshold_x': '1890.752979584', 'threshold_z': '1645.496352234', 'outward_x': '-0.533909687', 'outward_z': '-0.845541510'}
PROFILE=['Salle des dessins d ornements', 'Salle des dessins d ornements', 'occupants partagent graphique et formes', 'salle_des_dessins_d_ornements', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:moulding:pigmenttray']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
