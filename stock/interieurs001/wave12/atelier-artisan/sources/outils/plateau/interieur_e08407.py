"""E08407 — Atelier des petites sacoches à ceinture ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E08407', 'entrance_id': '108407', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1958.610000000', 'plan_z': '3115.040000000', 'game_x': '4792.609863281', 'game_y': '0.229999989', 'game_z': '2897.040039062', 'angle_rad': '0.501084005', 'sx': '1.405000031', 'sy': '1.029259324', 'sz': '0.937931016', 'threshold_x': '4790.302995605', 'threshold_z': '2901.251873779', 'outward_x': '-0.480376560', 'outward_z': '0.877062347', 'shell_width': '23.379200524', 'shell_depth': '9.604413601', 'ground_storey_height': '3.696070233', 'upper_storey_height': '3.200996498', 'storeys': '3', 'door_width': '3.175300071', 'door_height': '2.822229067', 'door_local_x': '0.000000000', 'door_local_z': '4.802206801', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=318
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
