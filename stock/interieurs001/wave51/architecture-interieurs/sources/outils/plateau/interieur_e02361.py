"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02361'
SCENE='E02361'
ROW={'origin': 'E02361', 'entrance_id': '102361', 'model': 'Cite9', 'sx': '0.791666661', 'sy': '1.035833120', 'sz': '1.102586175', 'shell_width': '13.173333233', 'shell_depth': '11.290482427', 'ground_storey_height': '3.870908371', 'upper_storey_height': '3.221441004', 'storeys': '3', 'door_width': '1.789166653', 'door_height': '2.840254416', 'door_local_x': '0.000000000', 'threshold_x': '4168.037458954', 'threshold_z': '1817.031365356', 'outward_x': '0.398108749', 'outward_z': '-0.917338228'}
PROFILE=['Atelier des flacons à teinture', 'Atelier des flacons à teinture', 'occupants partagent formes et graphique', 'atelier_des_flacons_à_teinture', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bottle:pigmenttray']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
