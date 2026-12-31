"""E06483 — Atelier des bandes de couverture à franges ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E06483', 'entrance_id': '106483', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1699.920000000', 'plan_z': '2775.090000000', 'game_x': '1134.079956055', 'game_y': '0.649999976', 'game_z': '2557.090087891', 'angle_rad': '-2.482905394', 'sx': '0.814999983', 'sy': '1.006547213', 'sz': '0.955172385', 'threshold_x': '1137.073319092', 'threshold_z': '2553.222711792', 'outward_x': '0.612079269', 'outward_z': '-0.790796414', 'shell_width': '13.561599710', 'shell_depth': '9.780965220', 'ground_storey_height': '4.057391814', 'upper_storey_height': '3.130361831', 'storeys': '2', 'door_width': '1.841899961', 'door_height': '2.759952457', 'door_local_x': '0.000000000', 'door_local_z': '4.890482610', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
