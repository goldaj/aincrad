"""E09224 — Atelier des figurines de petits poissons sculptés ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E09224', 'entrance_id': '109224', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+11', 'plan_x': '1077.960000000', 'plan_z': '3239.830000000', 'game_x': '3911.959960938', 'game_y': '0.070000000', 'game_z': '3021.830078125', 'angle_rad': '2.609965353', 'sx': '1.205555545', 'sy': '1.020125866', 'sz': '1.255172457', 'threshold_x': '3908.702140808', 'threshold_z': '3016.290557251', 'outward_x': '-0.506936717', 'outward_z': '-0.861983274', 'shell_width': '20.060444265', 'shell_depth': '12.852965963', 'ground_storey_height': '3.906061941', 'upper_storey_height': '3.172591443', 'storeys': '2', 'door_width': '2.724555531', 'door_height': '2.797185124', 'door_local_x': '0.000000000', 'door_local_z': '6.426482981', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=273
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
