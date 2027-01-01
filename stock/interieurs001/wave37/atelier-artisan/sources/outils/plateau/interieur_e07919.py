"""E07919 — Maison-atelier de fabrication des jardinières à rangées séparées ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E07919', 'entrance_id': '107919', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+10', 'plan_x': '-2514.400000000', 'plan_z': '3026.900000000', 'game_x': '319.600006104', 'game_y': '0.334399998', 'game_z': '2808.899902344', 'angle_rad': '2.473829677', 'sx': '0.776111122', 'sy': '0.991950691', 'sz': '1.192241373', 'threshold_x': '315.820049133', 'threshold_z': '2804.106770935', 'outward_x': '-0.619231007', 'outward_z': '-0.785208864', 'shell_width': '12.914489073', 'shell_depth': '12.208551658', 'ground_storey_height': '3.562094930', 'upper_storey_height': '3.084966648', 'storeys': '3', 'door_width': '1.754011136', 'door_height': '2.719928794', 'door_local_x': '0.000000000', 'door_local_z': '6.104275829', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=249
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
