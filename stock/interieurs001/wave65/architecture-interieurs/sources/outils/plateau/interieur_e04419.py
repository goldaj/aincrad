"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04419'
SCENE='E04419'
ROW={'origin': 'E04419', 'entrance_id': '104419', 'model': 'Cite7', 'sx': '1.002222215', 'sy': '1.026531577', 'sz': '0.865517260', 'shell_width': '16.676977650', 'shell_depth': '8.862896739', 'ground_storey_height': '3.686274893', 'upper_storey_height': '3.192513205', 'storeys': '3', 'door_width': '2.265022205', 'door_height': '2.814749584', 'door_local_x': '0.000000000', 'threshold_x': '844.175725861', 'threshold_z': '2218.001282654', 'outward_x': '0.560927997', 'outward_z': '-0.827864592'}
PROFILE=['Salle des moulures de panneaux de jardin nocturne', 'Salle des moulures de panneaux de jardin nocturne', 'occupants partagent formes et herbier', 'salle_des_moulures_de_panneaux_de_jardin_nocturne', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:moulding:rake']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
