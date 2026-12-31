"""E09869 — Pichets à becs étroits ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E09869', 'entrance_id': '109869', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+12', 'plan_x': '-2405.280000000', 'plan_z': '3333.820000000', 'game_x': '428.720001221', 'game_y': '-0.043279998', 'game_z': '3115.820068359', 'angle_rad': '-2.789036161', 'sx': '1.211666700', 'sy': '0.981952310', 'sz': '0.846551719', 'threshold_x': '430.216642609', 'threshold_z': '3111.752315979', 'outward_x': '0.345298183', 'outward_z': '-0.938493029', 'shell_width': '20.162133889', 'shell_depth': '8.668689606', 'ground_storey_height': '3.526190744', 'upper_storey_height': '3.053871683', 'storeys': '3', 'door_width': '2.738366742', 'door_height': '2.692513233', 'door_local_x': '0.000000000', 'door_local_z': '4.334344803', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=391
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
