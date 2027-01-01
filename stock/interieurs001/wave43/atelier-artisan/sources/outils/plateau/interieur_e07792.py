"""E07792 — Maison-atelier de fabrication des petits treillages en croix ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E07792', 'entrance_id': '107792', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1074.840000000', 'plan_z': '3003.610000000', 'game_x': '1759.160034180', 'game_y': '0.367559999', 'game_z': '2785.610107422', 'angle_rad': '3.021688533', 'sx': '1.392222232', 'sy': '1.017575264', 'sz': '0.935344833', 'threshold_x': '1758.587192421', 'threshold_z': '2780.855526123', 'outward_x': '-0.119617017', 'outward_z': '-0.992820109', 'shell_width': '23.166577945', 'shell_depth': '9.577931093', 'ground_storey_height': '3.896295686', 'upper_storey_height': '3.164659071', 'storeys': '2', 'door_width': '3.146422245', 'door_height': '2.790191374', 'door_local_x': '0.000000000', 'door_local_z': '4.788965547', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=219
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
