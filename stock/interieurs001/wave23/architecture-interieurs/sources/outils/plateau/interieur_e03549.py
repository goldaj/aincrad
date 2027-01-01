"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03549'
SCENE='E03549'
ROW={'origin': 'E03549', 'entrance_id': '103549', 'model': 'Cite4', 'sx': '0.719444430', 'sy': '0.993383586', 'sz': '1.179310341', 'shell_width': '11.971555317', 'shell_depth': '12.076137888', 'ground_storey_height': '3.803665752', 'upper_storey_height': '3.089422954', 'storeys': '2', 'door_width': '1.625944412', 'door_height': '2.723857794', 'door_local_x': '0.000000000', 'threshold_x': '1888.227008362', 'threshold_z': '2058.807520447', 'outward_x': '-0.674560130', 'outward_z': '0.738219907'}
PROFILE=['Atelier des maquettes d entrées', 'Atelier des maquettes d entrées', 'bâtisseurs préparent petits assemblages de portes', 'maquettes_entrees', 'maquette', 'effets', 'plans', '6a5546', 'ac9674', '927b64', 'e3dac6', '554437', 'chestdesk:modelarch:moulding']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
