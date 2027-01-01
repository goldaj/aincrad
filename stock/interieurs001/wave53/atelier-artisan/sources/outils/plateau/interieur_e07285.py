"""E07285 — Maison-atelier de miniatures de tréteaux de lecture inclinés ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E07285', 'entrance_id': '107285', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1374.120000000', 'plan_z': '2913.320000000', 'game_x': '4208.120117188', 'game_y': '0.478719980', 'game_z': '2695.320068359', 'angle_rad': '-0.270351502', 'sx': '0.913888907', 'sy': '1.070314169', 'sz': '1.059482706', 'threshold_x': '4209.568853302', 'threshold_z': '2700.547584229', 'outward_x': '0.267070188', 'outward_z': '0.963677080', 'shell_width': '15.207111410', 'shell_depth': '10.849102911', 'ground_storey_height': '3.999764049', 'upper_storey_height': '3.328677065', 'storeys': '3', 'door_width': '2.065388929', 'door_height': '2.934801451', 'door_local_x': '0.000000000', 'door_local_z': '5.424551455', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=164
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
