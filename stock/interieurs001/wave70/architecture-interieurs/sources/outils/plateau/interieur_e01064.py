"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01064'
SCENE='E01064'
ROW={'origin': 'E01064', 'entrance_id': '101064', 'model': 'Cite0', 'sx': '0.702777761', 'sy': '1.060543656', 'sz': '1.138793120', 'shell_width': '11.694221935', 'shell_depth': '11.661241546', 'ground_storey_height': '4.060821660', 'upper_storey_height': '3.298290771', 'storeys': '2', 'door_width': '1.588277739', 'door_height': '2.908010706', 'door_local_x': '0.000000000', 'threshold_x': '1724.716078796', 'threshold_z': '1554.565445862', 'outward_x': '0.482976759', 'outward_z': '0.875633171'}
PROFILE=['Remise de nettoyage de maquettes de pierre', 'Remise de nettoyage de maquettes de pierre', 'occupants partagent effets et formes', 'remise_de_nettoyage_de_maquettes_de_pierre', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:modelarch']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
