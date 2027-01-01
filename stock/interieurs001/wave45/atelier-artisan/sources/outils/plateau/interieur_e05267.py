"""E05267 — Maison-atelier de fabrication des petites boîtes à compartiment rond ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E05267', 'entrance_id': '105267', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-519.740000000', 'plan_z': '2576.420000000', 'game_x': '2314.260009766', 'game_y': '0.896319985', 'game_z': '2358.419921875', 'angle_rad': '-2.516241187', 'sx': '1.028333360', 'sy': '1.069824100', 'sz': '1.175000034', 'threshold_x': '2317.781669617', 'threshold_z': '2353.542405090', 'outward_x': '0.585382263', 'outward_z': '-0.810757427', 'shell_width': '17.111467112', 'shell_depth': '12.032000348', 'ground_storey_height': '4.096356477', 'upper_storey_height': '3.327152950', 'storeys': '2', 'door_width': '2.324033394', 'door_height': '2.933457681', 'door_local_x': '0.000000000', 'door_local_z': '6.016000174', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=40
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
