"""E07453 — Maison-atelier de cahiers à coins de reliure renforcés ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E07453', 'entrance_id': '107453', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '946.760000000', 'plan_z': '2939.760000000', 'game_x': '3780.760009766', 'game_y': '0.449999988', 'game_z': '2721.760009766', 'angle_rad': '-0.164933610', 'sx': '1.412222250', 'sy': '1.063264012', 'sz': '0.928448286', 'threshold_x': '3781.540497437', 'threshold_z': '2726.449154358', 'outward_x': '0.164186842', 'outward_z': '0.986429258', 'shell_width': '23.499378245', 'shell_depth': '9.507310453', 'ground_storey_height': '3.818181068', 'upper_storey_height': '3.306751078', 'storeys': '3', 'door_width': '3.191622286', 'door_height': '2.915469922', 'door_local_x': '0.000000000', 'door_local_z': '4.753655226', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=213
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
