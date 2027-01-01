"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03898'
SCENE='E03898'
ROW={'origin': 'E03898', 'entrance_id': '103898', 'model': 'Cite2', 'sx': '0.908333313', 'sy': '0.982346416', 'sz': '0.856034492', 'shell_width': '15.114666331', 'shell_depth': '8.765793203', 'ground_storey_height': '3.959838401', 'upper_storey_height': '3.055097352', 'storeys': '2', 'door_width': '2.052833288', 'door_height': '2.693593871', 'door_local_x': '0.000000000', 'threshold_x': '3334.703091660', 'threshold_z': '2134.745536194', 'outward_x': '-0.257132803', 'outward_z': '0.966376077'}
PROFILE=['Atelier des modèles de ponts', 'Atelier des modèles de ponts', 'occupants partagent maquette et formes', 'atelier_des_modèles_de_ponts', 'maquette', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:bridge:modelarch']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
