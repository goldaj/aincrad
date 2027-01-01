"""E09281 — Maison-atelier de présentation des petits bols de fruits mélangés ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09281', 'entrance_id': '109281', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+11', 'plan_x': '-276.050000000', 'plan_z': '3248.360000000', 'game_x': '2557.949951172', 'game_y': '0.059999999', 'game_z': '3030.360107422', 'angle_rad': '-2.855533170', 'sx': '1.368333285', 'sy': '0.986373723', 'sz': '1.230172442', 'threshold_x': '2559.727219391', 'threshold_z': '3024.317574463', 'outward_x': '0.282174039', 'outward_z': '-0.959363232', 'shell_width': '22.769065866', 'shell_depth': '12.596965807', 'ground_storey_height': '3.976072476', 'upper_storey_height': '3.067622277', 'storeys': '2', 'door_width': '3.092433225', 'door_height': '2.704636747', 'door_local_x': '0.000000000', 'door_local_z': '6.298482903', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=286
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
