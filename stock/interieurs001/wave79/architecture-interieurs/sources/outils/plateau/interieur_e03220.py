"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03220'
SCENE='E03220'
ROW={'origin': 'E03220', 'entrance_id': '103220', 'model': 'Cite11', 'sx': '1.243888900', 'sy': '1.055750370', 'sz': '0.869827560', 'shell_width': '20.698311291', 'shell_depth': '8.907034217', 'ground_storey_height': '3.791199579', 'upper_storey_height': '3.283383651', 'storeys': '3', 'door_width': '2.811188913', 'door_height': '2.894867515', 'door_local_x': '0.000000000', 'threshold_x': '3033.994679871', 'threshold_z': '1988.462242432', 'outward_x': '-0.611941226', 'outward_z': '0.790903241'}
PROFILE=['Maison des registres des lots de peignes', 'Maison des registres des lots de peignes', 'occupants partagent lettres et formes', 'maison_des_registres_des_lots_de_peignes', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:ledgeropen:comb']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
