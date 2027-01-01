"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04685'
SCENE='E04685'
ROW={'origin': 'E04685', 'entrance_id': '104685', 'model': 'Cite1', 'sx': '1.061666669', 'sy': '1.043140411', 'sz': '1.242241385', 'shell_width': '17.666133365', 'shell_depth': '12.720551779', 'ground_storey_height': '3.898215717', 'upper_storey_height': '3.244166679', 'storeys': '3', 'door_width': '2.399366671', 'door_height': '2.860291008', 'door_local_x': '0.000000000', 'threshold_x': '2842.927816162', 'threshold_z': '2259.163878784', 'outward_x': '-0.596224886', 'outward_z': '-0.802817467'}
PROFILE=['Maison des nettoyeurs de coffres de réserves de tissus', 'Maison des nettoyeurs de coffres de réserves de tissus', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_coffres_de_réserves_de_tissus', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:duster:memorybox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
