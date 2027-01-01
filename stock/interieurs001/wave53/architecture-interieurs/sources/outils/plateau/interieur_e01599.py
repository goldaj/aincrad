"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01599'
SCENE='E01599'
ROW={'origin': 'E01599', 'entrance_id': '101599', 'model': 'Cite6', 'sx': '1.128888900', 'sy': '1.028927922', 'sz': '1.031896517', 'shell_width': '18.784711297', 'shell_depth': '10.566620336', 'ground_storey_height': '4.147608455', 'upper_storey_height': '3.199965838', 'storeys': '2', 'door_width': '2.551288914', 'door_height': '2.821320363', 'door_local_x': '0.000000000', 'threshold_x': '1711.859863281', 'threshold_z': '1670.177369385', 'outward_x': '-0.526213922', 'outward_z': '-0.850352226'}
PROFILE=['Atelier des bordures de nappes', 'Atelier des bordures de nappes', 'occupants partagent formes et graphique', 'atelier_des_bordures_de_nappes', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:weavepanel:comb']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
