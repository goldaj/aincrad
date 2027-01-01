"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00927'
SCENE='E00927'
ROW={'origin': 'E00927', 'entrance_id': '100927', 'model': 'Cite4', 'sx': '0.891111095', 'sy': '1.093412876', 'sz': '1.125862022', 'shell_width': '14.828088621', 'shell_depth': '11.528827104', 'ground_storey_height': '4.186677903', 'upper_storey_height': '3.400514045', 'storeys': '2', 'door_width': '2.013911075', 'door_height': '2.998138106', 'door_local_x': '0.000000000', 'threshold_x': '3693.429557724', 'threshold_z': '1520.625305176', 'outward_x': '-0.116324054', 'outward_z': '0.993211314'}
PROFILE=['Maison des sonneurs des heures de repas', 'Maison des sonneurs des heures de repas', 'occupants partagent formes et lettres', 'maison_des_sonneurs_des_heures_de_repas', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:bell:breadboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
