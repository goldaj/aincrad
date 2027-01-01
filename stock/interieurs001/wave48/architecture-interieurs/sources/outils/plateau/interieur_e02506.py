"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02506'
SCENE='E02506'
ROW={'origin': 'E02506', 'entrance_id': '102506', 'model': 'Cite4', 'sx': '1.273333325', 'sy': '0.976005733', 'sz': '1.222413807', 'shell_width': '21.188266534', 'shell_depth': '12.517517384', 'ground_storey_height': '3.737125952', 'upper_storey_height': '3.035377830', 'storeys': '2', 'door_width': '2.877733315', 'door_height': '2.676207720', 'door_local_x': '0.000000000', 'threshold_x': '1921.982335815', 'threshold_z': '1853.188096619', 'outward_x': '-0.681870712', 'outward_z': '0.731472715'}
PROFILE=['Cercle des repas de jeu', 'Cercle des repas de jeu', 'occupants partagent formes et jetons', 'cercle_des_repas_de_jeu', 'formes', 'effets', 'jetons', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:breadboard:gameboard']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
