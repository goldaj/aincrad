"""E06748 — Atelier des coupelles à trois pieds ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E06748', 'entrance_id': '106748', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+10', 'plan_x': '1462.740000000', 'plan_z': '2818.720000000', 'game_x': '4296.740234375', 'game_y': '0.599999964', 'game_z': '2600.719970703', 'angle_rad': '-0.328470968', 'sx': '1.204999984', 'sy': '0.932767212', 'sz': '1.134482713', 'threshold_x': '4298.614050598', 'threshold_z': '2606.217977905', 'outward_x': '0.322596121', 'outward_z': '0.946536710', 'shell_width': '20.051199738', 'shell_depth': '11.617102984', 'ground_storey_height': '3.571565656', 'upper_storey_height': '2.900906031', 'storeys': '2', 'door_width': '2.723299964', 'door_height': '2.557647696', 'door_local_x': '0.000000000', 'door_local_z': '5.808551492', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
