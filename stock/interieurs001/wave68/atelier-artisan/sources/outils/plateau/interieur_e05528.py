"""E05528 — Maison-atelier de plaques en relief à trois bandes ondulées ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E05528', 'entrance_id': '105528', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1207.680000000', 'plan_z': '2618.050000000', 'game_x': '4041.679931641', 'game_y': '0.839999974', 'game_z': '2400.050048828', 'angle_rad': '3.015754419', 'sx': '0.807222222', 'sy': '0.960803926', 'sz': '0.880172385', 'threshold_x': '4041.114339256', 'threshold_z': '2395.579199829', 'outward_x': '-0.125506384', 'outward_z': '-0.992092812', 'shell_width': '13.432177781', 'shell_depth': '9.012965221', 'ground_storey_height': '3.450246898', 'upper_storey_height': '2.988100210', 'storeys': '3', 'door_width': '1.824322223', 'door_height': '2.634524365', 'door_local_x': '0.000000000', 'door_local_z': '4.506482610', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=140
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
