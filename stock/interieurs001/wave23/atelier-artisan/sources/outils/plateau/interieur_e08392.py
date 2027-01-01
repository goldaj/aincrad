"""E08392 — Maison-atelier de préparation de petits pains assemblés ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E08392', 'entrance_id': '108392', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2257.630000000', 'plan_z': '3112.760000000', 'game_x': '5091.629882812', 'game_y': '0.230959997', 'game_z': '2894.760009766', 'angle_rad': '2.717826719', 'sx': '1.035555581', 'sy': '0.948763788', 'sz': '0.951724122', 'threshold_x': '5089.626194611', 'threshold_z': '2890.318199158', 'outward_x': '-0.411196187', 'outward_z': '-0.911546870', 'shell_width': '17.231644862', 'shell_depth': '9.745655009', 'ground_storey_height': '3.407010762', 'upper_storey_height': '2.950655380', 'storeys': '3', 'door_width': '2.340355612', 'door_height': '2.601510306', 'door_local_x': '0.000000000', 'door_local_z': '4.872827504', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
