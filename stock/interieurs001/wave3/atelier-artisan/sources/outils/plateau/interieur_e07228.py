"""E07228 — Corbeilles à linge ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E07228', 'entrance_id': '107228', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-453.290000000', 'plan_z': '2902.590000000', 'game_x': '2380.709960938', 'game_y': '0.491639972', 'game_z': '2684.590087891', 'angle_rad': '0.389732013', 'sx': '0.877222203', 'sy': '1.028443336', 'sz': '1.056034478', 'threshold_x': '2378.655661774', 'threshold_z': '2689.591526184', 'outward_x': '-0.379940538', 'outward_z': '0.925010912', 'shell_width': '14.596977458', 'shell_depth': '10.813793055', 'ground_storey_height': '4.145655089', 'upper_storey_height': '3.198458776', 'storeys': '2', 'door_width': '1.982522179', 'door_height': '2.819991629', 'door_local_x': '0.000000000', 'door_local_z': '5.406896527', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
