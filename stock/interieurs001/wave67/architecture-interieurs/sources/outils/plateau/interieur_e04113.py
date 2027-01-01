"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04113'
SCENE='E04113'
ROW={'origin': 'E04113', 'entrance_id': '104113', 'model': 'Cite5', 'sx': '1.410000046', 'sy': '1.028675795', 'sz': '1.066379322', 'shell_width': '23.462400764', 'shell_depth': '10.919724258', 'ground_storey_height': '3.844161444', 'upper_storey_height': '3.199181721', 'storeys': '3', 'door_width': '3.186600104', 'door_height': '2.820629029', 'door_local_x': '0.000000000', 'threshold_x': '1177.288032074', 'threshold_z': '2164.141000671', 'outward_x': '0.362275371', 'outward_z': '-0.932071111'}
PROFILE=['Maison des gardes de tissus de voyage de jour', 'Maison des gardes de tissus de voyage de jour', 'occupants partagent formes et carte', 'maison_des_gardes_de_tissus_de_voyage_de_jour', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:loom:bridge']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
