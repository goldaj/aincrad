"""E08777 — Atelier des décorations de portes en forme de feuille ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E08777', 'entrance_id': '108777', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2472.530000000', 'plan_z': '3173.930000000', 'game_x': '361.470001221', 'game_y': '0.156279996', 'game_z': '2955.929931641', 'angle_rad': '0.396887860', 'sx': '1.237777794', 'sy': '1.016597390', 'sz': '1.181034527', 'threshold_x': '359.132573395', 'threshold_z': '2961.506793823', 'outward_x': '-0.386549990', 'outward_z': '0.922268456', 'shell_width': '20.596622499', 'shell_depth': '12.093793556', 'ground_storey_height': '4.097904080', 'upper_storey_height': '3.161617883', 'storeys': '2', 'door_width': '2.797377815', 'door_height': '2.787510044', 'door_local_x': '0.000000000', 'door_local_z': '6.046896778', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=311
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
