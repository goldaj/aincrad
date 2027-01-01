"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02045'
SCENE='E02045'
ROW={'origin': 'E02045', 'entrance_id': '102045', 'model': 'Cite5', 'sx': '0.691111106', 'sy': '1.049739242', 'sz': '1.184482771', 'shell_width': '11.500088812', 'shell_depth': '12.129103576', 'ground_storey_height': '3.922875546', 'upper_storey_height': '3.264689041', 'storeys': '3', 'door_width': '1.561911101', 'door_height': '2.878385000', 'door_local_x': '0.000000000', 'threshold_x': '3774.907510986', 'threshold_z': '1770.814238281', 'outward_x': '-0.412627545', 'outward_z': '0.910899835'}
PROFILE=['Salle des repas de lecteurs', 'Salle des repas de lecteurs', 'occupants partagent formes et lettres', 'salle_des_repas_de_lecteurs', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:breadboard:bookrest']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
