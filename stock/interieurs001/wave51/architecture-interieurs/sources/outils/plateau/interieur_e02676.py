"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02676'
SCENE='E02676'
ROW={'origin': 'E02676', 'entrance_id': '102676', 'model': 'Cite10', 'sx': '0.748333352', 'sy': '1.010779262', 'sz': '1.195689621', 'shell_width': '12.452266983', 'shell_depth': '12.243861722', 'ground_storey_height': '4.074451203', 'upper_storey_height': '3.143523504', 'storeys': '2', 'door_width': '1.691233376', 'door_height': '2.771556735', 'door_local_x': '0.000000000', 'threshold_x': '3256.658437195', 'threshold_z': '1885.639367065', 'outward_x': '0.221888871', 'outward_z': '0.975071961'}
PROFILE=['Salle des modèles de chemin de pierres', 'Salle des modèles de chemin de pierres', 'occupants partagent carte et formes', 'salle_des_modèles_de_chemin_de_pierres', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bridge:tilemodel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
