"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03217'
SCENE='E03217'
ROW={'origin': 'E03217', 'entrance_id': '103217', 'model': 'Cite1', 'sx': '0.824999979', 'sy': '1.014589429', 'sz': '1.103448253', 'shell_width': '13.727999658', 'shell_depth': '11.299310107', 'ground_storey_height': '3.791520696', 'upper_storey_height': '3.155373124', 'storeys': '3', 'door_width': '1.864499954', 'door_height': '2.782004214', 'door_local_x': '0.000000000', 'threshold_x': '2375.514048462', 'threshold_z': '1989.533560181', 'outward_x': '-0.496671032', 'outward_z': '0.867938873'}
PROFILE=['Atelier des reliefs de plafond', 'Atelier des reliefs de plafond', 'occupants partagent formes et graphique', 'atelier_des_reliefs_de_plafond', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:moulding:candlestand']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
