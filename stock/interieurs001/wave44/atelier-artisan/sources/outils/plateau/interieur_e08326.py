"""E08326 — Maison-atelier de préparation des tartes à liseré de graines ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E08326', 'entrance_id': '108326', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2400.100000000', 'plan_z': '3102.630000000', 'game_x': '5234.100097656', 'game_y': '0.250000000', 'game_z': '2884.629882812', 'angle_rad': '-2.468244625', 'sx': '1.386111062', 'sy': '1.132560134', 'sz': '0.951724160', 'threshold_x': '5237.138825989', 'threshold_z': '2880.820607300', 'outward_x': '0.623606759', 'outward_z': '-0.781738198', 'shell_width': '23.064888079', 'shell_depth': '9.745655403', 'ground_storey_height': '4.067023441', 'upper_storey_height': '3.522262017', 'storeys': '3', 'door_width': '3.132611001', 'door_height': '3.105479887', 'door_local_x': '0.000000000', 'door_local_z': '4.872827702', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
