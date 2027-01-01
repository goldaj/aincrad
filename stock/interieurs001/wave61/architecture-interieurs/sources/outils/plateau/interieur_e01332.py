"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01332'
SCENE='E01332'
ROW={'origin': 'E01332', 'entrance_id': '101332', 'model': 'Cite3', 'sx': '0.807222237', 'sy': '1.065371752', 'sz': '1.132758639', 'shell_width': '13.432178018', 'shell_depth': '11.599448461', 'ground_storey_height': '3.825749961', 'upper_storey_height': '3.313306148', 'storeys': '3', 'door_width': '1.824322255', 'door_height': '2.921249343', 'door_local_x': '0.000000000', 'threshold_x': '1401.932673950', 'threshold_z': '1610.850881348', 'outward_x': '0.655663748', 'outward_z': '-0.755053011'}
PROFILE=['Maison des sonneurs des heures de fête', 'Maison des sonneurs des heures de fête', 'occupants partagent formes et lettres', 'maison_des_sonneurs_des_heures_de_fête', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:bell:quillstand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
