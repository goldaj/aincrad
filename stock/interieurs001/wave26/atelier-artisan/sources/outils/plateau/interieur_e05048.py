"""E05048 — Maison-atelier d’ssemblage des petits présentoirs à échelon ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E05048', 'entrance_id': '105048', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '638.680000000', 'plan_z': '2541.500000000', 'game_x': '3472.679931641', 'game_y': '0.939999998', 'game_z': '2323.500000000', 'angle_rad': '-2.433163501', 'sx': '1.192777771', 'sy': '1.076248527', 'sz': '1.034482741', 'threshold_x': '3476.126088867', 'threshold_z': '2319.477878723', 'outward_x': '0.650641696', 'outward_z': '-0.759384872', 'shell_width': '19.847822117', 'shell_depth': '10.593103265', 'ground_storey_height': '4.021940744', 'upper_storey_height': '3.347132918', 'storeys': '3', 'door_width': '2.695677763', 'door_height': '2.951073460', 'door_local_x': '0.000000000', 'door_local_z': '5.296551633', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=4
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
