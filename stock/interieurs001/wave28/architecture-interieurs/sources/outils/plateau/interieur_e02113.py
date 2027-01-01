"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02113'
SCENE='E02113'
ROW={'origin': 'E02113', 'entrance_id': '102113', 'model': 'Cite0', 'sx': '1.202222250', 'sy': '1.036206245', 'sz': '1.229310371', 'shell_width': '20.004978246', 'shell_depth': '12.588138202', 'ground_storey_height': '3.967633714', 'upper_storey_height': '3.222601423', 'storeys': '2', 'door_width': '2.717022286', 'door_height': '2.841277525', 'door_local_x': '0.000000000', 'threshold_x': '1663.578064575', 'threshold_z': '1769.899053955', 'outward_x': '-0.449942584', 'outward_z': '-0.893057485'}
PROFILE=['Atelier des modèles de bordures', 'Atelier des modèles de bordures', 'occupants partagent maquette et graphique', 'atelier_des_modèles_de_bordures', 'maquette', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:modelarch:pigmenttray']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
