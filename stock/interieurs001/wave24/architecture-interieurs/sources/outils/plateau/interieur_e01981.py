"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01981'
SCENE='E01981'
ROW={'origin': 'E01981', 'entrance_id': '101981', 'model': 'Cite10', 'sx': '1.072777825', 'sy': '0.987842023', 'sz': '0.948275886', 'shell_width': '17.851023015', 'shell_depth': '9.710345073', 'ground_storey_height': '3.981991196', 'upper_storey_height': '3.072188693', 'storeys': '2', 'door_width': '2.424477885', 'door_height': '2.708662828', 'door_local_x': '0.000000000', 'threshold_x': '4034.843479004', 'threshold_z': '1746.760261536', 'outward_x': '0.280834217', 'outward_z': '-0.959756293'}
PROFILE=['Maison des registres du foyer', 'Maison des registres du foyer', 'couple classe carnets et souvenirs', 'registres_foyer', 'volumes', 'effets', 'souvenirs', '6a5546', 'ac9674', '87697e', 'ded9ca', '554437', 'steppedbench:ledgeropen:memorybox']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
