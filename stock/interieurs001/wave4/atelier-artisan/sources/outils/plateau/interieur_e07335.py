"""E07335 — Boîtes à casse-têtes en bois ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E07335', 'entrance_id': '107335', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+10', 'plan_x': '-549.090000000', 'plan_z': '2920.790000000', 'game_x': '2284.909912109', 'game_y': '0.469999999', 'game_z': '2702.790039062', 'angle_rad': '0.418529962', 'sx': '0.989444445', 'sy': '1.020602942', 'sz': '0.909482763', 'threshold_x': '2283.017406921', 'threshold_z': '2707.044671631', 'outward_x': '-0.406417737', 'outward_z': '0.913687377', 'shell_width': '16.464355565', 'shell_depth': '9.313103495', 'ground_storey_height': '4.114050457', 'upper_storey_height': '3.174075148', 'storeys': '2', 'door_width': '2.236144446', 'door_height': '2.798493266', 'door_local_x': '0.000000000', 'door_local_z': '4.656551748', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=280
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
