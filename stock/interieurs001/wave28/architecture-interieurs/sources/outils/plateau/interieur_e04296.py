"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04296'
SCENE='E04296'
ROW={'origin': 'E04296', 'entrance_id': '104296', 'model': 'Cite9', 'sx': '0.786111139', 'sy': '1.063693047', 'sz': '0.979310332', 'shell_width': '13.080889345', 'shell_depth': '10.028137803', 'ground_storey_height': '3.975020915', 'upper_storey_height': '3.308085375', 'storeys': '3', 'door_width': '1.776611173', 'door_height': '2.916646334', 'door_local_x': '0.000000000', 'threshold_x': '4392.509061584', 'threshold_z': '2206.055567322', 'outward_x': '-0.361136362', 'outward_z': '0.932513017'}
PROFILE=['Cercle des couleurs de jardin', 'Cercle des couleurs de jardin', 'occupants partagent herbier et graphique', 'cercle_des_couleurs_de_jardin', 'herbier', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:herbariumopen:slate']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
