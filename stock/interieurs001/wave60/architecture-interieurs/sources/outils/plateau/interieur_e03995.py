"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03995'
SCENE='E03995'
ROW={'origin': 'E03995', 'entrance_id': '103995', 'model': 'Cite8', 'sx': '0.969444436', 'sy': '0.984953225', 'sz': '1.169827590', 'shell_width': '16.131555423', 'shell_depth': '11.979034520', 'ground_storey_height': '3.771385897', 'upper_storey_height': '3.063204529', 'storeys': '2', 'door_width': '2.190944426', 'door_height': '2.700741742', 'door_local_x': '0.000000000', 'threshold_x': '1180.249904480', 'threshold_z': '2143.739254761', 'outward_x': '0.432400533', 'outward_z': '-0.901681640'}
PROFILE=["Salle des dessins de carreaux de jardin d'hiver", "Salle des dessins de carreaux de jardin d'hiver", 'occupants partagent graphique et herbier', "salle_des_dessins_de_carreaux_de_jardin_d'hiver", 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:slate:planter']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
