"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04502'
SCENE='E04502'
ROW={'origin': 'E04502', 'entrance_id': '104502', 'model': 'Cite2', 'sx': '1.319999979', 'sy': '1.028908253', 'sz': '1.087068967', 'shell_width': '21.964799642', 'shell_depth': '11.131586226', 'ground_storey_height': '4.147529167', 'upper_storey_height': '3.199904666', 'storeys': '2', 'door_width': '2.983199951', 'door_height': '2.821266429', 'door_local_x': '0.000000000', 'threshold_x': '2407.399532166', 'threshold_z': '2240.069098816', 'outward_x': '-0.605571822', 'outward_z': '0.795790656'}
PROFILE=['Atelier des petits motifs de textile', 'Atelier des petits motifs de textile', 'occupants partagent textile et graphique', 'atelier_des_petits_motifs_de_textile', 'textile', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:weavepanel:slate']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
