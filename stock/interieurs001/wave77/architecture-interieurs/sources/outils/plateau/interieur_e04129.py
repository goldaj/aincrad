"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04129'
SCENE='E04129'
ROW={'origin': 'E04129', 'entrance_id': '104129', 'model': 'Cite5', 'sx': '1.276666645', 'sy': '0.952500820', 'sz': '1.200862059', 'shell_width': '21.243732969', 'shell_depth': '12.296827483', 'ground_storey_height': '3.559495565', 'upper_storey_height': '2.962277551', 'storeys': '3', 'door_width': '2.885266617', 'door_height': '2.611757249', 'door_local_x': '0.000000000', 'threshold_x': '2697.467974548', 'threshold_z': '2177.148504639', 'outward_x': '0.586796424', 'outward_z': '0.809734498'}
PROFILE=['Atelier des peignes de toilette à bougie', 'Atelier des peignes de toilette à bougie', 'occupants partagent formes et effets', 'atelier_des_peignes_de_toilette_à_bougie', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:comb:candlestand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
