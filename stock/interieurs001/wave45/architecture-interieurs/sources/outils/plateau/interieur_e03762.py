"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03762'
SCENE='E03762'
ROW={'origin': 'E03762', 'entrance_id': '103762', 'model': 'Cite5', 'sx': '0.917222217', 'sy': '1.072891712', 'sz': '0.863793127', 'shell_width': '15.262577686', 'shell_depth': '8.845241623', 'ground_storey_height': '4.009396328', 'upper_storey_height': '3.336693225', 'storeys': '3', 'door_width': '2.072922210', 'door_height': '2.941869075', 'door_local_x': '0.000000000', 'threshold_x': '3118.786139603', 'threshold_z': '2098.727834473', 'outward_x': '0.274966196', 'outward_z': '-0.961453894'}
PROFILE=['Salle des dessins de carreaux', 'Salle des dessins de carreaux', 'occupants partagent graphique et lettres', 'salle_des_dessins_de_carreaux', 'graphique', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:tilemodel:quillstand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
