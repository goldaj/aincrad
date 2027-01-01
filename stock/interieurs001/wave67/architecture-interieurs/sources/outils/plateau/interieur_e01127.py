"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01127'
SCENE='E01127'
ROW={'origin': 'E01127', 'entrance_id': '101127', 'model': 'Cite0', 'sx': '0.852777770', 'sy': '1.076078415', 'sz': '1.220689683', 'shell_width': '14.190222101', 'shell_depth': '12.499862352', 'ground_storey_height': '4.120304251', 'upper_storey_height': '3.346603870', 'storeys': '2', 'door_width': '1.927277761', 'door_height': '2.950607014', 'door_local_x': '0.000000000', 'threshold_x': '1690.162922668', 'threshold_z': '1560.181679077', 'outward_x': '-0.514738840', 'outward_z': '-0.857347028'}
PROFILE=['Atelier des pochoirs pour tissage de couvertures', 'Atelier des pochoirs pour tissage de couvertures', 'occupants partagent formes et graphique', 'atelier_des_pochoirs_pour_tissage_de_couvertures', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:weavepanel:breadboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
