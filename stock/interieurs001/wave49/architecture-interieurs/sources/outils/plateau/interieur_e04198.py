"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04198'
SCENE='E04198'
ROW={'origin': 'E04198', 'entrance_id': '104198', 'model': 'Cite8', 'sx': '1.188888949', 'sy': '0.981851280', 'sz': '1.218103407', 'shell_width': '19.783112113', 'shell_depth': '12.473378883', 'ground_storey_height': '3.759508550', 'upper_storey_height': '3.053557480', 'storeys': '2', 'door_width': '2.686889025', 'door_height': '2.692236209', 'door_local_x': '0.000000000', 'threshold_x': '1354.298875122', 'threshold_z': '2178.334414062', 'outward_x': '0.421510680', 'outward_z': '-0.906823438'}
PROFILE=['Maison des jardiniers de salle', 'Maison des jardiniers de salle', 'occupants partagent herbier et lettres', 'maison_des_jardiniers_de_salle', 'herbier', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:rake:bookrest']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
