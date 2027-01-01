"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00386'
SCENE='E00386'
ROW={'origin': 'E00386', 'entrance_id': '100386', 'model': 'Cite11', 'sx': '1.196111126', 'sy': '1.048843741', 'sz': '1.263793136', 'shell_width': '19.903289142', 'shell_depth': '12.941241711', 'ground_storey_height': '3.766397875', 'upper_storey_height': '3.261904036', 'storeys': '3', 'door_width': '2.703211145', 'door_height': '2.875929539', 'door_local_x': '0.000000000', 'threshold_x': '3214.254403687', 'threshold_z': '1363.254206543', 'outward_x': '-0.384134185', 'outward_z': '0.923277276'}
PROFILE=['Maison des guides et semenciers', 'Maison des guides et semenciers', 'occupants partagent carte et herbier', 'maison_des_guides_et_semenciers', 'carte', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:routeboard:seedbox']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
