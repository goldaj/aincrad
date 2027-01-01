"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01852'
SCENE='E01852'
ROW={'origin': 'E01852', 'entrance_id': '101852', 'model': 'Cite7', 'sx': '1.426666703', 'sy': '1.087275267', 'sz': '1.083620662', 'shell_width': '23.739733941', 'shell_depth': '11.096275583', 'ground_storey_height': '3.904405483', 'upper_storey_height': '3.381426079', 'storeys': '3', 'door_width': '3.224266749', 'door_height': '2.981308781', 'door_local_x': '0.000000000', 'threshold_x': '1193.183393860', 'threshold_z': '1716.967649536', 'outward_x': '-0.471627589', 'outward_z': '-0.881797833'}
PROFILE=['Atelier des cordons de registre', 'Atelier des cordons de registre', 'occupants partagent formes et lettres', 'atelier_des_cordons_de_registre', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:braidframe:ledgeropen']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
