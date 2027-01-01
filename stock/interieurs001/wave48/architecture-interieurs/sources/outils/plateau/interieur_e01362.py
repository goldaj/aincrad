"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01362'
SCENE='E01362'
ROW={'origin': 'E01362', 'entrance_id': '101362', 'model': 'Cite8', 'sx': '0.778333344', 'sy': '1.029559493', 'sz': '1.065517213', 'shell_width': '12.951466851', 'shell_depth': '10.910896258', 'ground_storey_height': '3.942183299', 'upper_storey_height': '3.201930023', 'storeys': '2', 'door_width': '1.759033358', 'door_height': '2.823052130', 'door_local_x': '0.000000000', 'threshold_x': '2790.642138672', 'threshold_z': '1629.128847046', 'outward_x': '0.278991106', 'outward_z': '0.960293686'}
PROFILE=['Maison des compteurs de récoltes', 'Maison des compteurs de récoltes', 'occupants partagent herbier et lettres', 'maison_des_compteurs_de_récoltes', 'herbier', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:scale:writingcase']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
