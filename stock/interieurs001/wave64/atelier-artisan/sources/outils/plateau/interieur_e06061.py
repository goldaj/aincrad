"""E06061 — Maison-atelier de pots à deux bandes à relief central ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E06061', 'entrance_id': '106061', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+09', 'plan_x': '2005.210000000', 'plan_z': '2704.840000000', 'game_x': '4839.209960938', 'game_y': '0.732639968', 'game_z': '2486.840087891', 'angle_rad': '-2.829004196', 'sx': '0.992777800', 'sy': '1.151956916', 'sz': '1.048275842', 'threshold_x': '4840.860488281', 'threshold_z': '2481.733004761', 'outward_x': '0.307522686', 'outward_z': '-0.951540749', 'shell_width': '16.519822589', 'shell_depth': '10.734344621', 'ground_storey_height': '4.136677285', 'upper_storey_height': '3.582586008', 'storeys': '3', 'door_width': '2.243677828', 'door_height': '3.158665863', 'door_local_x': '0.000000000', 'door_local_z': '5.367172310', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=113
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
