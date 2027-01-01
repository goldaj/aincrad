"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03501'
SCENE='E03501'
ROW={'origin': 'E03501', 'entrance_id': '103501', 'model': 'Cite9', 'sx': '0.742777781', 'sy': '0.965560794', 'sz': '1.257758613', 'shell_width': '12.359822269', 'shell_depth': '12.879448196', 'ground_storey_height': '3.608300687', 'upper_storey_height': '3.002894069', 'storeys': '3', 'door_width': '1.678677784', 'door_height': '2.647567697', 'door_local_x': '0.000000000', 'threshold_x': '879.454765015', 'threshold_z': '2037.660902100', 'outward_x': '-0.547417151', 'outward_z': '-0.836859882'}
PROFILE=['Salle des dessins de carreaux de galerie', 'Salle des dessins de carreaux de galerie', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux_de_galerie', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:slate:measure']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
