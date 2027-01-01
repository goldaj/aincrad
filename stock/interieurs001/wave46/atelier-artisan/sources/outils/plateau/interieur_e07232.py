"""E07232 — Maison-atelier de préparation des plis à rabats en gradins ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E07232', 'entrance_id': '107232', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1056.420000000', 'plan_z': '2903.750000000', 'game_x': '3890.419921875', 'game_y': '0.489999980', 'game_z': '2685.750000000', 'angle_rad': '-0.181514245', 'sx': '0.850555561', 'sy': '1.059648395', 'sz': '1.185344855', 'threshold_x': '3891.515486374', 'threshold_z': '2691.719261475', 'outward_x': '0.180519148', 'outward_z': '0.983571470', 'shell_width': '14.153244536', 'shell_depth': '12.137931310', 'ground_storey_height': '4.057393703', 'upper_storey_height': '3.295506507', 'storeys': '2', 'door_width': '1.922255568', 'door_height': '2.905555898', 'door_local_x': '0.000000000', 'door_local_z': '6.068965655', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=197
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
