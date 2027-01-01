"""E07455 — Maison-atelier de fabrication des petites jardinières à deux séparations ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E07455', 'entrance_id': '107455', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2386.810000000', 'plan_z': '2939.910000000', 'game_x': '447.190002441', 'game_y': '0.449999988', 'game_z': '2721.909912109', 'angle_rad': '-2.898642815', 'sx': '0.849444418', 'sy': '1.015758395', 'sz': '0.827586224', 'threshold_x': '448.209342346', 'threshold_z': '2717.797107544', 'outward_x': '0.240566878', 'outward_z': '-0.970632566', 'shell_width': '14.134755120', 'shell_depth': '8.474482931', 'ground_storey_height': '3.647588397', 'upper_storey_height': '3.159008609', 'storeys': '3', 'door_width': '1.919744385', 'door_height': '2.785209520', 'door_local_x': '0.000000000', 'door_local_z': '4.237241465', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=270
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
