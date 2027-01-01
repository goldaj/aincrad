"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01457'
SCENE='E01457'
ROW={'origin': 'E01457', 'entrance_id': '101457', 'model': 'Cite1', 'sx': '1.412222222', 'sy': '1.035338163', 'sz': '1.228448306', 'shell_width': '23.499377769', 'shell_depth': '12.579310656', 'ground_storey_height': '3.869058717', 'upper_storey_height': '3.219901688', 'storeys': '3', 'door_width': '3.191622221', 'door_height': '2.838897244', 'door_local_x': '0.000000000', 'threshold_x': '4297.960868683', 'threshold_z': '1650.730188599', 'outward_x': '-0.314655194', 'outward_z': '0.949206041'}
PROFILE=['Salle des maquettes de ponts pour tissage', 'Salle des maquettes de ponts pour tissage', 'occupants partagent carte et formes', 'salle_des_maquettes_de_ponts_pour_tissage', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bridge:shuttle']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
