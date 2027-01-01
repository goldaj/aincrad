"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00298'
SCENE='E00298'
ROW={'origin': 'E00298', 'entrance_id': '100298', 'model': 'Cite6', 'sx': '1.250000011', 'sy': '1.019770622', 'sz': '1.168965532', 'shell_width': '20.800000184', 'shell_depth': '11.970207045', 'ground_storey_height': '4.110695378', 'upper_storey_height': '3.171486635', 'storeys': '2', 'door_width': '2.825000025', 'door_height': '2.796211046', 'door_local_x': '0.000000000', 'threshold_x': '2285.843018799', 'threshold_z': '1333.468565979', 'outward_x': '-0.552519030', 'outward_z': '0.833500283'}
PROFILE=['Maison des intendants de salles de repos', 'Maison des intendants de salles de repos', 'occupants partagent lettres et formes', 'maison_des_intendants_de_salles_de_repos', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:ledgeropen:candlestand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
