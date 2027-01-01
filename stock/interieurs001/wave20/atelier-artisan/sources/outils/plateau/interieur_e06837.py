"""E06837 — Atelier des housses de coussin pliées en deux ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06837', 'entrance_id': '106837', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+10', 'plan_x': '-1304.240000000', 'plan_z': '2833.190000000', 'game_x': '1529.760009766', 'game_y': '0.579239964', 'game_z': '2615.189941406', 'angle_rad': '2.756922093', 'sx': '0.864999992', 'sy': '1.011911392', 'sz': '1.223275875', 'threshold_x': '1527.409730530', 'threshold_z': '2609.384468384', 'outward_x': '-0.375253792', 'outward_z': '-0.926922106', 'shell_width': '14.393599871', 'shell_depth': '12.526344958', 'ground_storey_height': '3.633773809', 'upper_storey_height': '3.147044430', 'storeys': '3', 'door_width': '1.954899982', 'door_height': '2.774661037', 'door_local_x': '0.000000000', 'door_local_z': '6.263172479', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=168
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
