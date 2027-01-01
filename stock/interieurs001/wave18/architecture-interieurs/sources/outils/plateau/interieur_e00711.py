"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e00711'
SCENE='E00711'
ROW={'origin': 'E00711', 'entrance_id': '100711', 'model': 'Cite7', 'sx': '0.699999991', 'sy': '1.025786519', 'sz': '1.170689677', 'shell_width': '11.647999854', 'shell_depth': '11.987862291', 'ground_storey_height': '3.683599390', 'upper_storey_height': '3.190196074', 'storeys': '3', 'door_width': '1.581999980', 'door_height': '2.812706635', 'door_local_x': '0.000000000', 'threshold_x': '3872.359421082', 'threshold_z': '1460.469372864', 'outward_x': '-0.620737382', 'outward_z': '0.784018560'}
PROFILE=['Assemblée des guides des rues', 'Assemblée des guides des rues', 'voisins partagent plans et adresses', 'guide_rues', 'carte', 'effets', 'lettres', '735741', 'b18b5f', '927b64', 'e3dac6', '59422f', 'desk:slate:memorybox']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
