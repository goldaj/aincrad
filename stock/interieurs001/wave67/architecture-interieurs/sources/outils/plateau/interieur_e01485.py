"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01485'
SCENE='E01485'
ROW={'origin': 'E01485', 'entrance_id': '101485', 'model': 'Cite8', 'sx': '0.956666676', 'sy': '0.980395257', 'sz': '1.131034514', 'shell_width': '15.918933489', 'shell_depth': '11.581793419', 'ground_storey_height': '3.753933441', 'upper_storey_height': '3.049029251', 'storeys': '2', 'door_width': '2.162066688', 'door_height': '2.688243796', 'door_local_x': '0.000000000', 'threshold_x': '2911.441716156', 'threshold_z': '1655.930712280', 'outward_x': '0.273119840', 'outward_z': '0.961980017'}
PROFILE=["Salle des échantillons de moulures d'étagères", "Salle des échantillons de moulures d'étagères", 'occupants partagent formes et graphique', "salle_des_échantillons_de_moulures_d'étagères", 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:moulding:top']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
