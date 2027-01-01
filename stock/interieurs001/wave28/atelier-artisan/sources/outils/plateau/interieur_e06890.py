"""E06890 — Maison-atelier de montage des petites liasses à support de cire ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E06890', 'entrance_id': '106890', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '751.260000000', 'plan_z': '2843.120000000', 'game_x': '3585.260009766', 'game_y': '0.569519997', 'game_z': '2625.120117188', 'angle_rad': '2.599667911', 'sx': '1.186111105', 'sy': '0.977249801', 'sz': '1.098275881', 'threshold_x': '3582.359656677', 'threshold_z': '2620.302646790', 'outward_x': '-0.515785907', 'outward_z': '-0.856717514', 'shell_width': '19.736888789', 'shell_depth': '11.246345019', 'ground_storey_height': '3.939293948', 'upper_storey_height': '3.039246882', 'storeys': '2', 'door_width': '2.680611098', 'door_height': '2.679618955', 'door_local_x': '0.000000000', 'door_local_z': '5.623172510', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
