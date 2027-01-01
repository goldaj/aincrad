"""E08364 — Atelier des petits bols de baies et noisettes ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E08364', 'entrance_id': '108364', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+10_+11', 'plan_x': '-199.950000000', 'plan_z': '3108.320000000', 'game_x': '2634.050048828', 'game_y': '0.239999995', 'game_z': '2890.320068359', 'angle_rad': '0.361632233', 'sx': '1.156666628', 'sy': '1.002730370', 'sz': '1.256896568', 'threshold_x': '2631.773227386', 'threshold_z': '2896.339146729', 'outward_x': '-0.353801365', 'outward_z': '0.935320583', 'shell_width': '19.246932684', 'shell_depth': '12.870620854', 'ground_storey_height': '3.839454585', 'upper_storey_height': '3.118491449', 'storeys': '2', 'door_width': '2.614066578', 'door_height': '2.749486673', 'door_local_x': '0.000000000', 'door_local_z': '6.435310427', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=242
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
