"""E08778 — Maison-atelier de finition des étuis à deux rabats opposés ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08778', 'entrance_id': '108778', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-956.310000000', 'plan_z': '3173.990000000', 'game_x': '1877.689941406', 'game_y': '0.156039998', 'game_z': '2955.989990234', 'angle_rad': '-2.646442719', 'sx': '1.130000006', 'sy': '1.037845373', 'sz': '1.073275839', 'threshold_x': '1880.301047058', 'threshold_z': '2951.154801941', 'outward_x': '0.475163584', 'outward_z': '-0.879897476', 'shell_width': '18.803200094', 'shell_depth': '10.990344591', 'ground_storey_height': '3.878428159', 'upper_storey_height': '3.227699111', 'storeys': '3', 'door_width': '2.553800013', 'door_height': '2.845772013', 'door_local_x': '0.000000000', 'door_local_z': '5.495172296', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
