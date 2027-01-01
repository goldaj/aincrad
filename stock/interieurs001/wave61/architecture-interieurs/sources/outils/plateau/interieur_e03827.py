"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03827'
SCENE='E03827'
ROW={'origin': 'E03827', 'entrance_id': '103827', 'model': 'Cite8', 'sx': '0.958888898', 'sy': '1.055770278', 'sz': '1.072413807', 'shell_width': '15.955911261', 'shell_depth': '10.981517384', 'ground_storey_height': '4.042544394', 'upper_storey_height': '3.283445565', 'storeys': '2', 'door_width': '2.167088909', 'door_height': '2.894922102', 'door_local_x': '0.000000000', 'threshold_x': '1412.332519073', 'threshold_z': '2112.498779297', 'outward_x': '0.392016002', 'outward_z': '-0.919958398'}
PROFILE=['Atelier des supports de notices de halte de jardin', 'Atelier des supports de notices de halte de jardin', 'occupants partagent lettres et herbier', 'atelier_des_supports_de_notices_de_halte_de_jardin', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:rack:planter']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
