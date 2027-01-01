"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01556'
SCENE='E01556'
ROW={'origin': 'E01556', 'entrance_id': '101556', 'model': 'Cite4', 'sx': '1.007777800', 'sy': '1.057855487', 'sz': '0.999137950', 'shell_width': '16.769422600', 'shell_depth': '10.231172612', 'ground_storey_height': '4.050528659', 'upper_storey_height': '3.289930564', 'storeys': '2', 'door_width': '2.277577829', 'door_height': '2.900639745', 'door_local_x': '0.000000000', 'threshold_x': '3296.832301636', 'threshold_z': '1659.971776123', 'outward_x': '-0.230219584', 'outward_z': '-0.973138707'}
PROFILE=["Cabinet des navettes à motif d'herbier", "Cabinet des navettes à motif d'herbier", 'occupants partagent formes et herbier', "cabinet_des_navettes_à_motif_d'herbier", 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:shuttle:herbariumopen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
