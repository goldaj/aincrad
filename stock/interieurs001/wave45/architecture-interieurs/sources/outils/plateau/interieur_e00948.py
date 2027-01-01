"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00948'
SCENE='E00948'
ROW={'origin': 'E00948', 'entrance_id': '100948', 'model': 'Cite3', 'sx': '1.416666691', 'sy': '0.987761080', 'sz': '0.907758631', 'shell_width': '23.573333738', 'shell_depth': '9.295448378', 'ground_storey_height': '3.547050039', 'upper_storey_height': '3.071936960', 'storeys': '3', 'door_width': '3.201666722', 'door_height': '2.708440882', 'door_local_x': '0.000000000', 'threshold_x': '1615.058364868', 'threshold_z': '1525.145120850', 'outward_x': '0.518176266', 'outward_z': '0.855273849'}
PROFILE=['Atelier des caches de documents', 'Atelier des caches de documents', 'occupants partagent lettres et formes', 'atelier_des_caches_de_documents', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:memorybox:writingcase']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
