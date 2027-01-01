"""E07292 — Maison-atelier de préparation des plis à rabats et double ficelle ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E07292', 'entrance_id': '107292', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+10', 'plan_x': '2447.470000000', 'plan_z': '2914.780000000', 'game_x': '5281.470214844', 'game_y': '0.472880006', 'game_z': '2696.780029297', 'angle_rad': '0.282917871', 'sx': '1.078333333', 'sy': '0.974461019', 'sz': '0.940517238', 'threshold_x': '5280.125940552', 'threshold_z': '2701.404039307', 'outward_x': '-0.279158704', 'outward_z': '0.960244978', 'shell_width': '17.943466659', 'shell_depth': '9.630896520', 'ground_storey_height': '3.499289519', 'upper_storey_height': '3.030573769', 'storeys': '3', 'door_width': '2.437033332', 'door_height': '2.671972114', 'door_local_x': '0.000000000', 'door_local_z': '4.815448260', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
