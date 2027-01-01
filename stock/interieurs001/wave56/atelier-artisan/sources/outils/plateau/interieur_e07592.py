"""E07592 — Maison-atelier de petits cadres de plantes à barre supérieure ondulée ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E07592', 'entrance_id': '107592', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+10', 'plan_x': '-364.330000000', 'plan_z': '2965.340000000', 'game_x': '2469.669921875', 'game_y': '0.410640001', 'game_z': '2747.340087891', 'angle_rad': '0.383797877', 'sx': '1.306111155', 'sy': '1.061762452', 'sz': '1.223275902', 'threshold_x': '2467.324709778', 'threshold_z': '2753.147609863', 'outward_x': '-0.374444740', 'outward_z': '0.927249231', 'shell_width': '21.733689626', 'shell_depth': '12.526345236', 'ground_storey_height': '4.065488429', 'upper_storey_height': '3.302081226', 'storeys': '2', 'door_width': '2.951811211', 'door_height': '2.911352644', 'door_local_x': '0.000000000', 'door_local_z': '6.263172618', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=213
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
