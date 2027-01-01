"""E05358 — Maison-atelier de poignées tournées à base évasée et bouton ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E05358', 'entrance_id': '105358', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1578.710000000', 'plan_z': '2590.840000000', 'game_x': '4412.709960938', 'game_y': '0.879999995', 'game_z': '2372.840087891', 'angle_rad': '-2.877000749', 'sx': '1.424444462', 'sy': '1.056182027', 'sz': '1.234482743', 'threshold_x': '4414.362882538', 'threshold_z': '2366.739495850', 'outward_x': '0.261515397', 'outward_z': '-0.965199304', 'shell_width': '23.702755843', 'shell_depth': '12.641103285', 'ground_storey_height': '3.792749658', 'upper_storey_height': '3.284726104', 'storeys': '3', 'door_width': '3.219244484', 'door_height': '2.896051118', 'door_local_x': '0.000000000', 'door_local_z': '6.320551643', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=45
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
