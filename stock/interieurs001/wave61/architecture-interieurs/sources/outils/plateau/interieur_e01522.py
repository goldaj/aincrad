"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01522'
SCENE='E01522'
ROW={'origin': 'E01522', 'entrance_id': '101522', 'model': 'Cite9', 'sx': '1.041111151', 'sy': '1.033739567', 'sz': '1.137931019', 'shell_width': '17.324089561', 'shell_depth': '11.652413636', 'ground_storey_height': '3.863084761', 'upper_storey_height': '3.214930053', 'storeys': '3', 'door_width': '2.352911202', 'door_height': '2.834513892', 'door_local_x': '0.000000000', 'threshold_x': '2451.331182003', 'threshold_z': '1664.552708740', 'outward_x': '0.034550640', 'outward_z': '0.999402948'}
PROFILE=['Foyer des semis de plantes à fleurs blanches', 'Foyer des semis de plantes à fleurs blanches', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_fleurs_blanches', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
