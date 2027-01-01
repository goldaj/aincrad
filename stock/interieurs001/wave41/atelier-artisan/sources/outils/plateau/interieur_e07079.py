"""E07079 — Maison-atelier de montage des petites tablettes à carte pliée ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E07079', 'entrance_id': '107079', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1785.010000000', 'plan_z': '2876.570000000', 'game_x': '1048.989990234', 'game_y': '0.519999981', 'game_z': '2658.570068359', 'angle_rad': '0.590968474', 'sx': '0.721111135', 'sy': '1.054937720', 'sz': '1.181034473', 'threshold_x': '1045.620867920', 'threshold_z': '2663.591419983', 'outward_x': '-0.557165506', 'outward_z': '0.830401468', 'shell_width': '11.999289294', 'shell_depth': '12.093793003', 'ground_storey_height': '4.039356531', 'upper_storey_height': '3.280856310', 'storeys': '2', 'door_width': '1.629711166', 'door_height': '2.892639229', 'door_local_x': '0.000000000', 'door_local_z': '6.046896501', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=249
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
