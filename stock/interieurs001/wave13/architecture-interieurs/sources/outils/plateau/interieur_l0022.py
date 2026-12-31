"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0022'
SCENE='L0022'
ROW={'origin': 'L0022', 'entrance_id': '300022', 'model': 'Logette1', 'sx': '1.385856547', 'sy': '1.054100037', 'sz': '1.314612196', 'shell_width': '12.927269871', 'shell_depth': '8.287315284', 'ground_storey_height': '4.268051048', 'upper_storey_height': '3.490125221', 'storeys': '2', 'door_width': '2.558291186', 'door_height': '3.032645805', 'door_local_x': '-4.167270637', 'threshold_x': '2366.666365749', 'threshold_z': '3176.680541879', 'outward_x': '0.228860884', 'outward_z': '-0.973459139'}
PROFILE=['Foyer du père et des petits bâtisseurs', 'Foyer du père et des petits bâtisseurs', 'famille assemblant modèles de ponts', 'family_miniatures', 'maquette', 'effets', 'plans', '61603d', 'a7b268', '575685', 'dae8bc', '755671', 'vie']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
