"""E07548 — Atelier des bacs de pousses aromatiques ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E07548', 'entrance_id': '107548', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1707.310000000', 'plan_z': '2956.840000000', 'game_x': '1126.689941406', 'game_y': '0.419999987', 'game_z': '2738.840087891', 'angle_rad': '-2.530901929', 'sx': '1.068888900', 'sy': '1.007233739', 'sz': '1.050862074', 'threshold_x': '1129.775250549', 'threshold_z': '2734.432172241', 'outward_x': '0.573433474', 'outward_z': '-0.819252129', 'shell_width': '17.786311292', 'shell_depth': '10.760827641', 'ground_storey_height': '3.764032482', 'upper_storey_height': '3.132496928', 'storeys': '3', 'door_width': '2.415688914', 'door_height': '2.761834912', 'door_local_x': '0.000000000', 'door_local_z': '5.380413821', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
