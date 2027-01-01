"""E09095 — Maison-atelier de montage des petites boîtes à pièces avec trousse ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E09095', 'entrance_id': '109095', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2510.870000000', 'plan_z': '3222.150000000', 'game_x': '323.130004883', 'game_y': '0.099999994', 'game_z': '3004.149902344', 'angle_rad': '-2.820277538', 'sx': '0.795000015', 'sy': '0.990290046', 'sz': '1.061206908', 'threshold_x': '324.845945587', 'threshold_z': '2998.994598389', 'outward_x': '0.315814642', 'outward_z': '-0.948820906', 'shell_width': '13.228800248', 'shell_depth': '10.866758738', 'ground_storey_height': '3.700713901', 'upper_storey_height': '3.079802042', 'storeys': '3', 'door_width': '1.796700034', 'door_height': '2.715375305', 'door_local_x': '0.000000000', 'door_local_z': '5.433379369', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=327
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
