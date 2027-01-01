"""E08213 — Maison-atelier de préparation des galettes à cœur décoré ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E08213', 'entrance_id': '108213', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+11', 'plan_x': '1764.800000000', 'plan_z': '3081.680000000', 'game_x': '4598.799804688', 'game_y': '0.269999981', 'game_z': '2863.679931641', 'angle_rad': '0.482932626', 'sx': '1.229444412', 'sy': '1.082127929', 'sz': '1.116379310', 'threshold_x': '4596.145481873', 'threshold_z': '2868.742109985', 'outward_x': '-0.464378410', 'outward_z': '0.885636885', 'shell_width': '20.457955009', 'shell_depth': '11.431724139', 'ground_storey_height': '3.885921392', 'upper_storey_height': '3.365417858', 'storeys': '3', 'door_width': '2.778544370', 'door_height': '2.967194781', 'door_local_x': '0.000000000', 'door_local_z': '5.715862070', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
