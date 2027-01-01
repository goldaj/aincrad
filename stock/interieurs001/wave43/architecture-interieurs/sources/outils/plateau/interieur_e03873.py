"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03873'
SCENE='E03873'
ROW={'origin': 'E03873', 'entrance_id': '103873', 'model': 'Cite4', 'sx': '1.162222203', 'sy': '1.004973412', 'sz': '1.148275851', 'shell_width': '19.339377456', 'shell_depth': '11.758344712', 'ground_storey_height': '3.848043193', 'upper_storey_height': '3.125467310', 'storeys': '2', 'door_width': '2.626622179', 'door_height': '2.755637094', 'door_local_x': '0.000000000', 'threshold_x': '2777.233420410', 'threshold_z': '2121.604360352', 'outward_x': '-0.587926430', 'outward_z': '-0.808914404'}
PROFILE=['Atelier des semences de jardinières', 'Atelier des semences de jardinières', 'occupants partagent herbier et formes', 'atelier_des_semences_de_jardinières', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:seedbox:rake']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
