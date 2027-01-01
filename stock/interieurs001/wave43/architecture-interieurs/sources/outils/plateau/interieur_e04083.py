"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04083'
SCENE='E04083'
ROW={'origin': 'E04083', 'entrance_id': '104083', 'model': 'Cite0', 'sx': '1.043888900', 'sy': '0.970058262', 'sz': '0.864655164', 'shell_width': '17.370311293', 'shell_depth': '8.854068881', 'ground_storey_height': '3.714353087', 'upper_storey_height': '3.016881196', 'storeys': '2', 'door_width': '2.359188914', 'door_height': '2.659899755', 'door_local_x': '0.000000000', 'threshold_x': '1520.601827545', 'threshold_z': '2160.183460693', 'outward_x': '0.420560834', 'outward_z': '-0.907264341'}
PROFILE=['Maison des tisserands de prêt', 'Maison des tisserands de prêt', 'occupants partagent formes et lettres', 'maison_des_tisserands_de_prêt', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:loom:bookrest']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
