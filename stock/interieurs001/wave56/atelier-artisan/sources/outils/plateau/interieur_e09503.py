"""E09503 — Maison-atelier de boîtes à laine et fuseau en travers ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E09503', 'entrance_id': '109503', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2407.300000000', 'plan_z': '3279.460000000', 'game_x': '426.700012207', 'game_y': '0.020000000', 'game_z': '3061.459960938', 'angle_rad': '-2.801951564', 'sx': '0.904999988', 'sy': '1.049294114', 'sz': '0.823275862', 'threshold_x': '428.104291382', 'threshold_z': '3057.485583191', 'outward_x': '0.333148707', 'outward_z': '-0.942874297', 'shell_width': '15.059199799', 'shell_depth': '8.430344826', 'ground_storey_height': '3.921212104', 'upper_storey_height': '3.263304695', 'storeys': '3', 'door_width': '2.045299973', 'door_height': '2.877164461', 'door_local_x': '0.000000000', 'door_local_z': '4.215172413', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=380
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
