"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04887'
SCENE='E04887'
ROW={'origin': 'E04887', 'entrance_id': '104887', 'model': 'Cite0', 'sx': '1.352222245', 'sy': '1.071450710', 'sz': '1.141379297', 'shell_width': '22.500978151', 'shell_depth': '11.687723997', 'ground_storey_height': '4.102584770', 'upper_storey_height': '3.332211709', 'storeys': '2', 'door_width': '3.056022273', 'door_height': '2.937917848', 'door_local_x': '0.000000000', 'threshold_x': '3643.576254578', 'threshold_z': '2302.099823914', 'outward_x': '0.531546421', 'outward_z': '0.847029163'}
PROFILE=['Maison des lettres d amis', 'Maison des lettres d amis', 'occupants partagent lettres et souvenirs', 'maison_des_lettres_d_amis', 'lettres', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:quillstand:memorybox']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
