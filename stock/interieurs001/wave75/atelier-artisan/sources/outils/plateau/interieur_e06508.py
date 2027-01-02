"""E06508 — Maison-atelier de tasses à anse haute et fleur latérale ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06508', 'entrance_id': '106508', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+10', 'plan_x': '559.960000000', 'plan_z': '2779.110000000', 'game_x': '3393.959960938', 'game_y': '0.639999986', 'game_z': '2561.110107422', 'angle_rad': '0.714886880', 'sx': '0.918888912', 'sy': '1.169302940', 'sz': '1.176724131', 'threshold_x': '3390.010493774', 'threshold_z': '2565.659860840', 'outward_x': '-0.655531997', 'outward_z': '0.755167400', 'shell_width': '15.290311491', 'shell_depth': '12.049655105', 'ground_storey_height': '4.198966859', 'upper_storey_height': '3.636532145', 'storeys': '3', 'door_width': '2.076688940', 'door_height': '3.206228662', 'door_local_x': '0.000000000', 'door_local_z': '6.024827552', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=86
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
