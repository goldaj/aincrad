"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04370'
SCENE='E04370'
ROW={'origin': 'E04370', 'entrance_id': '104370', 'model': 'Cite8', 'sx': '1.308333298', 'sy': '1.016754627', 'sz': '1.176724103', 'shell_width': '21.770666084', 'shell_depth': '12.049654812', 'ground_storey_height': '3.893153468', 'upper_storey_height': '3.162106891', 'storeys': '2', 'door_width': '2.956833254', 'door_height': '2.787941188', 'door_local_x': '0.000000000', 'threshold_x': '1484.948410187', 'threshold_z': '2218.354611206', 'outward_x': '-0.410241408', 'outward_z': '0.911976966'}
PROFILE=["Salle des moulures de panneaux de jardin d'été", "Salle des moulures de panneaux de jardin d'été", 'occupants partagent formes et herbier', "salle_des_moulures_de_panneaux_de_jardin_d'été", 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:moulding:planter']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
