"""E05602 — Maison-atelier d’ssemblage de supports de vase en fil ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E05602', 'entrance_id': '105602', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2277.340000000', 'plan_z': '2629.950000000', 'game_x': '556.659973145', 'game_y': '0.829999983', 'game_z': '2411.949951172', 'angle_rad': '0.387114036', 'sx': '0.761666651', 'sy': '1.028858900', 'sz': '0.943965497', 'threshold_x': '554.835391693', 'threshold_z': '2416.425416565', 'outward_x': '-0.377517581', 'outward_z': '0.926002417', 'shell_width': '12.674133065', 'shell_depth': '9.666206693', 'ground_storey_height': '3.844845710', 'upper_storey_height': '3.199751179', 'storeys': '3', 'door_width': '1.721366630', 'door_height': '2.821131104', 'door_local_x': '0.000000000', 'door_local_z': '4.833103346', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
