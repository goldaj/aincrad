"""E08337 — Maison-atelier de préparation des petits pots de fleurs à trèfle ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E08337', 'entrance_id': '108337', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2563.290000000', 'plan_z': '3104.070000000', 'game_x': '270.709991455', 'game_y': '0.245719999', 'game_z': '2886.070068359', 'angle_rad': '-0.646644501', 'sx': '1.362777791', 'sy': '0.946466506', 'sz': '1.225000008', 'threshold_x': '274.488945007', 'threshold_z': '2891.075814514', 'outward_x': '0.602511745', 'outward_z': '0.798110015', 'shell_width': '22.676622439', 'shell_depth': '12.544000082', 'ground_storey_height': '3.624020250', 'upper_storey_height': '2.943510832', 'storeys': '2', 'door_width': '3.079877807', 'door_height': '2.595211158', 'door_local_x': '0.000000000', 'door_local_z': '6.272000041', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
