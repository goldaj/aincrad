"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02038'
SCENE='E02038'
ROW={'origin': 'E02038', 'entrance_id': '102038', 'model': 'Cite4', 'sx': '1.018333347', 'sy': '1.041920424', 'sz': '1.162068954', 'shell_width': '16.945066901', 'shell_depth': '11.899586090', 'ground_storey_height': '3.989513302', 'upper_storey_height': '3.240372517', 'storeys': '2', 'door_width': '2.301433365', 'door_height': '2.856945801', 'door_local_x': '0.000000000', 'threshold_x': '1201.716358337', 'threshold_z': '1769.048029785', 'outward_x': '0.461593796', 'outward_z': '0.887091409'}
PROFILE=["Salle des jeux d'adresse autour des bouquets", "Salle des jeux d'adresse autour des bouquets", 'occupants partagent jetons et herbier', "salle_des_jeux_d'adresse_autour_des_bouquets", 'jetons', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:planter']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
