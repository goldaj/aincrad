"""E08529 — Maison-atelier de montage des sacoches à double poche ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E08529', 'entrance_id': '108529', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '1960.950000000', 'plan_z': '3135.890000000', 'game_x': '4794.950195312', 'game_y': '0.199999988', 'game_z': '2917.889892578', 'angle_rad': '-2.666863099', 'sx': '1.095555556', 'sy': '1.169522882', 'sz': '1.266379287', 'threshold_x': '4797.913955078', 'threshold_z': '2912.123039551', 'outward_x': '0.457097925', 'outward_z': '-0.889416374', 'shell_width': '18.230044451', 'shell_depth': '12.967723900', 'ground_storey_height': '4.199756667', 'upper_storey_height': '3.637216161', 'storeys': '3', 'door_width': '2.475955556', 'door_height': '3.206831741', 'door_local_x': '0.000000000', 'door_local_z': '6.483861950', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=332
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
