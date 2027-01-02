"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03567'
SCENE='E03567'
ROW={'origin': 'E03567', 'entrance_id': '103567', 'model': 'Cite11', 'sx': '0.951666693', 'sy': '0.951855004', 'sz': '0.952586220', 'shell_width': '15.835733777', 'shell_depth': '9.754482891', 'ground_storey_height': '3.418111319', 'upper_storey_height': '2.960269062', 'storeys': '3', 'door_width': '2.150766727', 'door_height': '2.609986421', 'door_local_x': '0.000000000', 'threshold_x': '1944.566428528', 'threshold_z': '2053.990728760', 'outward_x': '-0.525620132', 'outward_z': '-0.850719388'}
PROFILE=['Foyer des toupies près des registres du jeu', 'Foyer des toupies près des registres du jeu', 'occupants partagent jetons et lettres', 'foyer_des_toupies_près_des_registres_du_jeu', 'jetons', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:top:ledgeropen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
