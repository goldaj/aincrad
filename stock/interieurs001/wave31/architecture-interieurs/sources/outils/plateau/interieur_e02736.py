"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02736'
SCENE='E02736'
ROW={'origin': 'E02736', 'entrance_id': '102736', 'model': 'Cite6', 'sx': '1.166666701', 'sy': '1.037111402', 'sz': '1.190517288', 'shell_width': '19.413333910', 'shell_depth': '12.190897032', 'ground_storey_height': '4.180596060', 'upper_storey_height': '3.225416459', 'storeys': '2', 'door_width': '2.636666745', 'door_height': '2.843759463', 'door_local_x': '0.000000000', 'threshold_x': '3306.349412079', 'threshold_z': '1895.913024292', 'outward_x': '0.236159811', 'outward_z': '0.971714229'}
PROFILE=['Maison des souvenirs de jardins', 'Maison des souvenirs de jardins', 'occupants partagent souvenirs et herbier', 'maison_des_souvenirs_de_jardins', 'souvenirs', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:memorybox:planter']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
