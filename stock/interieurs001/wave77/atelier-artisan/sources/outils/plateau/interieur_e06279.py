"""E06279 — Maison-atelier de ornements métalliques à trois anneaux sur pied haut ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E06279', 'entrance_id': '106279', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '603.780000000', 'plan_z': '2741.380000000', 'game_x': '3437.780029297', 'game_y': '0.689999998', 'game_z': '2523.379882812', 'angle_rad': '-2.494250011', 'sx': '1.111666657', 'sy': '1.106363773', 'sz': '0.892241374', 'threshold_x': '3440.535013733', 'threshold_z': '2519.735818481', 'outward_x': '0.603068792', 'outward_z': '-0.797689183', 'shell_width': '18.498133165', 'shell_depth': '9.136551667', 'ground_storey_height': '3.972952310', 'upper_storey_height': '3.440791335', 'storeys': '3', 'door_width': '2.512366644', 'door_height': '3.033649467', 'door_local_x': '0.000000000', 'door_local_z': '4.568275834', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
