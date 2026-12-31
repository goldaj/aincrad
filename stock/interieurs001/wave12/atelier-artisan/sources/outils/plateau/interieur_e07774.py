"""E07774 — Atelier des boîtes de petits fruits confits ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E07774', 'entrance_id': '107774', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1049.310000000', 'plan_z': '3001.480000000', 'game_x': '1784.689941406', 'game_y': '0.370000005', 'game_z': '2783.479980469', 'angle_rad': '3.029018922', 'sx': '1.033888945', 'sy': '1.029500008', 'sz': '1.031034531', 'threshold_x': '1784.096930656', 'threshold_z': '2778.234497681', 'outward_x': '-0.112336110', 'outward_z': '-0.993670266', 'shell_width': '17.203912050', 'shell_depth': '10.557793601', 'ground_storey_height': '3.696934527', 'upper_storey_height': '3.201745024', 'storeys': '3', 'door_width': '2.336589016', 'door_height': '2.822889021', 'door_local_x': '0.000000000', 'door_local_z': '5.278896800', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=223
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
