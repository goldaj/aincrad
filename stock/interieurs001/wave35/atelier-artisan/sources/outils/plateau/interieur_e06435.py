"""E06435 — Maison-atelier de montage des petites coupes à manche courbé ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E06435', 'entrance_id': '106435', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+09', 'plan_x': '-1396.750000000', 'plan_z': '2767.110000000', 'game_x': '1437.250000000', 'game_y': '0.659999967', 'game_z': '2549.110107422', 'angle_rad': '0.311541286', 'sx': '1.104999966', 'sy': '1.039315581', 'sz': '1.167241356', 'threshold_x': '1435.418115540', 'threshold_z': '2554.798698730', 'outward_x': '-0.306526092', 'outward_z': '0.951862256', 'shell_width': '18.387199441', 'shell_depth': '11.952551485', 'ground_storey_height': '4.189481108', 'upper_storey_height': '3.232271458', 'storeys': '2', 'door_width': '2.497299924', 'door_height': '2.849803324', 'door_local_x': '0.000000000', 'door_local_z': '5.976275743', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=110
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
