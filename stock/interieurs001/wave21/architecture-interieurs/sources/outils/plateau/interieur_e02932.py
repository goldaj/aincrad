"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02932'
SCENE='E02932'
ROW={'origin': 'E02932', 'entrance_id': '102932', 'model': 'Cite5', 'sx': '1.375000038', 'sy': '0.994016469', 'sz': '0.862068960', 'shell_width': '22.880000631', 'shell_depth': '8.827586154', 'ground_storey_height': '3.714639543', 'upper_storey_height': '3.091391217', 'storeys': '3', 'door_width': '3.107500086', 'door_height': '2.725593157', 'door_local_x': '0.000000000', 'threshold_x': '3756.156927185', 'threshold_z': '1923.503893433', 'outward_x': '0.438841678', 'outward_z': '-0.898564401'}
PROFILE=['Cercle des trames et couleurs', 'Cercle des trames et couleurs', 'amis étudient textile et palettes', 'trames_couleurs', 'textile', 'effets', 'graphique', '574b41', '988776', '6f728a', 'e8e0d2', '463b33', 'counter:weavepanel:pigmenttray']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
