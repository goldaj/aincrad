"""E06315 — Maison-atelier de couture des pochettes à double rabat ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E06315', 'entrance_id': '106315', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+09', 'plan_x': '-2005.750000000', 'plan_z': '2746.680000000', 'game_x': '828.250000000', 'game_y': '0.680000007', 'game_z': '2528.679931641', 'angle_rad': '2.974913714', 'sx': '1.311111169', 'sy': '0.952694714', 'sz': '0.976724162', 'threshold_x': '827.420321503', 'threshold_z': '2523.748409424', 'outward_x': '-0.165908236', 'outward_z': '-0.986141195', 'shell_width': '21.816889857', 'shell_depth': '10.001655420', 'ground_storey_height': '3.560220146', 'upper_storey_height': '2.962880561', 'storeys': '3', 'door_width': '2.963111243', 'door_height': '2.612288906', 'door_local_x': '0.000000000', 'door_local_z': '5.000827710', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=109
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
