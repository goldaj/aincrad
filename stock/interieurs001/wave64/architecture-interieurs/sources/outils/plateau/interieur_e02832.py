"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02832'
SCENE='E02832'
ROW={'origin': 'E02832', 'entrance_id': '102832', 'model': 'Cite0', 'sx': '1.096111093', 'sy': '1.038515568', 'sz': '0.852586202', 'shell_width': '18.239288593', 'shell_depth': '8.730482714', 'ground_storey_height': '3.976476109', 'upper_storey_height': '3.229783416', 'storeys': '2', 'door_width': '2.477211071', 'door_height': '2.847609687', 'door_local_x': '0.000000000', 'threshold_x': '1892.224215698', 'threshold_z': '1905.534567261', 'outward_x': '0.642386432', 'outward_z': '-0.766380892'}
PROFILE=['Maison des conservateurs de fioles de salle de danse de jardin', 'Maison des conservateurs de fioles de salle de danse de jardin', 'occupants partagent formes et herbier', 'maison_des_conservateurs_de_fioles_de_salle_de_danse_de_jardin', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:bottle:planter']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
