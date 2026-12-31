"""E09459 — Atelier des étuis à aiguilles de couture ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09459', 'entrance_id': '109459', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-946.700000000', 'plan_z': '3273.080000000', 'game_x': '1887.300048828', 'game_y': '0.029999999', 'game_z': '3055.080078125', 'angle_rad': '-2.677335065', 'sx': '1.103333313', 'sy': '0.994539618', 'sz': '1.114655174', 'threshold_x': '1889.855425415', 'threshold_z': '3049.977109070', 'outward_x': '0.447759095', 'outward_z': '-0.894154233', 'shell_width': '18.359466321', 'shell_depth': '11.414068982', 'ground_storey_height': '3.716594554', 'upper_storey_height': '3.093018214', 'storeys': '3', 'door_width': '2.493533286', 'door_height': '2.727027634', 'door_local_x': '0.000000000', 'door_local_z': '5.707034491', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=281
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
