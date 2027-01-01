"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04649'
SCENE='E04649'
ROW={'origin': 'E04649', 'entrance_id': '104649', 'model': 'Cite11', 'sx': '1.373888853', 'sy': '1.048121214', 'sz': '1.104310359', 'shell_width': '22.861510513', 'shell_depth': '11.308138075', 'ground_storey_height': '3.763803279', 'upper_storey_height': '3.259656975', 'storeys': '3', 'door_width': '3.104988808', 'door_height': '2.873948369', 'door_local_x': '0.000000000', 'threshold_x': '3259.299072571', 'threshold_z': '2263.965197144', 'outward_x': '-0.249535054', 'outward_z': '0.968365766'}
PROFILE=['Maison des plantes pour tables de guilde', 'Maison des plantes pour tables de guilde', 'occupants partagent herbier et effets', 'maison_des_plantes_pour_tables_de_guilde', 'herbier', 'effets', 'effets', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:planter:breadboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
