"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03412'
SCENE='E03412'
ROW={'origin': 'E03412', 'entrance_id': '103412', 'model': 'Cite9', 'sx': '1.263333280', 'sy': '1.059462905', 'sz': '0.936206915', 'shell_width': '21.021865787', 'shell_depth': '9.586758814', 'ground_storey_height': '3.959212876', 'upper_storey_height': '3.294929634', 'storeys': '3', 'door_width': '2.855133214', 'door_height': '2.905047285', 'door_local_x': '0.000000000', 'threshold_x': '2996.419916840', 'threshold_z': '2019.164048157', 'outward_x': '0.310842324', 'outward_z': '-0.950461493'}
PROFILE=['Salle des notes de plantes locales', 'Salle des notes de plantes locales', 'amateurs classent feuilles et plans de culture', 'notes_plantes_locales', 'herbier', 'effets', 'volumes', '594739', '9b826b', '6c8390', 'ded9ca', '44372c', 'lowcase:herbariumopen:routeboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
