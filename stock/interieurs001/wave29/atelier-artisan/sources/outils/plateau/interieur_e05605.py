"""E05605 — Maison-atelier de fabrication des petits casiers de pots à deux niveaux ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E05605', 'entrance_id': '105605', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+09', 'plan_x': '-1445.010000000', 'plan_z': '2630.350000000', 'game_x': '1388.989990234', 'game_y': '0.829999983', 'game_z': '2412.350097656', 'angle_rad': '0.387637625', 'sx': '0.973333320', 'sy': '1.076406479', 'sz': '1.029310348', 'threshold_x': '1386.997891693', 'threshold_z': '2417.229151917', 'outward_x': '-0.378002374', 'outward_z': '0.925804626', 'shell_width': '16.196266451', 'shell_depth': '10.540137964', 'ground_storey_height': '4.121560408', 'upper_storey_height': '3.347624149', 'storeys': '2', 'door_width': '2.199733304', 'door_height': '2.951506565', 'door_local_x': '0.000000000', 'door_local_z': '5.270068982', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
