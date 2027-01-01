"""E08741 — Maison-atelier de pochettes à double pli transversal ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E08741', 'entrance_id': '108741', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '1984.250000000', 'plan_z': '3168.320000000', 'game_x': '4818.250000000', 'game_y': '0.159999996', 'game_z': '2950.320068359', 'angle_rad': '-2.679953087', 'sx': '0.726666674', 'sy': '1.067772627', 'sz': '0.956034510', 'threshold_x': '4820.430268555', 'threshold_z': '2945.937552795', 'outward_x': '0.445416647', 'outward_z': '-0.895323411', 'shell_width': '12.091733452', 'shell_depth': '9.789793387', 'ground_storey_height': '3.990266307', 'upper_storey_height': '3.320772870', 'storeys': '3', 'door_width': '1.642266683', 'door_height': '2.927832543', 'door_local_x': '0.000000000', 'door_local_z': '4.894896693', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
