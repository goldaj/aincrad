"""E07736 — Maison-atelier de préparation des pots de feuilles à deux tiges ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E07736', 'entrance_id': '107736', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+10', 'plan_x': '-397.110000000', 'plan_z': '2994.060000000', 'game_x': '2436.889892578', 'game_y': '0.375759989', 'game_z': '2776.060058594', 'angle_rad': '0.377689262', 'sx': '1.390555572', 'sy': '1.004070997', 'sz': '1.143103491', 'threshold_x': '2434.731575317', 'threshold_z': '2781.500246582', 'outward_x': '-0.368773581', 'outward_z': '0.929519255', 'shell_width': '23.138844712', 'shell_depth': '11.705379745', 'ground_storey_height': '4.047410190', 'upper_storey_height': '3.122660801', 'storeys': '2', 'door_width': '3.142655592', 'door_height': '2.753162674', 'door_local_x': '0.000000000', 'door_local_z': '5.852689873', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=249
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
