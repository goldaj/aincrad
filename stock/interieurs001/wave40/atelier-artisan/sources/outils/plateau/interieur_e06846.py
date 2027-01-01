"""E06846 — Maison-atelier de montage des carnets à cordon marque-page ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06846', 'entrance_id': '106846', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1577.270000000', 'plan_z': '2835.390000000', 'game_x': '1256.729980469', 'game_y': '0.570439994', 'game_z': '2617.389892578', 'angle_rad': '0.333008841', 'sx': '1.402222182', 'sy': '0.958277524', 'sz': '0.991379326', 'threshold_x': '1255.070741882', 'threshold_z': '2622.186902466', 'outward_x': '-0.326888048', 'outward_z': '0.945063069', 'shell_width': '23.332977108', 'shell_depth': '10.151724297', 'ground_storey_height': '3.862816697', 'upper_storey_height': '2.980243098', 'storeys': '2', 'door_width': '3.169022131', 'door_height': '2.627596969', 'door_local_x': '0.000000000', 'door_local_z': '5.075862148', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=188
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
