"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00686'
SCENE='E00686'
ROW={'origin': 'E00686', 'entrance_id': '100686', 'model': 'Cite6', 'sx': '0.863333347', 'sy': '1.033880115', 'sz': '0.963793099', 'shell_width': '14.365866887', 'shell_depth': '9.869241332', 'ground_storey_height': '4.167570742', 'upper_storey_height': '3.215367156', 'storeys': '2', 'door_width': '1.951133363', 'door_height': '2.834899274', 'door_local_x': '0.000000000', 'threshold_x': '2505.864093018', 'threshold_z': '1454.877886658', 'outward_x': '-0.532137626', 'outward_z': '0.846657869'}
PROFILE=['Maison des toupies peintes en famille', 'Maison des toupies peintes en famille', 'occupants partagent jetons et graphique', 'maison_des_toupies_peintes_en_famille', 'jetons', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:top:slate']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
