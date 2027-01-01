"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01910'
SCENE='E01910'
ROW={'origin': 'E01910', 'entrance_id': '101910', 'model': 'Cite2', 'sx': '0.940555551', 'sy': '0.970922410', 'sz': '1.170689665', 'shell_width': '15.650844369', 'shell_depth': '11.987862172', 'ground_storey_height': '3.913788237', 'upper_storey_height': '3.019568697', 'storeys': '2', 'door_width': '2.125655545', 'door_height': '2.662269250', 'door_local_x': '0.000000000', 'threshold_x': '1785.034688110', 'threshold_z': '1730.536796265', 'outward_x': '-0.436330738', 'outward_z': '-0.899786356'}
PROFILE=['Atelier des maquettes de passages', 'Atelier des maquettes de passages', 'occupants partagent maquette et carte', 'maquettes_de_passages', 'maquette', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bridge:routeboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
