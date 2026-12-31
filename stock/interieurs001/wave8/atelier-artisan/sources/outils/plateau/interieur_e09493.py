"""E09493 — Atelier des ornements en bois courbé ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09493', 'entrance_id': '109493', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1203.670000000', 'plan_z': '3277.420000000', 'game_x': '1630.329956055', 'game_y': '0.022319999', 'game_z': '3059.419921875', 'angle_rad': '0.423591395', 'sx': '1.174444467', 'sy': '1.028174043', 'sz': '1.262930995', 'threshold_x': '1627.672105103', 'threshold_z': '3065.314636230', 'outward_x': '-0.411037079', 'outward_z': '0.911618626', 'shell_width': '19.542755932', 'shell_depth': '12.932413389', 'ground_storey_height': '3.936878410', 'upper_storey_height': '3.197621273', 'storeys': '2', 'door_width': '2.654244496', 'door_height': '2.819253225', 'door_local_x': '0.000000000', 'door_local_z': '6.466206695', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
