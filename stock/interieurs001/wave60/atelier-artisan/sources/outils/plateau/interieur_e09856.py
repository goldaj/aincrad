"""E09856 — Maison-atelier de maquettes de pontons à deux banquettes ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E09856', 'entrance_id': '109856', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+12', 'plan_x': '2327.780000000', 'plan_z': '3331.810000000', 'game_x': '5161.779785156', 'game_y': '-0.039999999', 'game_z': '3113.810058594', 'angle_rad': '-0.519759067', 'sx': '1.316111058', 'sy': '1.040209651', 'sz': '1.186206901', 'threshold_x': '5164.796256714', 'threshold_z': '3119.081380615', 'outward_x': '0.496671038', 'outward_z': '0.867938869', 'shell_width': '21.900088012', 'shell_depth': '12.146758664', 'ground_storey_height': '3.887263466', 'upper_storey_height': '3.235052015', 'storeys': '3', 'door_width': '2.974410992', 'door_height': '2.852254863', 'door_local_x': '0.000000000', 'door_local_z': '6.073379332', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=378
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
