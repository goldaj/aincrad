"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01784'
SCENE='E01784'
ROW={'origin': 'E01784', 'entrance_id': '101784', 'model': 'Cite4', 'sx': '1.107777768', 'sy': '0.953262389', 'sz': '1.208620737', 'shell_width': '18.433422066', 'shell_depth': '12.376276345', 'ground_storey_height': '3.650041686', 'upper_storey_height': '2.964646029', 'storeys': '2', 'door_width': '2.503577757', 'door_height': '2.613845470', 'door_local_x': '0.000000000', 'threshold_x': '2546.505908585', 'threshold_z': '1713.511107788', 'outward_x': '0.109213862', 'outward_z': '0.994018276'}
PROFILE=['Maison des conservateurs de fioles de salle de danse', 'Maison des conservateurs de fioles de salle de danse', 'occupants partagent formes et lettres', 'maison_des_conservateurs_de_fioles_de_salle_de_danse', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bottle:bell']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
