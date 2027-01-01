"""E08593 — Maison-atelier de broches à deux perles et feuille centrale ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E08593', 'entrance_id': '108593', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2131.820000000', 'plan_z': '3145.300000000', 'game_x': '4965.819824219', 'game_y': '0.190799996', 'game_z': '2927.300048828', 'angle_rad': '-0.459196135', 'sx': '1.296111146', 'sy': '1.062415361', 'sz': '1.032758632', 'threshold_x': '4968.163489838', 'threshold_z': '2932.040012817', 'outward_x': '0.443227658', 'outward_z': '0.896409082', 'shell_width': '21.567289473', 'shell_depth': '10.575448388', 'ground_storey_height': '3.815133563', 'upper_storey_height': '3.304111774', 'storeys': '3', 'door_width': '2.929211190', 'door_height': '2.913142921', 'door_local_x': '0.000000000', 'door_local_z': '5.287724194', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=321
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
