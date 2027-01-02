"""E07352 — Maison-atelier de jardinières à casiers en grille de six cases ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E07352', 'entrance_id': '107352', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+10', 'plan_x': '-1580.760000000', 'plan_z': '2923.850000000', 'game_x': '1253.239990234', 'game_y': '0.466600001', 'game_z': '2705.850097656', 'angle_rad': '-2.822197394', 'sx': '0.994444418', 'sy': '1.034400940', 'sz': '1.260344876', 'threshold_x': '1255.266172791', 'threshold_z': '2699.723487549', 'outward_x': '0.313992462', 'outward_z': '-0.949425476', 'shell_width': '16.547555124', 'shell_depth': '12.905931529', 'ground_storey_height': '3.714533775', 'upper_storey_height': '3.216986923', 'storeys': '3', 'door_width': '2.247444386', 'door_height': '2.836327377', 'door_local_x': '0.000000000', 'door_local_z': '6.452965765', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=242
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
