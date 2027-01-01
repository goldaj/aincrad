"""E06242 — Maison-atelier de plats à pied haut et trois grains de bord ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E06242', 'entrance_id': '106242', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1305.700000000', 'plan_z': '2734.980000000', 'game_x': '4139.700195312', 'game_y': '0.699999988', 'game_z': '2516.979980469', 'angle_rad': '3.000744584', 'sx': '0.704444423', 'sy': '1.091329694', 'sz': '0.950862052', 'threshold_x': '4139.016753540', 'threshold_z': '2512.159777222', 'outward_x': '-0.140382837', 'outward_z': '-0.990097298', 'shell_width': '11.721955191', 'shell_depth': '9.736827409', 'ground_storey_height': '3.918964930', 'upper_storey_height': '3.394035348', 'storeys': '3', 'door_width': '1.592044395', 'door_height': '2.992426020', 'door_local_x': '0.000000000', 'door_local_z': '4.868413705', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
