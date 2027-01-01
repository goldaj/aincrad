"""E08094 — Maison-atelier de présentation des petits bols de baies et copeaux ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E08094', 'entrance_id': '108094', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+11', 'plan_x': '935.550000000', 'plan_z': '3060.980000000', 'game_x': '3769.550048828', 'game_y': '0.299999982', 'game_z': '2842.979980469', 'angle_rad': '-0.141371671', 'sx': '1.240555543', 'sy': '0.977788091', 'sz': '1.212068937', 'threshold_x': '3770.424452744', 'threshold_z': '2849.123862305', 'outward_x': '0.140901234', 'outward_z': '0.990023657', 'shell_width': '20.642844229', 'shell_depth': '12.411585913', 'ground_storey_height': '3.941463794', 'upper_storey_height': '3.040920962', 'storeys': '2', 'door_width': '2.803655526', 'door_height': '2.681094945', 'door_local_x': '0.000000000', 'door_local_z': '6.205792957', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
