"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02973'
SCENE='E02973'
ROW={'origin': 'E02973', 'entrance_id': '102973', 'model': 'Cite5', 'sx': '1.355555534', 'sy': '1.045998931', 'sz': '1.205172452', 'shell_width': '22.556444079', 'shell_depth': '12.340965906', 'ground_storey_height': '3.908898005', 'upper_storey_height': '3.253056675', 'storeys': '3', 'door_width': '3.063555506', 'door_height': '2.868129069', 'door_local_x': '0.000000000', 'threshold_x': '1173.281128826', 'threshold_z': '1942.188938599', 'outward_x': '-0.022512846', 'outward_z': '0.999746554'}
PROFILE=['Salle des dessins de bancs', 'Salle des dessins de bancs', 'occupants partagent graphique et plans', 'salle_des_dessins_de_bancs', 'graphique', 'effets', 'plans', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:slate:measure']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
