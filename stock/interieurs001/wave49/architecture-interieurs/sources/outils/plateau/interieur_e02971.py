"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02971'
SCENE='E02971'
ROW={'origin': 'E02971', 'entrance_id': '102971', 'model': 'Cite9', 'sx': '1.128888937', 'sy': '1.040315628', 'sz': '1.120689698', 'shell_width': '18.784711905', 'shell_depth': '11.475862508', 'ground_storey_height': '3.887659502', 'upper_storey_height': '3.235381603', 'storeys': '3', 'door_width': '2.551288997', 'door_height': '2.852545452', 'door_local_x': '0.000000000', 'threshold_x': '2195.341298370', 'threshold_z': '1929.344601440', 'outward_x': '0.221548475', 'outward_z': '-0.975149359'}
PROFILE=['Salle des maquettes de halle', 'Salle des maquettes de halle', 'occupants partagent formes et carte', 'salle_des_maquettes_de_halle', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:modelarch:bell']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
