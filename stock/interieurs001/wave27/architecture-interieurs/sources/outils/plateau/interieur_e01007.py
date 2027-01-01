"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01007'
SCENE='E01007'
ROW={'origin': 'E01007', 'entrance_id': '101007', 'model': 'Cite5', 'sx': '1.157777814', 'sy': '1.110986948', 'sz': '1.224137894', 'shell_width': '19.265422826', 'shell_depth': '12.535172038', 'ground_storey_height': '4.151758225', 'upper_storey_height': '3.455169408', 'storeys': '3', 'door_width': '2.616577860', 'door_height': '3.046326211', 'door_local_x': '0.000000000', 'threshold_x': '2699.640315247', 'threshold_z': '1540.600734253', 'outward_x': '0.429250421', 'outward_z': '0.903185516'}
PROFILE=['Salle des notes de soins du bois', 'Salle des notes de soins du bois', 'occupants partagent formes et volumes', 'notes_de_soins_du_bois', 'formes', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:duster:ledgeropen']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
