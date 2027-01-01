"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02768'
SCENE='E02768'
ROW={'origin': 'E02768', 'entrance_id': '102768', 'model': 'Cite6', 'sx': '0.801666657', 'sy': '1.033030033', 'sz': '1.014655169', 'shell_width': '13.339733175', 'shell_depth': '10.390068927', 'ground_storey_height': '4.164144063', 'upper_storey_height': '3.212723403', 'storeys': '2', 'door_width': '1.811766645', 'door_height': '2.832568351', 'door_local_x': '0.000000000', 'threshold_x': '2570.555960999', 'threshold_z': '1900.096431274', 'outward_x': '0.607514475', 'outward_z': '0.794308606'}
PROFILE=['Maison des apprentis tisserands', 'Maison des apprentis tisserands', 'occupants partagent formes et lettres', 'maison_des_apprentis_tisserands', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:loom:writingcase']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
