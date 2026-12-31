"""E05044 — Atelier des supports de bouteilles à croisillons ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E05044', 'entrance_id': '105044', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+09', 'plan_x': '-416.990000000', 'plan_z': '2541.250000000', 'game_x': '2417.010009766', 'game_y': '0.939999998', 'game_z': '2323.250000000', 'angle_rad': '0.692895730', 'sx': '1.263888887', 'sy': '1.012689948', 'sz': '1.063793085', 'threshold_x': '2413.530883789', 'threshold_z': '2327.440627441', 'outward_x': '-0.638767830', 'outward_z': '0.769399544', 'shell_width': '21.031111081', 'shell_depth': '10.893241191', 'ground_storey_height': '3.784422336', 'upper_storey_height': '3.149465739', 'storeys': '3', 'door_width': '2.856388885', 'door_height': '2.776795838', 'door_local_x': '0.000000000', 'door_local_z': '5.446620596', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=0
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
