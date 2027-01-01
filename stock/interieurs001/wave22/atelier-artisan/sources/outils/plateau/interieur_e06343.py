"""E06343 — Maison-atelier des potiers de petites cruches émaillées ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06343', 'entrance_id': '106343', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+09', 'plan_x': '2026.300000000', 'plan_z': '2750.540000000', 'game_x': '4860.299804688', 'game_y': '0.680000007', 'game_z': '2532.540039062', 'angle_rad': '-2.821324726', 'sx': '1.421111110', 'sy': '1.002684474', 'sz': '1.087930988', 'threshold_x': '4862.053422089', 'threshold_z': '2527.253071289', 'outward_x': '0.314820876', 'outward_z': '-0.949151103', 'shell_width': '23.647288868', 'shell_depth': '11.140413319', 'ground_storey_height': '3.839278851', 'upper_storey_height': '3.118348714', 'storeys': '2', 'door_width': '3.211711108', 'door_height': '2.749360828', 'door_local_x': '0.000000000', 'door_local_z': '5.570206659', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=115
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
