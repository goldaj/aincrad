"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01079'
SCENE='E01079'
ROW={'origin': 'E01079', 'entrance_id': '101079', 'model': 'Cite7', 'sx': '1.306666656', 'sy': '1.091802597', 'sz': '1.056034483', 'shell_width': '21.742933160', 'shell_depth': '10.813793108', 'ground_storey_height': '3.920663126', 'upper_storey_height': '3.395506077', 'storeys': '3', 'door_width': '2.953066643', 'door_height': '2.993722721', 'door_local_x': '0.000000000', 'threshold_x': '3931.734333191', 'threshold_z': '1557.354037170', 'outward_x': '-0.544785393', 'outward_z': '0.838575504'}
PROFILE=['Maison des petits bougeoirs du soir', 'Maison des petits bougeoirs du soir', 'occupants partagent formes et lettres', 'maison_des_petits_bougeoirs_du_soir', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:candlestand:bookrest']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
