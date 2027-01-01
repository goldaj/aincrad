"""E08416 — Maison-atelier de figurines de petits pingouins ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E08416', 'entrance_id': '108416', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '866.800000000', 'plan_z': '3116.430000000', 'game_x': '3700.800048828', 'game_y': '0.226279989', 'game_z': '2898.429931641', 'angle_rad': '-0.227940004', 'sx': '0.781666645', 'sy': '0.989180326', 'sz': '1.100862039', 'threshold_x': '3702.073716507', 'threshold_z': '2903.920553589', 'outward_x': '0.225971293', 'outward_z': '0.974133961', 'shell_width': '13.006932977', 'shell_depth': '11.272827282', 'ground_storey_height': '3.696566880', 'upper_storey_height': '3.076350815', 'storeys': '3', 'door_width': '1.766566618', 'door_height': '2.712332455', 'door_local_x': '0.000000000', 'door_local_z': '5.636413641', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=327
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
