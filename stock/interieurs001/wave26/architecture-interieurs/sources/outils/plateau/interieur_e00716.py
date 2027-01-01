"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00716'
SCENE='E00716'
ROW={'origin': 'E00716', 'entrance_id': '100716', 'model': 'Cite2', 'sx': '0.952777759', 'sy': '1.021463513', 'sz': '1.194827554', 'shell_width': '15.854221914', 'shell_depth': '12.235034152', 'ground_storey_height': '4.117519422', 'upper_storey_height': '3.176751527', 'storeys': '2', 'door_width': '2.153277736', 'door_height': '2.800852954', 'door_local_x': '0.000000000', 'threshold_x': '1711.828361511', 'threshold_z': '1451.675873413', 'outward_x': '-0.546248157', 'outward_z': '-0.837623394'}
PROFILE=['Cercle des fabricants de motifs de rideaux', 'Cercle des fabricants de motifs de rideaux', 'occupants partagent textile et formes', 'fabricants_de_motifs_de_rideaux', 'textile', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:weavepanel:sewingbox']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
