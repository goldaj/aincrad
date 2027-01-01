"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04462'
SCENE='E04462'
ROW={'origin': 'E04462', 'entrance_id': '104462', 'model': 'Cite0', 'sx': '1.013333349', 'sy': '0.982749581', 'sz': '1.154310396', 'shell_width': '16.861866923', 'shell_depth': '11.820138453', 'ground_storey_height': '3.762948147', 'upper_storey_height': '3.056351198', 'storeys': '2', 'door_width': '2.290133368', 'door_height': '2.694699352', 'door_local_x': '0.000000000', 'threshold_x': '1819.040573273', 'threshold_z': '2222.907960205', 'outward_x': '-0.297708138', 'outward_z': '-0.954656935'}
PROFILE=["Salle des moulures de panneaux de jardin d'hiver", "Salle des moulures de panneaux de jardin d'hiver", 'occupants partagent formes et herbier', "salle_des_moulures_de_panneaux_de_jardin_d'hiver", 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:moulding:planter']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
