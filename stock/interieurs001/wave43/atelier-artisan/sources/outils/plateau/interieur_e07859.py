"""E07859 — Maison-atelier de préparation des petits pains en couronne ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E07859', 'entrance_id': '107859', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '901.090000000', 'plan_z': '3016.130000000', 'game_x': '3735.090087891', 'game_y': '0.349999994', 'game_z': '2798.129882812', 'angle_rad': '2.944195914', 'sx': '1.288333347', 'sy': '0.942844748', 'sz': '0.950862088', 'threshold_x': '3734.135307770', 'threshold_z': '2793.356011353', 'outward_x': '-0.196117292', 'outward_z': '-0.980580444', 'shell_width': '21.437866888', 'shell_depth': '9.736827778', 'ground_storey_height': '3.800607181', 'upper_storey_height': '2.932247168', 'storeys': '2', 'door_width': '2.911633363', 'door_height': '2.585280300', 'door_local_x': '0.000000000', 'door_local_z': '4.868413889', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
