"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01477'
SCENE='E01477'
ROW={'origin': 'E01477', 'entrance_id': '101477', 'model': 'Cite0', 'sx': '0.760555551', 'sy': '1.049959421', 'sz': '1.010344812', 'shell_width': '12.655644369', 'shell_depth': '10.345930878', 'ground_storey_height': '4.020294624', 'upper_storey_height': '3.265373800', 'storeys': '2', 'door_width': '1.718855545', 'door_height': '2.878988733', 'door_local_x': '0.000000000', 'threshold_x': '3037.966542053', 'threshold_z': '1653.275899963', 'outward_x': '-0.501359727', 'outward_z': '0.865238941'}
PROFILE=['Atelier des cartes des jardins et semis', 'Atelier des cartes des jardins et semis', 'occupants partagent carte et herbier', 'cartes_des_jardins_et_semis', 'carte', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:routeboard:seedbox']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
