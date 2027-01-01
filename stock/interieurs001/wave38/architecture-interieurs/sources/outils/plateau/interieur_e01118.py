"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01118'
SCENE='E01118'
ROW={'origin': 'E01118', 'entrance_id': '101118', 'model': 'Cite10', 'sx': '1.076666661', 'sy': '0.973321080', 'sz': '1.009482749', 'shell_width': '17.915733234', 'shell_depth': '10.337103349', 'ground_storey_height': '3.923457274', 'upper_storey_height': '3.027028559', 'storeys': '2', 'door_width': '2.433266653', 'door_height': '2.668846402', 'door_local_x': '0.000000000', 'threshold_x': '4241.027112427', 'threshold_z': '1567.747676086', 'outward_x': '-0.519071665', 'outward_z': '0.854730722'}
PROFILE=['Salle des petites maquettes de grilles', 'Salle des petites maquettes de grilles', 'occupants partagent maquette et plans', 'salle_des_petites_maquettes_de_grilles', 'maquette', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:modelarch:braidframe']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
