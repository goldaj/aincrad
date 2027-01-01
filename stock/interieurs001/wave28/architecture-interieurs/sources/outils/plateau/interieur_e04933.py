"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04933'
SCENE='E04933'
ROW={'origin': 'E04933', 'entrance_id': '104933', 'model': 'Cite11', 'sx': '1.138333329', 'sy': '1.032969356', 'sz': '1.256896614', 'shell_width': '18.941866601', 'shell_depth': '12.870621331', 'ground_storey_height': '3.709392956', 'upper_storey_height': '3.212534696', 'storeys': '3', 'door_width': '2.572633324', 'door_height': '2.832401973', 'door_local_x': '0.000000000', 'threshold_x': '3706.487619934', 'threshold_z': '2311.090251465', 'outward_x': '0.513990472', 'outward_z': '0.857795894'}
PROFILE=['Cercle des contenants de graines', 'Cercle des contenants de graines', 'occupants partagent herbier et formes', 'cercle_des_contenants_de_graines', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:planter:seedbox']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
