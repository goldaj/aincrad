"""E08971 — Maison-atelier de pochettes à couture en biais et seul rivet ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08971', 'entrance_id': '108971', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+11', 'plan_x': '1044.100000000', 'plan_z': '3203.760000000', 'game_x': '3878.100097656', 'game_y': '0.116959997', 'game_z': '2985.760009766', 'angle_rad': '2.539977679', 'sx': '1.398888932', 'sy': '1.058094621', 'sz': '1.235344800', 'threshold_x': '3874.520327454', 'threshold_z': '2980.545565186', 'outward_x': '-0.565974633', 'outward_z': '-0.824422656', 'shell_width': '23.277511824', 'shell_depth': '12.649930748', 'ground_storey_height': '3.799617783', 'upper_storey_height': '3.290674270', 'storeys': '3', 'door_width': '3.161488986', 'door_height': '2.901295450', 'door_local_x': '0.000000000', 'door_local_z': '6.324965374', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
