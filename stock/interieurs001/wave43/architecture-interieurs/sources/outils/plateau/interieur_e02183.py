"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02183'
SCENE='E02183'
ROW={'origin': 'E02183', 'entrance_id': '102183', 'model': 'Cite7', 'sx': '1.289444401', 'sy': '1.076687813', 'sz': '1.217241430', 'shell_width': '21.456354828', 'shell_depth': '12.464552246', 'ground_storey_height': '3.866385936', 'upper_storey_height': '3.348499098', 'storeys': '3', 'door_width': '2.914144346', 'door_height': '2.952277983', 'door_local_x': '0.000000000', 'threshold_x': '4024.447632751', 'threshold_z': '1794.245994263', 'outward_x': '-0.289198883', 'outward_z': '0.957269035'}
PROFILE=['Bureau des esquisses de chemin', 'Bureau des esquisses de chemin', 'occupants partagent carte et graphique', 'bureau_des_esquisses_de_chemin', 'carte', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bridge:slate']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
