"""E07053 — Lutherie des sources ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E07053', 'entrance_id': '107053', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+10', 'plan_x': '2058.490000000', 'plan_z': '2871.440000000', 'game_x': '4892.490234375', 'game_y': '0.529999971', 'game_z': '2653.439941406', 'angle_rad': '0.310668611', 'sx': '0.719444417', 'sy': '1.006040812', 'sz': '1.056034491', 'threshold_x': '4890.837371521', 'threshold_z': '2658.588006592', 'outward_x': '-0.305695309', 'outward_z': '0.952129392', 'shell_width': '11.971555093', 'shell_depth': '10.813793186', 'ground_storey_height': '3.759574513', 'upper_storey_height': '3.128786924', 'storeys': '3', 'door_width': '1.625944382', 'door_height': '2.758563905', 'door_local_x': '0.000000000', 'door_local_z': '5.406896593', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=201
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
