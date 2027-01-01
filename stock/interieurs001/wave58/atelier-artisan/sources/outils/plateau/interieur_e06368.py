"""E06368 — Maison-atelier de bourses à bouton et cordons latéraux ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E06368', 'entrance_id': '106368', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1944.640000000', 'plan_z': '2756.000000000', 'game_x': '889.359985352', 'game_y': '0.669999957', 'game_z': '2538.000000000', 'angle_rad': '2.938785391', 'sx': '1.349444460', 'sy': '0.990849912', 'sz': '0.955172426', 'threshold_x': '888.374945068', 'threshold_z': '2533.209747620', 'outward_x': '-0.201419849', 'outward_z': '-0.979505000', 'shell_width': '22.454755819', 'shell_depth': '9.780965643', 'ground_storey_height': '3.558142035', 'upper_storey_height': '3.081543227', 'storeys': '3', 'door_width': '3.049744480', 'door_height': '2.716910459', 'door_local_x': '0.000000000', 'door_local_z': '4.890482821', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=162
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
