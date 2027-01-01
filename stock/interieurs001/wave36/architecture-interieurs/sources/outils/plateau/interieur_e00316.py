"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00316'
SCENE='E00316'
ROW={'origin': 'E00316', 'entrance_id': '100316', 'model': 'Cite1', 'sx': '1.010555559', 'sy': '1.022082448', 'sz': '1.190517226', 'shell_width': '16.815644501', 'shell_depth': '12.190896398', 'ground_storey_height': '3.819522108', 'upper_storey_height': '3.178676413', 'storeys': '3', 'door_width': '2.283855563', 'door_height': '2.802550072', 'door_local_x': '0.000000000', 'threshold_x': '2330.315480652', 'threshold_z': '1338.461866455', 'outward_x': '-0.542148256', 'outward_z': '0.840282850'}
PROFILE=['Atelier des pesées des poteries', 'Atelier des pesées des poteries', 'occupants partagent tasses et formes', 'atelier_des_pesées_des_poteries', 'tasses', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:scale:bottle']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
