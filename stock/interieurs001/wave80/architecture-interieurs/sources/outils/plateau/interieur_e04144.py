"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04144'
SCENE='E04144'
ROW={'origin': 'E04144', 'entrance_id': '104144', 'model': 'Cite1', 'sx': '1.067222246', 'sy': '0.998816192', 'sz': '1.256896541', 'shell_width': '17.758578180', 'shell_depth': '12.870620582', 'ground_storey_height': '3.732576110', 'upper_storey_height': '3.106318358', 'storeys': '3', 'door_width': '2.411922277', 'door_height': '2.738753999', 'door_local_x': '0.000000000', 'threshold_x': '2860.601087036', 'threshold_z': '2169.210151367', 'outward_x': '-0.593418890', 'outward_z': '-0.804893795'}
PROFILE=['Maison des jeux de clochettes sur registre', 'Maison des jeux de clochettes sur registre', 'occupants partagent jetons et lettres', 'maison_des_jeux_de_clochettes_sur_registre', 'jetons', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:bell:slate']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
