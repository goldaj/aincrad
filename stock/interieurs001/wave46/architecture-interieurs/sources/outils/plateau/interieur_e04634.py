"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04634'
SCENE='E04634'
ROW={'origin': 'E04634', 'entrance_id': '104634', 'model': 'Cite10', 'sx': '1.244444452', 'sy': '0.946105063', 'sz': '0.910344843', 'shell_width': '20.707555685', 'shell_depth': '9.321931190', 'ground_storey_height': '3.813749509', 'upper_storey_height': '2.942386746', 'storeys': '2', 'door_width': '2.812444462', 'door_height': '2.594220083', 'door_local_x': '0.000000000', 'threshold_x': '3836.917568817', 'threshold_z': '2251.315140991', 'outward_x': '0.248351766', 'outward_z': '-0.968669913'}
PROFILE=['Salle des cartes de chemin', 'Salle des cartes de chemin', 'occupants partagent carte et lettres', 'salle_des_cartes_de_chemin', 'carte', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bridge:ledgeropen']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
