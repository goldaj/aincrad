"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01937'
SCENE='E01937'
ROW={'origin': 'E01937', 'entrance_id': '101937', 'model': 'Cite11', 'sx': '1.411666683', 'sy': '1.007684588', 'sz': '0.933620655', 'shell_width': '23.490133601', 'shell_depth': '9.560275512', 'ground_storey_height': '3.618595357', 'upper_storey_height': '3.133899070', 'storeys': '3', 'door_width': '3.190366703', 'door_height': '2.763071141', 'door_local_x': '0.000000000', 'threshold_x': '1508.013582153', 'threshold_z': '1746.001680298', 'outward_x': '-0.689619554', 'outward_z': '0.724171852'}
PROFILE=['Atelier des incrustations de faïence', 'Atelier des incrustations de faïence', 'occupants partagent graphique et formes', 'atelier_des_incrustations_de_faïence', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:tilemodel:pigmenttray']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
