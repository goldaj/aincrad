"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04969'
SCENE='E04969'
ROW={'origin': 'E04969', 'entrance_id': '104969', 'model': 'Cite8', 'sx': '0.870000011', 'sy': '0.991437376', 'sz': '1.231034504', 'shell_width': '14.476800178', 'shell_depth': '12.605793317', 'ground_storey_height': '3.796213711', 'upper_storey_height': '3.083370238', 'storeys': '2', 'door_width': '1.966200024', 'door_height': '2.718521284', 'door_local_x': '0.000000000', 'threshold_x': '4832.400448914', 'threshold_z': '2316.106973877', 'outward_x': '0.539505749', 'outward_z': '0.841981916'}
PROFILE=['Salle des modèles de passerelles et jalons', 'Salle des modèles de passerelles et jalons', 'occupants partagent carte et formes', 'salle_des_modèles_de_passerelles_et_jalons', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:bridge:gardenlabel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
