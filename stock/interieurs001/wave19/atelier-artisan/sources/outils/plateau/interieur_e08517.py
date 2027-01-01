"""E08517 — Atelier des bols de crème à décor de feuille ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E08517', 'entrance_id': '108517', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+11', 'plan_x': '1656.030000000', 'plan_z': '3134.100000000', 'game_x': '4490.029785156', 'game_y': '0.205599993', 'game_z': '2916.100097656', 'angle_rad': '0.440521104', 'sx': '1.316666705', 'sy': '1.107865930', 'sz': '0.988793104', 'threshold_x': '4487.871028595', 'threshold_z': '2920.679387817', 'outward_x': '-0.426410877', 'outward_z': '0.904529582', 'shell_width': '21.909333967', 'shell_depth': '10.125241384', 'ground_storey_height': '3.978346553', 'upper_storey_height': '3.445463041', 'storeys': '3', 'door_width': '2.975666753', 'door_height': '3.037768379', 'door_local_x': '0.000000000', 'door_local_z': '5.062620692', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
