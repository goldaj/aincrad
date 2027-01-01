"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04076'
SCENE='E04076'
ROW={'origin': 'E04076', 'entrance_id': '104076', 'model': 'Cite5', 'sx': '1.292222269', 'sy': '0.996295273', 'sz': '0.950862055', 'shell_width': '21.502578563', 'shell_depth': '9.736827442', 'ground_storey_height': '3.723155436', 'upper_storey_height': '3.098478300', 'storeys': '3', 'door_width': '2.920422329', 'door_height': '2.731841639', 'door_local_x': '0.000000000', 'threshold_x': '4203.659931793', 'threshold_z': '2159.204616699', 'outward_x': '0.398428920', 'outward_z': '-0.917199213'}
PROFILE=['Cercle des mémoires écrites', 'Cercle des mémoires écrites', 'occupants partagent souvenirs et lettres', 'cercle_des_mémoires_écrites', 'souvenirs', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:memorybox:writingcase']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
