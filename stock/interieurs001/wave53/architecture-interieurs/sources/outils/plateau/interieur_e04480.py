"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04480'
SCENE='E04480'
ROW={'origin': 'E04480', 'entrance_id': '104480', 'model': 'Cite10', 'sx': '0.741111126', 'sy': '0.996207416', 'sz': '1.206034498', 'shell_width': '12.332089137', 'shell_depth': '12.349793259', 'ground_storey_height': '4.015712094', 'upper_storey_height': '3.098205064', 'storeys': '2', 'door_width': '1.674911145', 'door_height': '2.731600735', 'door_local_x': '0.000000000', 'threshold_x': '2950.646785278', 'threshold_z': '2225.296631470', 'outward_x': '0.313661014', 'outward_z': '-0.949535027'}
PROFILE=['Salle des moulures de coffre', 'Salle des moulures de coffre', 'occupants partagent formes et graphique', 'salle_des_moulures_de_coffre', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:moulding:measure']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
