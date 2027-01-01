"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00325'
SCENE='E00325'
ROW={'origin': 'E00325', 'entrance_id': '100325', 'model': 'Cite7', 'sx': '1.435000015', 'sy': '1.083675623', 'sz': '1.215517296', 'shell_width': '23.878400245', 'shell_depth': '12.446897111', 'ground_storey_height': '3.891479162', 'upper_storey_height': '3.370231187', 'storeys': '3', 'door_width': '3.243100033', 'door_height': '2.971438558', 'door_local_x': '0.000000000', 'threshold_x': '2136.884186096', 'threshold_z': '1343.101470337', 'outward_x': '-0.502265533', 'outward_z': '0.864713441'}
PROFILE=['Atelier des plaques décorées', 'Atelier des plaques décorées', 'artisans préparent motifs civils et tuiles imaginaires', 'plaques_decorees', 'formes', 'effets', 'graphique', '6a5546', 'ac9674', '927b64', 'e3dac6', '554437', 'lowcase:tilemodel:pigmenttray']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
