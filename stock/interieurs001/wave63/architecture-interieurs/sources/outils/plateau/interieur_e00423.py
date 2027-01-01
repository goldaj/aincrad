"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00423'
SCENE='E00423'
ROW={'origin': 'E00423', 'entrance_id': '100423', 'model': 'Cite3', 'sx': '1.198333340', 'sy': '1.039770365', 'sz': '0.967241410', 'shell_width': '19.940266775', 'shell_depth': '9.904552039', 'ground_storey_height': '3.733815380', 'upper_storey_height': '3.233685834', 'storeys': '3', 'door_width': '2.708233348', 'door_height': '2.851050340', 'door_local_x': '0.000000000', 'threshold_x': '3387.323081512', 'threshold_z': '1365.307802734', 'outward_x': '0.325733181', 'outward_z': '-0.945461736'}
PROFILE=['Cercle des lecteurs de contes de voyageurs et jardiniers', 'Cercle des lecteurs de contes de voyageurs et jardiniers', 'occupants partagent lettres et carte', 'cercle_des_lecteurs_de_contes_de_voyageurs_et_jardiniers', 'lettres', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:bookrest:bridge']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
