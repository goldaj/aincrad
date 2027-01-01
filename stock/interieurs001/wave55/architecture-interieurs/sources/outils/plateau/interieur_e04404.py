"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04404'
SCENE='E04404'
ROW={'origin': 'E04404', 'entrance_id': '104404', 'model': 'Cite3', 'sx': '1.218888871', 'sy': '1.093396902', 'sz': '1.167241400', 'shell_width': '20.282310815', 'shell_depth': '11.952551934', 'ground_storey_height': '3.926388275', 'upper_storey_height': '3.400464365', 'storeys': '3', 'door_width': '2.754688849', 'door_height': '2.998094306', 'door_local_x': '0.000000000', 'threshold_x': '2694.770945435', 'threshold_z': '2215.077879944', 'outward_x': '-0.625651204', 'outward_z': '-0.780102924'}
PROFILE=['Salle des moulures de rayonnage', 'Salle des moulures de rayonnage', 'occupants partagent formes et graphique', 'salle_des_moulures_de_rayonnage', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:moulding:scale']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
