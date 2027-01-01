"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01546'
SCENE='E01546'
ROW={'origin': 'E01546', 'entrance_id': '101546', 'model': 'Cite3', 'sx': '1.252777751', 'sy': '1.035992742', 'sz': '0.980172389', 'shell_width': '20.846221771', 'shell_depth': '10.036965259', 'ground_storey_height': '3.720249935', 'upper_storey_height': '3.221937426', 'storeys': '3', 'door_width': '2.831277717', 'door_height': '2.840692097', 'door_local_x': '0.000000000', 'threshold_x': '1871.974364777', 'threshold_z': '1667.621741333', 'outward_x': '0.491055792', 'outward_z': '0.871128124'}
PROFILE=['Salle des modèles de balcons civils', 'Salle des modèles de balcons civils', 'apprentis préparent motifs de bois non canoniques', 'modeles_balcons', 'maquette', 'effets', 'formes', '735741', 'b18b5f', '927b64', 'e5dcc9', '59422f', 'pairedplinth:modelarch:moulding']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
