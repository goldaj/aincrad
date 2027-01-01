"""E07722 — Atelier des pâtisseries en forme de lune ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E07722', 'entrance_id': '107722', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1233.300000000', 'plan_z': '2990.750000000', 'game_x': '4067.300048828', 'game_y': '0.379999995', 'game_z': '2772.750000000', 'angle_rad': '3.022910265', 'sx': '0.929444449', 'sy': '1.000040293', 'sz': '0.835344834', 'threshold_x': '4066.793639145', 'threshold_z': '2768.503120728', 'outward_x': '-0.118403968', 'outward_z': '-0.992965508', 'shell_width': '15.465955631', 'shell_depth': '8.553931101', 'ground_storey_height': '4.031162420', 'upper_storey_height': '3.110125310', 'storeys': '2', 'door_width': '2.100544455', 'door_height': '2.742110483', 'door_local_x': '0.000000000', 'door_local_z': '4.276965551', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
