"""E09860 — Maison-atelier de plateaux de repas avec coupe et cuillères ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E09860', 'entrance_id': '109860', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+00_+12', 'plan_x': '-2605.120000000', 'plan_z': '3332.590000000', 'game_x': '228.880004883', 'game_y': '-0.039999999', 'game_z': '3114.590087891', 'angle_rad': '-2.628116809', 'sx': '0.806666682', 'sy': '0.973129272', 'sz': '1.186206910', 'threshold_x': '231.863296509', 'threshold_z': '3109.299916992', 'outward_x': '0.491207817', 'outward_z': '-0.871042411', 'shell_width': '13.422933586', 'shell_depth': '12.146758755', 'ground_storey_height': '3.726111984', 'upper_storey_height': '3.026432037', 'storeys': '2', 'door_width': '1.823066701', 'door_height': '2.668320465', 'door_local_x': '0.000000000', 'door_local_z': '6.073379377', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=371
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
