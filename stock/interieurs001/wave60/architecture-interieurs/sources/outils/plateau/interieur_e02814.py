"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02814'
SCENE='E02814'
ROW={'origin': 'E02814', 'entrance_id': '102814', 'model': 'Cite3', 'sx': '0.831666676', 'sy': '1.154943347', 'sz': '1.193103466', 'shell_width': '13.838933482', 'shell_depth': '12.217379496', 'ground_storey_height': '4.147401559', 'upper_storey_height': '3.591873809', 'storeys': '3', 'door_width': '1.879566687', 'door_height': '3.166854657', 'door_local_x': '0.000000000', 'threshold_x': '1361.198305359', 'threshold_z': '1900.044303589', 'outward_x': '0.615248788', 'outward_z': '-0.788333006'}
PROFILE=["Salle des maquettes de ponts de jardin d'hiver", "Salle des maquettes de ponts de jardin d'hiver", 'occupants partagent carte et herbier', "salle_des_maquettes_de_ponts_de_jardin_d'hiver", 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:bridge:planter']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
