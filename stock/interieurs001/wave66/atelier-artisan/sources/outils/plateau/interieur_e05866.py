"""E05866 — Maison-atelier de manches tournés à collerette et grain central ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E05866', 'entrance_id': '105866', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1621.940000000', 'plan_z': '2673.180000000', 'game_x': '1212.060058594', 'game_y': '0.779279947', 'game_z': '2455.179931641', 'angle_rad': '0.691848493', 'sx': '1.016666677', 'sy': '0.986815691', 'sz': '1.202586179', 'threshold_x': '1208.131974182', 'threshold_z': '2459.921426392', 'outward_x': '-0.637961737', 'outward_z': '0.770068063', 'shell_width': '16.917333501', 'shell_depth': '12.314482469', 'ground_storey_height': '3.687730237', 'upper_storey_height': '3.068996799', 'storeys': '3', 'door_width': '2.297666689', 'door_height': '2.705848625', 'door_local_x': '0.000000000', 'door_local_z': '6.157241234', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=68
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
