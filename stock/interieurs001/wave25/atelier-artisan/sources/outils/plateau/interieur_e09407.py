"""E09407 — Maison-atelier de sculpture de petites grenouilles en bois ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09407', 'entrance_id': '109407', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+11', 'plan_x': '1287.970000000', 'plan_z': '3265.330000000', 'game_x': '4121.970214844', 'game_y': '0.040679999', 'game_z': '3047.330078125', 'angle_rad': '0.342782682', 'sx': '0.894444427', 'sy': '0.985912800', 'sz': '1.150000014', 'threshold_x': '4119.991204071', 'threshold_z': '3052.875532227', 'outward_x': '-0.336109184', 'outward_z': '0.941823028', 'shell_width': '14.883555271', 'shell_depth': '11.776000141', 'ground_storey_height': '3.775060111', 'upper_storey_height': '3.066188807', 'storeys': '2', 'door_width': '2.021444406', 'door_height': '2.703372897', 'door_local_x': '0.000000000', 'door_local_z': '5.888000071', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=359
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
