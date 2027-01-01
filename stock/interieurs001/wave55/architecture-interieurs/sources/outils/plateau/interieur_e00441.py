"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00441'
SCENE='E00441'
ROW={'origin': 'E00441', 'entrance_id': '100441', 'model': 'Cite2', 'sx': '0.865000026', 'sy': '0.997099757', 'sz': '1.006896544', 'shell_width': '14.393600438', 'shell_depth': '10.310620614', 'ground_storey_height': '4.019309121', 'upper_storey_height': '3.100980245', 'storeys': '2', 'door_width': '1.954900059', 'door_height': '2.734047534', 'door_local_x': '0.000000000', 'threshold_x': '3316.709201050', 'threshold_z': '1380.841635132', 'outward_x': '-0.359019609', 'outward_z': '0.933330017'}
PROFILE=['Cercle des lecteurs de marches historiques', 'Cercle des lecteurs de marches historiques', 'occupants partagent lettres et carte', 'cercle_des_lecteurs_de_marches_historiques', 'lettres', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bookrest:bridge']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
