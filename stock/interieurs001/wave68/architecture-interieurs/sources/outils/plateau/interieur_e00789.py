"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00789'
SCENE='E00789'
ROW={'origin': 'E00789', 'entrance_id': '100789', 'model': 'Cite0', 'sx': '1.203333352', 'sy': '1.068162680', 'sz': '1.026724155', 'shell_width': '20.023466974', 'shell_depth': '10.513655349', 'ground_storey_height': '4.089994900', 'upper_storey_height': '3.321985934', 'storeys': '2', 'door_width': '2.719533375', 'door_height': '2.928902068', 'door_local_x': '0.000000000', 'threshold_x': '4042.563822174', 'threshold_z': '1484.723878784', 'outward_x': '-0.457718738', 'outward_z': '0.889097046'}
PROFILE=["Salle des verriers d'encriers torsadés", "Salle des verriers d'encriers torsadés", 'occupants partagent formes et lettres', "salle_des_verriers_d'encriers_torsadés", 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bottle:quillstand']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
