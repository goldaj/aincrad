"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01830'
SCENE='E01830'
ROW={'origin': 'E01830', 'entrance_id': '101830', 'model': 'Cite5', 'sx': '1.230555522', 'sy': '1.098977923', 'sz': '1.020689665', 'shell_width': '20.476443887', 'shell_depth': '10.451862165', 'ground_storey_height': '4.106880500', 'upper_storey_height': '3.417821342', 'storeys': '3', 'door_width': '2.781055480', 'door_height': '3.013397466', 'door_local_x': '0.000000000', 'threshold_x': '3876.194510345', 'threshold_z': '1721.139415588', 'outward_x': '-0.433501805', 'outward_z': '0.901152698'}
PROFILE=['Atelier des carreaux pour allées potagères', 'Atelier des carreaux pour allées potagères', 'occupants partagent formes et herbier', 'atelier_des_carreaux_pour_allées_potagères', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:tilemodel:rake']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
