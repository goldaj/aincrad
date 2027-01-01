"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03179'
SCENE='E03179'
ROW={'origin': 'E03179', 'entrance_id': '103179', 'model': 'Cite4', 'sx': '1.203333330', 'sy': '1.043902636', 'sz': '0.874137943', 'shell_width': '20.023466610', 'shell_depth': '8.951172536', 'ground_storey_height': '3.997103192', 'upper_storey_height': '3.246537197', 'storeys': '2', 'door_width': '2.719533326', 'door_height': '2.862381027', 'door_local_x': '0.000000000', 'threshold_x': '4733.919998016', 'threshold_z': '1981.494794312', 'outward_x': '0.500453395', 'outward_z': '0.865763478'}
PROFILE=['Salle des dessins de carreaux de halles', 'Salle des dessins de carreaux de halles', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux_de_halles', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:slate:moulding']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
