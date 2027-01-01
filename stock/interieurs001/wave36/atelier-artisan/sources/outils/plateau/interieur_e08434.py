"""E08434 — Maison-atelier de fabrication des jardinières à étagère latérale ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E08434', 'entrance_id': '108434', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2470.660000000', 'plan_z': '3120.420000000', 'game_x': '363.339996338', 'game_y': '0.219999999', 'game_z': '2902.419921875', 'angle_rad': '-2.788338006', 'sx': '0.762222222', 'sy': '1.117501497', 'sz': '0.854310320', 'threshold_x': '364.853219910', 'threshold_z': '2898.315944214', 'outward_x': '0.345953313', 'outward_z': '-0.938251728', 'shell_width': '12.683377770', 'shell_depth': '8.748137681', 'ground_storey_height': '4.012947877', 'upper_storey_height': '3.475429657', 'storeys': '3', 'door_width': '1.722622221', 'door_height': '3.064189106', 'door_local_x': '0.000000000', 'door_local_z': '4.374068840', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=279
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
