"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04613'
SCENE='E04613'
ROW={'origin': 'E04613', 'entrance_id': '104613', 'model': 'Cite5', 'sx': '1.352222242', 'sy': '1.043717384', 'sz': '1.115517225', 'shell_width': '22.500978107', 'shell_depth': '11.422896382', 'ground_storey_height': '3.900371865', 'upper_storey_height': '3.245961065', 'storeys': '3', 'door_width': '3.056022267', 'door_height': '2.861873068', 'door_local_x': '0.000000000', 'threshold_x': '2220.195999451', 'threshold_z': '2257.002523193', 'outward_x': '-0.615248797', 'outward_z': '0.788332999'}
PROFILE=['Maison des soigneurs de réserves', 'Maison des soigneurs de réserves', 'occupants partagent formes et lettres', 'maison_des_soigneurs_de_réserves', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:duster:memorybox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
