"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03863'
SCENE='E03863'
ROW={'origin': 'E03863', 'entrance_id': '103863', 'model': 'Cite9', 'sx': '0.807777801', 'sy': '1.104013920', 'sz': '1.184482740', 'shell_width': '13.441422613', 'shell_depth': '12.129103256', 'ground_storey_height': '4.125700018', 'upper_storey_height': '3.433483291', 'storeys': '3', 'door_width': '1.825577831', 'door_height': '3.027206168', 'door_local_x': '0.000000000', 'threshold_x': '2295.026913452', 'threshold_z': '2119.948188782', 'outward_x': '0.586513721', 'outward_z': '-0.809939291'}
PROFILE=['Atelier des peignes de coiffure éclairés', 'Atelier des peignes de coiffure éclairés', 'occupants partagent formes et effets', 'atelier_des_peignes_de_coiffure_éclairés', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:comb:candlestand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
