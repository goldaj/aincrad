"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03788'
SCENE='E03788'
ROW={'origin': 'E03788', 'entrance_id': '103788', 'model': 'Cite3', 'sx': '1.427222202', 'sy': '1.155663013', 'sz': '1.018103443', 'shell_width': '23.748977441', 'shell_depth': '10.425379258', 'ground_storey_height': '4.149985881', 'upper_storey_height': '3.594111972', 'storeys': '3', 'door_width': '3.225522176', 'door_height': '3.168827983', 'door_local_x': '0.000000000', 'threshold_x': '1257.786846466', 'threshold_z': '2104.463275757', 'outward_x': '0.400349050', 'outward_z': '-0.916362722'}
PROFILE=['Salle des décors de tissu', 'Salle des décors de tissu', 'occupants partagent textile et graphique', 'salle_des_décors_de_tissu', 'textile', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:weavepanel:tilemodel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
