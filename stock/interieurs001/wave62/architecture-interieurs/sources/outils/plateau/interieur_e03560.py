"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03560'
SCENE='E03560'
ROW={'origin': 'E03560', 'entrance_id': '103560', 'model': 'Cite0', 'sx': '1.197777761', 'sy': '1.055945158', 'sz': '0.893965540', 'shell_width': '19.931021950', 'shell_depth': '9.154207131', 'ground_storey_height': '4.043214010', 'upper_storey_height': '3.283989441', 'storeys': '2', 'door_width': '2.706977741', 'door_height': '2.895401623', 'door_local_x': '0.000000000', 'threshold_x': '2584.613670349', 'threshold_z': '2060.110650940', 'outward_x': '0.625651188', 'outward_z': '0.780102936'}
PROFILE=['Atelier des supports de notices de fête de jardin', 'Atelier des supports de notices de fête de jardin', 'occupants partagent lettres et herbier', 'atelier_des_supports_de_notices_de_fête_de_jardin', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:rack:planter']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
