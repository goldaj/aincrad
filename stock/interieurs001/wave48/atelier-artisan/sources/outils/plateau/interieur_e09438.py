"""E09438 — Maison-atelier de montage des petites maquettes de ponton en bois ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E09438', 'entrance_id': '109438', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2482.780000000', 'plan_z': '3270.420000000', 'game_x': '5316.779785156', 'game_y': '0.039999999', 'game_z': '3052.419921875', 'angle_rad': '0.640012247', 'sx': '0.862777811', 'sy': '1.087362528', 'sz': '1.245689642', 'threshold_x': '5312.970851135', 'threshold_z': '3057.535586548', 'outward_x': '-0.597205265', 'outward_z': '0.802088444', 'shell_width': '14.356622776', 'shell_depth': '12.755861934', 'ground_storey_height': '4.063473767', 'upper_storey_height': '3.381697462', 'storeys': '3', 'door_width': '1.949877853', 'door_height': '2.981548051', 'door_local_x': '0.000000000', 'door_local_z': '6.377930967', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
