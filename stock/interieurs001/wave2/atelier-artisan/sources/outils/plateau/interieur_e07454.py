"""E07454 — Tailleur de carreaux ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07454', 'entrance_id': '107454', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1210.860000000', 'plan_z': '2939.770000000', 'game_x': '1623.140014648', 'game_y': '0.449999988', 'game_z': '2721.770019531', 'angle_rad': '2.803173319', 'sx': '1.126666694', 'sy': '0.983563423', 'sz': '0.973275884', 'threshold_x': '1621.485618896', 'threshold_z': '2717.069489441', 'outward_x': '-0.331996497', 'outward_z': '-0.943280619', 'shell_width': '18.747733787', 'shell_depth': '9.966345054', 'ground_storey_height': '3.675576512', 'upper_storey_height': '3.058882246', 'storeys': '3', 'door_width': '2.546266728', 'door_height': '2.696930906', 'door_local_x': '0.000000000', 'door_local_z': '4.983172527', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
