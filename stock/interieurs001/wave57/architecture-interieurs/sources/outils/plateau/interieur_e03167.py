"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03167'
SCENE='E03167'
ROW={'origin': 'E03167', 'entrance_id': '103167', 'model': 'Cite0', 'sx': '1.018333308', 'sy': '1.079313517', 'sz': '1.152586177', 'shell_width': '16.945066250', 'shell_depth': '11.802482458', 'ground_storey_height': '4.132691455', 'upper_storey_height': '3.356665037', 'storeys': '2', 'door_width': '2.301433277', 'door_height': '2.959477663', 'door_local_x': '0.000000000', 'threshold_x': '3432.338476257', 'threshold_z': '1981.192012329', 'outward_x': '0.223420246', 'outward_z': '0.974722214'}
PROFILE=['Salle des dessins de carreaux de fenêtre', 'Salle des dessins de carreaux de fenêtre', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux_de_fenêtre', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:slate:measure']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
