"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01649'
SCENE='E01649'
ROW={'origin': 'E01649', 'entrance_id': '101649', 'model': 'Cite0', 'sx': '0.969444417', 'sy': '1.075184345', 'sz': '1.041379294', 'shell_width': '16.131555106', 'shell_depth': '10.663723966', 'ground_storey_height': '4.116880858', 'upper_storey_height': '3.343823314', 'storeys': '2', 'door_width': '2.190944383', 'door_height': '2.948155475', 'door_local_x': '0.000000000', 'threshold_x': '4262.913867340', 'threshold_z': '1688.804819336', 'outward_x': '-0.312500723', 'outward_z': '0.949917522'}
PROFILE=['Salon des joueurs de patience', 'Salon des joueurs de patience', 'occupants partagent jetons et formes', 'salon_des_joueurs_de_patience', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:top:bookrest']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
