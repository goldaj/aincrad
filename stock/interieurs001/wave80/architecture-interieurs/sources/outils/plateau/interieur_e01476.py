"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01476'
SCENE='E01476'
ROW={'origin': 'E01476', 'entrance_id': '101476', 'model': 'Cite5', 'sx': '0.729444424', 'sy': '1.010484219', 'sz': '0.956034475', 'shell_width': '12.137955222', 'shell_depth': '9.789793027', 'ground_storey_height': '3.776179525', 'upper_storey_height': '3.142605920', 'storeys': '3', 'door_width': '1.648544399', 'door_height': '2.770747727', 'door_local_x': '0.000000000', 'threshold_x': '3594.162868881', 'threshold_z': '1653.373609009', 'outward_x': '0.221208096', 'outward_z': '0.975226629'}
PROFILE=['Salle des maquettes de ponts de jardin', 'Salle des maquettes de ponts de jardin', 'occupants partagent carte et herbier', 'salle_des_maquettes_de_ponts_de_jardin', 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bridge:herbariumopen']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
