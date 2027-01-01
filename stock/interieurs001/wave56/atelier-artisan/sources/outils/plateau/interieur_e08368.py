"""E08368 — Maison-atelier de plateaux avec coupe et tranche de tarte ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E08368', 'entrance_id': '108368', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+11', 'plan_x': '1651.740000000', 'plan_z': '3108.440000000', 'game_x': '4485.740234375', 'game_y': '0.239999995', 'game_z': '2890.439941406', 'angle_rad': '-2.723237226', 'sx': '1.352222235', 'sy': '1.001849890', 'sz': '1.037931020', 'threshold_x': '4487.899174805', 'threshold_z': '2885.584040833', 'outward_x': '0.406258261', 'outward_z': '-0.913758297', 'shell_width': '22.500977984', 'shell_depth': '10.628413647', 'ground_storey_height': '3.597642954', 'upper_storey_height': '3.115753157', 'storeys': '3', 'door_width': '3.056022250', 'door_height': '2.747072398', 'door_local_x': '0.000000000', 'door_local_z': '5.314206823', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=246
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
