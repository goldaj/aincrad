"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02234'
SCENE='E02234'
ROW={'origin': 'E02234', 'entrance_id': '102234', 'model': 'Cite8', 'sx': '0.749999974', 'sy': '0.946777165', 'sz': '1.043965504', 'shell_width': '12.479999563', 'shell_depth': '10.690206756', 'ground_storey_height': '3.625209765', 'upper_storey_height': '2.944476983', 'storeys': '2', 'door_width': '1.694999941', 'door_height': '2.596062986', 'door_local_x': '0.000000000', 'threshold_x': '3991.661501923', 'threshold_z': '1803.008043823', 'outward_x': '-0.312169126', 'outward_z': '0.950026545'}
PROFILE=["Atelier des poids à bouteilles d'atelier", "Atelier des poids à bouteilles d'atelier", 'occupants partagent formes et graphique', "atelier_des_poids_à_bouteilles_d'atelier", 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bottle:scale']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
