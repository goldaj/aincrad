"""E09557 — Atelier des petits masques abstraits ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09557', 'entrance_id': '109557', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+11', 'plan_x': '1203.090000000', 'plan_z': '3284.950000000', 'game_x': '4037.090087891', 'game_y': '0.012200000', 'game_z': '3066.949951172', 'angle_rad': '-2.767568595', 'sx': '0.897222224', 'sy': '0.970790088', 'sz': '1.011206906', 'threshold_x': '4038.981717072', 'threshold_z': '3062.130511780', 'outward_x': '0.365364233', 'outward_z': '-0.930864639', 'shell_width': '14.929777806', 'shell_depth': '10.354758715', 'ground_storey_height': '3.913254845', 'upper_storey_height': '3.019157174', 'storeys': '2', 'door_width': '2.027722226', 'door_height': '2.661906422', 'door_local_x': '0.000000000', 'door_local_z': '5.177379358', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
