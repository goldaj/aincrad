"""E05123 — Maison-atelier de montage de petits sièges à dosseret ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E05123', 'entrance_id': '105123', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-716.680000000', 'plan_z': '2553.540000000', 'game_x': '2117.320068359', 'game_y': '0.927839994', 'game_z': '2335.540039062', 'angle_rad': '0.416610079', 'sx': '1.372777798', 'sy': '1.073471308', 'sz': '0.879310342', 'threshold_x': '2115.498248444', 'threshold_z': '2339.657027893', 'outward_x': '-0.404662817', 'outward_z': '0.914465967', 'shell_width': '22.843022562', 'shell_depth': '9.004137901', 'ground_storey_height': '4.011562277', 'upper_storey_height': '3.338495767', 'storeys': '3', 'door_width': '3.102477824', 'door_height': '2.943458326', 'door_local_x': '0.000000000', 'door_local_z': '4.502068951', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
