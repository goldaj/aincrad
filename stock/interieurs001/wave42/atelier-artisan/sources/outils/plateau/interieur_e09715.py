"""E09715 — Maison-atelier de montage des petites boîtes à boutons sur plateau ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E09715', 'entrance_id': '109715', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+12', 'plan_x': '1313.500000000', 'plan_z': '3308.360000000', 'game_x': '4147.500000000', 'game_y': '-0.010000000', 'game_z': '3090.360107422', 'angle_rad': '0.356570766', 'sx': '1.138888892', 'sy': '1.026669621', 'sz': '0.874137926', 'threshold_x': '4145.937739563', 'threshold_z': '3094.554176331', 'outward_x': '-0.349062759', 'outward_z': '0.937099349', 'shell_width': '18.951111167', 'shell_depth': '8.951172367', 'ground_storey_height': '3.836664375', 'upper_storey_height': '3.192942523', 'storeys': '3', 'door_width': '2.573888897', 'door_height': '2.815128102', 'door_local_x': '0.000000000', 'door_local_z': '4.475586183', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=301
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
