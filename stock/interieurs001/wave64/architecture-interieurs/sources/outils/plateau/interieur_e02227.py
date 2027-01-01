"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02227'
SCENE='E02227'
ROW={'origin': 'E02227', 'entrance_id': '102227', 'model': 'Cite11', 'sx': '1.147777829', 'sy': '1.155142188', 'sz': '0.821551699', 'shell_width': '19.099023068', 'shell_depth': '8.412689400', 'ground_storey_height': '4.148115597', 'upper_storey_height': '3.592492205', 'storeys': '3', 'door_width': '2.593977893', 'door_height': '3.167399880', 'door_local_x': '0.000000000', 'threshold_x': '4050.263166656', 'threshold_z': '1800.121474304', 'outward_x': '-0.322596093', 'outward_z': '0.946536719'}
PROFILE=['Atelier des carreaux de salles de danse de printemps', 'Atelier des carreaux de salles de danse de printemps', 'occupants partagent graphique et herbier', 'atelier_des_carreaux_de_salles_de_danse_de_printemps', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:tilemodel:planter']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
