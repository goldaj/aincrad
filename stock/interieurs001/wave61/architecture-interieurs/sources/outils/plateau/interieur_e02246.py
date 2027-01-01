"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02246'
SCENE='E02246'
ROW={'origin': 'E02246', 'entrance_id': '102246', 'model': 'Cite8', 'sx': '0.759444432', 'sy': '1.051473379', 'sz': '1.003448295', 'shell_width': '12.637155351', 'shell_depth': '10.275310545', 'ground_storey_height': '4.026091569', 'upper_storey_height': '3.270082209', 'storeys': '2', 'door_width': '1.716344417', 'door_height': '2.883140006', 'door_local_x': '0.000000000', 'threshold_x': '4226.316271515', 'threshold_z': '1796.413302002', 'outward_x': '0.320447676', 'outward_z': '-0.947266218'}
PROFILE=['Maison des conservateurs de fioles de salle de lecture', 'Maison des conservateurs de fioles de salle de lecture', 'occupants partagent formes et lettres', 'maison_des_conservateurs_de_fioles_de_salle_de_lecture', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:bottle:bookrest']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
