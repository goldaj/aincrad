"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04778'
SCENE='E04778'
ROW={'origin': 'E04778', 'entrance_id': '104778', 'model': 'Cite4', 'sx': '0.752222206', 'sy': '1.066941023', 'sz': '1.074999995', 'shell_width': '12.516977505', 'shell_depth': '11.007999948', 'ground_storey_height': '4.085317177', 'upper_storey_height': '3.318186581', 'storeys': '2', 'door_width': '1.700022185', 'door_height': '2.925552285', 'door_local_x': '0.000000000', 'threshold_x': '2210.032634277', 'threshold_z': '2274.520361023', 'outward_x': '0.549168679', 'outward_z': '-0.835711530'}
PROFILE=['Maison des finisseurs de tissus', 'Maison des finisseurs de tissus', 'occupants partagent formes et lettres', 'maison_des_finisseurs_de_tissus', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:shuttle:ledgeropen']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
