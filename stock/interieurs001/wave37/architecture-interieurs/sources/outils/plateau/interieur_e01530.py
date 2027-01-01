"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01530'
SCENE='E01530'
ROW={'origin': 'E01530', 'entrance_id': '101530', 'model': 'Cite2', 'sx': '0.802777772', 'sy': '1.003375888', 'sz': '1.218103454', 'shell_width': '13.358222134', 'shell_depth': '12.473379370', 'ground_storey_height': '4.044608204', 'upper_storey_height': '3.120499011', 'storeys': '2', 'door_width': '1.814277766', 'door_height': '2.751256685', 'door_local_x': '0.000000000', 'threshold_x': '3969.114850464', 'threshold_z': '1664.965988464', 'outward_x': '-0.613320711', 'outward_z': '0.789833973'}
PROFILE=['Cercle des maquettes de passages publics', 'Cercle des maquettes de passages publics', 'occupants partagent maquette et plans', 'cercle_des_maquettes_de_passages_publics', 'maquette', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:modelarch:bridge']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
