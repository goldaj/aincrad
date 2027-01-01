"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04036'
SCENE='E04036'
ROW={'origin': 'E04036', 'entrance_id': '104036', 'model': 'Cite6', 'sx': '0.865555555', 'sy': '0.939355075', 'sz': '1.120689656', 'shell_width': '14.402844436', 'shell_depth': '11.475862077', 'ground_storey_height': '3.786540309', 'upper_storey_height': '2.921394284', 'storeys': '2', 'door_width': '1.956155554', 'door_height': '2.575711617', 'door_local_x': '0.000000000', 'threshold_x': '2371.331217651', 'threshold_z': '2152.044768982', 'outward_x': '0.559626901', 'outward_z': '-0.828744672'}
PROFILE=['Maison des semenciers visiteurs', 'Maison des semenciers visiteurs', 'occupants partagent herbier et carte', 'maison_des_semenciers_visiteurs', 'herbier', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:seedbox:routeboard']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
