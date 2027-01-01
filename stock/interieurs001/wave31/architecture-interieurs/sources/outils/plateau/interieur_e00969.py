"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00969'
SCENE='E00969'
ROW={'origin': 'E00969', 'entrance_id': '100969', 'model': 'Cite8', 'sx': '1.322777820', 'sy': '1.028049827', 'sz': '1.142241401', 'shell_width': '22.011022925', 'shell_depth': '11.696551951', 'ground_storey_height': '3.936402786', 'upper_storey_height': '3.197234961', 'storeys': '2', 'door_width': '2.989477873', 'door_height': '2.818912625', 'door_local_x': '0.000000000', 'threshold_x': '2896.455533905', 'threshold_z': '1530.515978394', 'outward_x': '0.312169106', 'outward_z': '0.950026552'}
PROFILE=['Atelier des modèles de bordures', 'Atelier des modèles de bordures', 'occupants partagent maquette et formes', 'atelier_des_modèles_de_bordures', 'maquette', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:moulding:bridge']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
