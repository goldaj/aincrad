"""E05208 — Maison-atelier de montage de petites maquettes de chaises pliantes ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E05208', 'entrance_id': '105208', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+09', 'plan_x': '1283.730000000', 'plan_z': '2567.070000000', 'game_x': '4117.729980469', 'game_y': '0.909999967', 'game_z': '2349.070068359', 'angle_rad': '-0.148702057', 'sx': '0.718333323', 'sy': '1.067856431', 'sz': '1.140517271', 'threshold_x': '4118.595121765', 'threshold_z': '2354.845073853', 'outward_x': '0.148154638', 'outward_z': '0.988964207', 'shell_width': '11.953066503', 'shell_depth': '11.678896850', 'ground_storey_height': '4.088822274', 'upper_storey_height': '3.321033500', 'storeys': '2', 'door_width': '1.623433311', 'door_height': '2.928062334', 'door_local_x': '0.000000000', 'door_local_z': '5.839448425', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=67
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
