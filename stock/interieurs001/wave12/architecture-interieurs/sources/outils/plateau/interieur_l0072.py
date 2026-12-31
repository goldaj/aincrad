"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0072'
SCENE='L0072'
ROW={'origin': 'L0072', 'entrance_id': '300072', 'model': 'Logette5', 'sx': '1.394598694', 'sy': '0.937600017', 'sz': '1.266339752', 'shell_width': '13.008816622', 'shell_depth': '7.983005797', 'ground_storey_height': '3.796342467', 'upper_storey_height': '3.104393655', 'storeys': '2', 'door_width': '2.574429190', 'door_height': '2.697475248', 'door_local_x': '4.193558274', 'threshold_x': '3432.670441917', 'threshold_z': '2936.093648754', 'outward_x': '-0.382683035', 'outward_z': '-0.923879697'}
PROFILE=['Logette des cadres de chiffres', 'Logette des cadres de chiffres', 'précepteur du dessin chiffré', 'number_frames', 'graphique', 'réserve', 'jetons', '4a5d3c', '69a65e', '986aa1', 'b5e0ad', '755465', 'vie']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
