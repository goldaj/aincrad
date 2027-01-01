"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01847'
SCENE='E01847'
ROW={'origin': 'E01847', 'entrance_id': '101847', 'model': 'Cite7', 'sx': '1.112777835', 'sy': '1.168683767', 'sz': '1.104310320', 'shell_width': '18.516623169', 'shell_depth': '11.308137679', 'ground_storey_height': '4.196743408', 'upper_storey_height': '3.634606516', 'storeys': '3', 'door_width': '2.514877906', 'door_height': '3.204530890', 'door_local_x': '0.000000000', 'threshold_x': '2376.981959076', 'threshold_z': '1725.889767456', 'outward_x': '0.138308871', 'outward_z': '0.990389144'}
PROFILE=['Atelier des carreaux de salles de danse', 'Atelier des carreaux de salles de danse', 'occupants partagent graphique et formes', 'atelier_des_carreaux_de_salles_de_danse', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:tilemodel:bell']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
