"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03243'
SCENE='E03243'
ROW={'origin': 'E03243', 'entrance_id': '103243', 'model': 'Cite0', 'sx': '0.930000021', 'sy': '1.032778144', 'sz': '1.037068982', 'shell_width': '15.475200343', 'shell_depth': '10.619586378', 'ground_storey_height': '3.954507513', 'upper_storey_height': '3.211940027', 'storeys': '2', 'door_width': '2.101800047', 'door_height': '2.831877671', 'door_local_x': '0.000000000', 'threshold_x': '1390.158666840', 'threshold_z': '1993.976321716', 'outward_x': '-0.373149711', 'outward_z': '0.927771143'}
PROFILE=['Maison des dessinateurs de jardins vivriers', 'Maison des dessinateurs de jardins vivriers', 'occupants partagent herbier et graphique', 'maison_des_dessinateurs_de_jardins_vivriers', 'herbier', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:herbariumopen:slate']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
