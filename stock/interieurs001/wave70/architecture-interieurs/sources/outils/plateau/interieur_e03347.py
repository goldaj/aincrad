"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03347'
SCENE='E03347'
ROW={'origin': 'E03347', 'entrance_id': '103347', 'model': 'Cite1', 'sx': '0.958888860', 'sy': '1.030566335', 'sz': '0.918103443', 'shell_width': '15.955910635', 'shell_depth': '9.401379258', 'ground_storey_height': '3.851226393', 'upper_storey_height': '3.205061301', 'storeys': '3', 'door_width': '2.167088824', 'door_height': '2.825812890', 'door_local_x': '0.000000000', 'threshold_x': '4821.253827133', 'threshold_z': '2005.808637695', 'outward_x': '-0.062964711', 'outward_z': '-0.998015754'}
PROFILE=['Atelier des peignes de dessin pour paravents', 'Atelier des peignes de dessin pour paravents', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_dessin_pour_paravents', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:comb:slate']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
