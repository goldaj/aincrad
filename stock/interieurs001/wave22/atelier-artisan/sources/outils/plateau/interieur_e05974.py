"""E05974 — Maison-atelier de finition de petites coupes à pied ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E05974', 'entrance_id': '105974', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+09', 'plan_x': '2210.320000000', 'plan_z': '2691.170000000', 'game_x': '5044.319824219', 'game_y': '0.757319987', 'game_z': '2473.169921875', 'angle_rad': '0.228463603', 'sx': '1.210555587', 'sy': '1.058551669', 'sz': '0.988793120', 'threshold_x': '5043.173235245', 'threshold_z': '2478.100993042', 'outward_x': '-0.226481317', 'outward_z': '0.974015510', 'shell_width': '20.143644972', 'shell_depth': '10.125241554', 'ground_storey_height': '3.955807588', 'upper_storey_height': '3.292095691', 'storeys': '3', 'door_width': '2.735855627', 'door_height': '2.902548677', 'door_local_x': '0.000000000', 'door_local_z': '5.062620777', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=112
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
