"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00155'
SCENE='E00155'
ROW={'origin': 'E00155', 'entrance_id': '100155', 'model': 'Cite11', 'sx': '1.130555544', 'sy': '1.036242962', 'sz': '1.187931011', 'shell_width': '18.812444255', 'shell_depth': '12.164413555', 'ground_storey_height': '3.721148476', 'upper_storey_height': '3.222715611', 'storeys': '3', 'door_width': '2.555055530', 'door_height': '2.841378201', 'door_local_x': '0.000000000', 'threshold_x': '3204.657551727', 'threshold_z': '1279.213308105', 'outward_x': '-0.360485257', 'outward_z': '0.932764911'}
PROFILE=['Salle des outils de soin et entretien', 'Salle des outils de soin et entretien', 'occupants partagent formes et volumes', 'salle_des_outils_de_soin_et_entretien', 'formes', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:duster:quillstand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
