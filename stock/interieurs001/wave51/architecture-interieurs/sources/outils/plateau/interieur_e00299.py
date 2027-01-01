"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00299'
SCENE='E00299'
ROW={'origin': 'E00299', 'entrance_id': '100299', 'model': 'Cite3', 'sx': '1.380555551', 'sy': '0.973311126', 'sz': '0.905172436', 'shell_width': '22.972444376', 'shell_depth': '9.268965745', 'ground_storey_height': '3.495160254', 'upper_storey_height': '3.026997603', 'storeys': '3', 'door_width': '3.120055546', 'door_height': '2.668819108', 'door_local_x': '0.000000000', 'threshold_x': '3638.495731888', 'threshold_z': '1333.542359619', 'outward_x': '-0.175710369', 'outward_z': '0.984441906'}
PROFILE=['Atelier des gabarits de fenêtres', 'Atelier des gabarits de fenêtres', 'occupants partagent formes et graphique', 'atelier_des_gabarits_de_fenêtres', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:modelarch:scale']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
