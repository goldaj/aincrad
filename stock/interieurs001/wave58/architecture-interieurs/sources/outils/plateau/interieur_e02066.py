"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02066'
SCENE='E02066'
ROW={'origin': 'E02066', 'entrance_id': '102066', 'model': 'Cite1', 'sx': '1.351666683', 'sy': '0.925101459', 'sz': '1.146551729', 'shell_width': '22.491733608', 'shell_depth': '11.740689701', 'ground_storey_height': '3.457104152', 'upper_storey_height': '2.877065538', 'storeys': '3', 'door_width': '3.054766704', 'door_height': '2.536628201', 'door_local_x': '0.000000000', 'threshold_x': '1427.530658569', 'threshold_z': '1772.812922363', 'outward_x': '-0.609730241', 'outward_z': '0.792609004'}
PROFILE=['Salle des maquettes de ponts de halles', 'Salle des maquettes de ponts de halles', 'occupants partagent carte et formes', 'salle_des_maquettes_de_ponts_de_halles', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:bridge:tilemodel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
