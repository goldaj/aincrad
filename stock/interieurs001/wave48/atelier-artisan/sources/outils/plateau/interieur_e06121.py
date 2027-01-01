"""E06121 — Maison-atelier de montage de dessous-de-plat à trois anneaux alignés ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E06121', 'entrance_id': '106121', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1394.140000000', 'plan_z': '2714.620000000', 'game_x': '1439.859985352', 'game_y': '0.723519981', 'game_z': '2496.620117188', 'angle_rad': '0.393048156', 'sx': '1.084444407', 'sy': '1.149273396', 'sz': '0.925862057', 'threshold_x': '1438.044378815', 'threshold_z': '2500.999054871', 'outward_x': '-0.383005912', 'outward_z': '0.923745891', 'shell_width': '18.045154935', 'shell_depth': '9.480827460', 'ground_storey_height': '4.127040763', 'upper_storey_height': '3.574240260', 'storeys': '3', 'door_width': '2.450844360', 'door_height': '3.151307651', 'door_local_x': '0.000000000', 'door_local_z': '4.740413730', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=54
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
