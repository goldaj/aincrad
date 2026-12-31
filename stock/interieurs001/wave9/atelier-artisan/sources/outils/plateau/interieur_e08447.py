"""E08447 — Atelier des dessous de plats ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08447', 'entrance_id': '108447', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+11', 'plan_x': '-2291.010000000', 'plan_z': '3122.770000000', 'game_x': '542.989990234', 'game_y': '0.219999999', 'game_z': '2904.770019531', 'angle_rad': '-2.857976646', 'sx': '1.377222196', 'sy': '0.984835565', 'sz': '1.046551682', 'threshold_x': '544.489410553', 'threshold_z': '2899.625741577', 'outward_x': '0.279829018', 'outward_z': '-0.960049853', 'shell_width': '22.916977346', 'shell_depth': '10.716689220', 'ground_storey_height': '3.770935379', 'upper_storey_height': '3.062838607', 'storeys': '2', 'door_width': '3.112522164', 'door_height': '2.700419119', 'door_local_x': '0.000000000', 'door_local_z': '5.358344610', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=217
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
