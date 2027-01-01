"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01000'
SCENE='E01000'
ROW={'origin': 'E01000', 'entrance_id': '101000', 'model': 'Cite5', 'sx': '1.327777835', 'sy': '1.063157201', 'sz': '1.232758638', 'shell_width': '22.094223167', 'shell_depth': '12.623448448', 'ground_storey_height': '3.973018459', 'upper_storey_height': '3.306418895', 'storeys': '3', 'door_width': '3.000777906', 'door_height': '2.915177045', 'door_local_x': '0.000000000', 'threshold_x': '2778.949556274', 'threshold_z': '1539.796663818', 'outward_x': '0.316808061', 'outward_z': '0.948489669'}
PROFILE=['Atelier des flacons pour teinture de navettes', 'Atelier des flacons pour teinture de navettes', 'occupants partagent formes et effets', 'atelier_des_flacons_pour_teinture_de_navettes', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bottle:shuttle']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
