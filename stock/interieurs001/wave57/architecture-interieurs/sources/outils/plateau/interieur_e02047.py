"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02047'
SCENE='E02047'
ROW={'origin': 'E02047', 'entrance_id': '102047', 'model': 'Cite6', 'sx': '1.385555612', 'sy': '0.973055720', 'sz': '1.237931078', 'shell_width': '23.055645380', 'shell_depth': '12.676414238', 'ground_storey_height': '3.922387609', 'upper_storey_height': '3.026203290', 'storeys': '2', 'door_width': '3.131355683', 'door_height': '2.668118785', 'door_local_x': '0.000000000', 'threshold_x': '4320.417537384', 'threshold_z': '1759.688795166', 'outward_x': '0.302536237', 'outward_z': '-0.953137884'}
PROFILE=['Maison des conservateurs de fioles de jardin', 'Maison des conservateurs de fioles de jardin', 'occupants partagent formes et herbier', 'maison_des_conservateurs_de_fioles_de_jardin', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:bottle:planter']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
