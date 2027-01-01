"""E08442 — Maison-atelier de petits étuis à fermoir oblong et deux brides ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E08442', 'entrance_id': '108442', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1819.260000000', 'plan_z': '3121.960000000', 'game_x': '1014.739990234', 'game_y': '0.219999999', 'game_z': '2903.959960938', 'angle_rad': '0.692023038', 'sx': '1.149999975', 'sy': '1.119107604', 'sz': '0.940517279', 'threshold_x': '1011.667271118', 'threshold_z': '2907.667647705', 'outward_x': '-0.638096139', 'outward_z': '0.769956698', 'shell_width': '19.135999591', 'shell_depth': '9.630896933', 'ground_storey_height': '4.018715406', 'upper_storey_height': '3.480424649', 'storeys': '3', 'door_width': '2.598999944', 'door_height': '3.068593050', 'door_local_x': '0.000000000', 'door_local_z': '4.815448467', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
