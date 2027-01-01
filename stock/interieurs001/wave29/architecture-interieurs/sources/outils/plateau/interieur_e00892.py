"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00892'
SCENE='E00892'
ROW={'origin': 'E00892', 'entrance_id': '100892', 'model': 'Cite1', 'sx': '1.113888831', 'sy': '1.090313196', 'sz': '1.003448303', 'shell_width': '18.535110152', 'shell_depth': '10.275310619', 'ground_storey_height': '4.074500414', 'upper_storey_height': '3.390874040', 'storeys': '3', 'door_width': '2.517388759', 'door_height': '2.989638784', 'door_local_x': '0.000000000', 'threshold_x': '2104.737796249', 'threshold_z': '1501.693705444', 'outward_x': '-0.066622196', 'outward_z': '-0.997778273'}
PROFILE=['Atelier des petits cadres à galons', 'Atelier des petits cadres à galons', 'occupants partagent textile et formes', 'atelier_des_petits_cadres_à_galons', 'textile', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:weavepanel:braidframe']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
