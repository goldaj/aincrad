"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02555'
SCENE='E02555'
ROW={'origin': 'E02555', 'entrance_id': '102555', 'model': 'Cite6', 'sx': '0.867222194', 'sy': '1.031233788', 'sz': '0.948275840', 'shell_width': '14.430577306', 'shell_depth': '9.710344600', 'ground_storey_height': '4.156903398', 'upper_storey_height': '3.207137079', 'storeys': '2', 'door_width': '1.959922158', 'door_height': '2.827643045', 'door_local_x': '0.000000000', 'threshold_x': '2426.192389517', 'threshold_z': '1862.473080444', 'outward_x': '0.029317332', 'outward_z': '0.999570155'}
PROFILE=['Salle des maquettes de passerelles', 'Salle des maquettes de passerelles', 'occupants partagent carte et formes', 'salle_des_maquettes_de_passerelles', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bridge:measure']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
