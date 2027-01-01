"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04507'
SCENE='E04507'
ROW={'origin': 'E04507', 'entrance_id': '104507', 'model': 'Cite8', 'sx': '1.296666612', 'sy': '1.083367348', 'sz': '0.982758643', 'shell_width': '21.576532430', 'shell_depth': '10.063448500', 'ground_storey_height': '4.148213574', 'upper_storey_height': '3.369272451', 'storeys': '2', 'door_width': '2.930466544', 'door_height': '2.970593267', 'door_local_x': '0.000000000', 'threshold_x': '3330.721425018', 'threshold_z': '2231.426975098', 'outward_x': '0.304365600', 'outward_z': '-0.952555291'}
PROFILE=['Salle des dessins de carreaux', 'Salle des dessins de carreaux', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:tilemodel:scale']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
