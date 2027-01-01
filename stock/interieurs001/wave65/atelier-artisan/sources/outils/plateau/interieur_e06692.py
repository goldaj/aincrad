"""E06692 — Maison-atelier de cadres à tissage à deux bandes en X ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E06692', 'entrance_id': '106692', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+10', 'plan_x': '387.300000000', 'plan_z': '2809.420000000', 'game_x': '3221.300048828', 'game_y': '0.610000014', 'game_z': '2591.419921875', 'angle_rad': '-2.456027335', 'sx': '0.779444463', 'sy': '1.021842241', 'sz': '0.967241398', 'threshold_x': '3224.435387878', 'threshold_z': '2587.586557007', 'outward_x': '0.633110704', 'outward_z': '-0.774061262', 'shell_width': '12.969955868', 'shell_depth': '9.904551918', 'ground_storey_height': '3.669435488', 'upper_storey_height': '3.177929370', 'storeys': '3', 'door_width': '1.761544487', 'door_height': '2.801891426', 'door_local_x': '0.000000000', 'door_local_z': '4.952275959', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=206
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
