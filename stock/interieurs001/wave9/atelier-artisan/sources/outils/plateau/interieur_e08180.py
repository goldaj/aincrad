"""E08180 — Atelier des pots de fleurs à deux niveaux ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08180', 'entrance_id': '108180', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1771.100000000', 'plan_z': '3075.080000000', 'game_x': '1062.900024414', 'game_y': '0.280000001', 'game_z': '2857.080078125', 'angle_rad': '-2.476447689', 'sx': '1.076666654', 'sy': '0.964724720', 'sz': '0.887931035', 'threshold_x': '1065.705821533', 'threshold_z': '2853.502998352', 'outward_x': '0.617173202', 'outward_z': '-0.786827325', 'shell_width': '17.915733118', 'shell_depth': '9.092413800', 'ground_storey_height': '3.888805344', 'upper_storey_height': '3.000293878', 'storeys': '2', 'door_width': '2.433266637', 'door_height': '2.645275181', 'door_local_x': '0.000000000', 'door_local_z': '4.546206900', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=197
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
