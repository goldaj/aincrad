"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02321'
SCENE='E02321'
ROW={'origin': 'E02321', 'entrance_id': '102321', 'model': 'Cite1', 'sx': '1.171111096', 'sy': '1.067206383', 'sz': '1.139655230', 'shell_width': '19.487288633', 'shell_depth': '11.670069551', 'ground_storey_height': '3.988150252', 'upper_storey_height': '3.319011850', 'storeys': '3', 'door_width': '2.646711076', 'door_height': '2.926279902', 'door_local_x': '0.000000000', 'threshold_x': '3564.455826111', 'threshold_z': '1808.506858521', 'outward_x': '-0.166940831', 'outward_z': '-0.985966916'}
PROFILE=['Atelier des collections de petits outils de mesure', 'Atelier des collections de petits outils de mesure', 'occupants partagent plans et formes', 'collections_de_petits_outils_de_mesure', 'plans', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:measure:scale']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
