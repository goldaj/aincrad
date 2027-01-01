"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02799'
SCENE='E02799'
ROW={'origin': 'E02799', 'entrance_id': '102799', 'model': 'Cite9', 'sx': '1.206666621', 'sy': '1.071410060', 'sz': '0.854310322', 'shell_width': '20.078932574', 'shell_depth': '8.748137694', 'ground_storey_height': '4.003859394', 'upper_storey_height': '3.332085286', 'storeys': '3', 'door_width': '2.727066563', 'door_height': '2.937806384', 'door_local_x': '0.000000000', 'threshold_x': '2308.384043732', 'threshold_z': '1897.897406616', 'outward_x': '0.517579077', 'outward_z': '-0.855635378'}
PROFILE=['Bureau des pesées des échantillons de jardin', 'Bureau des pesées des échantillons de jardin', 'occupants partagent formes et herbier', 'bureau_des_pesées_des_échantillons_de_jardin', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:scale:planter']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
