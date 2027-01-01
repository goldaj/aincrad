"""E07329 — Maison-atelier des petits supports de tiges et bourgeons ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E07329', 'entrance_id': '107329', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1308.640000000', 'plan_z': '2919.940000000', 'game_x': '4142.640136719', 'game_y': '0.469999999', 'game_z': '2701.939941406', 'angle_rad': '2.985909284', 'sx': '1.326111150', 'sy': '1.037461042', 'sz': '1.200862128', 'threshold_x': '4141.686792908', 'threshold_z': '2695.865887451', 'outward_x': '-0.155055240', 'outward_z': '-0.987905801', 'shell_width': '22.066489542', 'shell_depth': '12.296828188', 'ground_storey_height': '4.182005462', 'upper_storey_height': '3.226503842', 'storeys': '2', 'door_width': '2.997011200', 'door_height': '2.844718178', 'door_local_x': '0.000000000', 'door_local_z': '6.148414094', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=241
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
