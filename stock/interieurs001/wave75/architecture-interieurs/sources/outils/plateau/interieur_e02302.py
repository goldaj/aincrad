"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02302'
SCENE='E02302'
ROW={'origin': 'E02302', 'entrance_id': '102302', 'model': 'Cite7', 'sx': '0.773888912', 'sy': '1.047235012', 'sz': '1.194827623', 'shell_width': '12.877511489', 'shell_depth': '12.235034856', 'ground_storey_height': '3.760620928', 'upper_storey_height': '3.256900887', 'storeys': '3', 'door_width': '1.748988940', 'door_height': '2.871518403', 'door_local_x': '0.000000000', 'threshold_x': '2942.080081253', 'threshold_z': '1803.982716064', 'outward_x': '-0.114417006', 'outward_z': '-0.993432810'}
PROFILE=['Salle de prêt des outils de jardin', 'Salle de prêt des outils de jardin', 'occupants partagent herbier et lettres', 'salle_de_prêt_des_outils_de_jardin', 'herbier', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:rake:quillstand']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
