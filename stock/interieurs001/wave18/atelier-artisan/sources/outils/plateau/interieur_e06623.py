"""E06623 — Atelier des petits supports de reçus pliés ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06623', 'entrance_id': '106623', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-346.440000000', 'plan_z': '2797.640000000', 'game_x': '2487.560058594', 'game_y': '0.620000005', 'game_z': '2579.639892578', 'angle_rad': '0.662526978', 'sx': '0.860000023', 'sy': '1.029775381', 'sz': '1.263793089', 'threshold_x': '2483.579907532', 'threshold_z': '2584.741591187', 'outward_x': '-0.615111185', 'outward_z': '0.788440378', 'shell_width': '14.310400382', 'shell_depth': '12.941241234', 'ground_storey_height': '3.943009934', 'upper_storey_height': '3.202601435', 'storeys': '2', 'door_width': '1.943600052', 'door_height': '2.823644095', 'door_local_x': '0.000000000', 'door_local_z': '6.470620617', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
