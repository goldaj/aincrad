"""E08554 — Maison-atelier de petits gâteaux à deux fruits et anneau ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E08554', 'entrance_id': '108554', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1193.590000000', 'plan_z': '3139.280000000', 'game_x': '1640.410034180', 'game_y': '0.199999988', 'game_z': '2921.280029297', 'angle_rad': '3.055547920', 'sx': '0.802222231', 'sy': '0.966359556', 'sz': '1.068103401', 'threshold_x': '1639.940062675', 'threshold_z': '2915.831571655', 'outward_x': '-0.085938598', 'outward_z': '-0.996300435', 'shell_width': '13.348977922', 'shell_depth': '10.937378824', 'ground_storey_height': '3.611285660', 'upper_storey_height': '3.005378218', 'storeys': '3', 'door_width': '1.813022242', 'door_height': '2.649757902', 'door_local_x': '0.000000000', 'door_local_z': '5.468689412', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=227
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
