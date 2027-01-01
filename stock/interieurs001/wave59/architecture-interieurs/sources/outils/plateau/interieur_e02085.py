"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02085'
SCENE='E02085'
ROW={'origin': 'E02085', 'entrance_id': '102085', 'model': 'Cite1', 'sx': '1.051666636', 'sy': '1.038980961', 'sz': '1.045689659', 'shell_width': '17.499732821', 'shell_depth': '10.707862104', 'ground_storey_height': '3.882671851', 'upper_storey_height': '3.231230788', 'storeys': '3', 'door_width': '2.376766597', 'door_height': '2.848885795', 'door_local_x': '0.000000000', 'threshold_x': '1267.016432190', 'threshold_z': '1774.435935669', 'outward_x': '-0.689872284', 'outward_z': '0.723931096'}
PROFILE=['Atelier des carreaux de salles de repas', 'Atelier des carreaux de salles de repas', 'occupants partagent graphique et formes', 'atelier_des_carreaux_de_salles_de_repas', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:tilemodel:breadboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
