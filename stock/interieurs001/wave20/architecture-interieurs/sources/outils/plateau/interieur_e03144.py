"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e03144'
SCENE='E03144'
ROW={'origin': 'E03144', 'entrance_id': '103144', 'model': 'Cite3', 'sx': '1.251666675', 'sy': '1.059541106', 'sz': '1.137068943', 'shell_width': '20.827733476', 'shell_depth': '11.643585975', 'ground_storey_height': '3.804812112', 'upper_storey_height': '3.295172840', 'storeys': '3', 'door_width': '2.828766686', 'door_height': '2.905261713', 'door_local_x': '0.000000000', 'threshold_x': '4485.518900909', 'threshold_z': '1975.613665161', 'outward_x': '-0.367799974', 'outward_z': '0.929904930'}
PROFILE=['Maison de l aide aux préparatifs', 'Maison de l aide aux préparatifs', 'groupe de voisins range gourdes et attaches', 'aide_preparatifs', 'sacs', 'effets', 'pots', '63503c', 'a48764', '6c8390', 'e9dfcf', '504033', 'chestdesk:bottle:clasp']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
