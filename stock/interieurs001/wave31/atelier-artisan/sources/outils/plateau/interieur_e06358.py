"""E06358 — Maison-atelier de couture de petits coussins à rayure en biais ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E06358', 'entrance_id': '106358', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1273.770000000', 'plan_z': '2753.870000000', 'game_x': '1560.229980469', 'game_y': '0.676519990', 'game_z': '2535.870117188', 'angle_rad': '-2.738596133', 'sx': '1.036666648', 'sy': '1.021363378', 'sz': '0.972413777', 'threshold_x': '1562.182532959', 'threshold_z': '2531.290207214', 'outward_x': '0.392176568', 'outward_z': '-0.919889961', 'shell_width': '17.250133018', 'shell_depth': '9.957517078', 'ground_storey_height': '4.117115775', 'upper_storey_height': '3.176440104', 'storeys': '2', 'door_width': '2.342866624', 'door_height': '2.800578381', 'door_local_x': '0.000000000', 'door_local_z': '4.978758539', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
