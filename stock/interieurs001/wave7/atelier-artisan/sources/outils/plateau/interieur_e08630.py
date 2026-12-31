"""E08630 — Carnets à plans de jardin ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E08630', 'entrance_id': '108630', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2442.430000000', 'plan_z': '3150.870000000', 'game_x': '391.570007324', 'game_y': '0.188519999', 'game_z': '2932.870117188', 'angle_rad': '0.358490620', 'sx': '0.899444429', 'sy': '1.080222249', 'sz': '0.995689672', 'threshold_x': '389.781341095', 'threshold_z': '2937.643959961', 'outward_x': '-0.350861209', 'outward_z': '0.936427473', 'shell_width': '14.966755293', 'shell_depth': '10.195862240', 'ground_storey_height': '4.136170992', 'upper_storey_height': '3.359491194', 'storeys': '2', 'door_width': '2.032744409', 'door_height': '2.961969407', 'door_local_x': '0.000000000', 'door_local_z': '5.097931120', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=303
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
