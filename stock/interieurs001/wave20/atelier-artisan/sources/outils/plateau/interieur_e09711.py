"""E09711 — Atelier des petits coffrets de chevet à tiroirs ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E09711', 'entrance_id': '109711', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+12', 'plan_x': '-777.550000000', 'plan_z': '3308.070000000', 'game_x': '2056.449951172', 'game_y': '-0.010000000', 'game_z': '3090.070068359', 'angle_rad': '-2.794446674', 'sx': '0.796666682', 'sy': '1.039191484', 'sz': '0.972413792', 'threshold_x': '2058.143801727', 'threshold_z': '3085.388305054', 'outward_x': '0.340215425', 'outward_z': '-0.940347523', 'shell_width': '13.256533581', 'shell_depth': '9.957517232', 'ground_storey_height': '4.188980874', 'upper_storey_height': '3.231885517', 'storeys': '2', 'door_width': '1.800466700', 'door_height': '2.849463050', 'door_local_x': '0.000000000', 'door_local_z': '4.978758616', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=330
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
