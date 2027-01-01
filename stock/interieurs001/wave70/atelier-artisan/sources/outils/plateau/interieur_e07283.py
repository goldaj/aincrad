"""E07283 — Maison-atelier de jardinières à casiers en trois triangles ouverts ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E07283', 'entrance_id': '107283', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '2021.660000000', 'plan_z': '2912.700000000', 'game_x': '4855.660156250', 'game_y': '0.479999989', 'game_z': '2694.699951172', 'angle_rad': '0.285012287', 'sx': '1.234444411', 'sy': '1.026673675', 'sz': '1.081896569', 'threshold_x': '4854.102672729', 'threshold_z': '2700.015795898', 'outward_x': '-0.281169243', 'outward_z': '0.959658198', 'shell_width': '20.541155002', 'shell_depth': '11.078620866', 'ground_storey_height': '3.836679522', 'upper_storey_height': '3.192955128', 'storeys': '3', 'door_width': '2.789844369', 'door_height': '2.815139216', 'door_local_x': '0.000000000', 'door_local_z': '5.539310433', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=173
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
