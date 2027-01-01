"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01419'
SCENE='E01419'
ROW={'origin': 'E01419', 'entrance_id': '101419', 'model': 'Cite6', 'sx': '1.362777719', 'sy': '1.039518356', 'sz': '0.913793089', 'shell_width': '22.676621252', 'shell_depth': '9.357241229', 'ground_storey_height': '4.190298494', 'upper_storey_height': '3.232902088', 'storeys': '2', 'door_width': '3.079877646', 'door_height': '2.850359333', 'door_local_x': '0.000000000', 'threshold_x': '3992.776645203', 'threshold_z': '1633.409742126', 'outward_x': '0.625515050', 'outward_z': '-0.780212101'}
PROFILE=['Atelier des brodeurs de marque-pages', 'Atelier des brodeurs de marque-pages', 'occupants partagent textile et volumes', 'brodeurs_de_marque-pages', 'textile', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:weavepanel:bookrest']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
