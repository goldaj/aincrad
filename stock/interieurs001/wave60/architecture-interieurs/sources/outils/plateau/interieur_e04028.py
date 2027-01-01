"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04028'
SCENE='E04028'
ROW={'origin': 'E04028', 'entrance_id': '104028', 'model': 'Cite0', 'sx': '1.438333300', 'sy': '1.031566739', 'sz': '1.071551709', 'shell_width': '23.933866120', 'shell_depth': '10.972689501', 'ground_storey_height': '3.949869044', 'upper_storey_height': '3.208172559', 'storeys': '2', 'door_width': '3.250633259', 'door_height': '2.828555999', 'door_local_x': '0.000000000', 'threshold_x': '2688.345741882', 'threshold_z': '2160.153671570', 'outward_x': '0.598883850', 'outward_z': '0.800835897'}
PROFILE=['Maison des gardes de tissus de halte', 'Maison des gardes de tissus de halte', 'occupants partagent formes et lettres', 'maison_des_gardes_de_tissus_de_halte', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:loom:breadboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
