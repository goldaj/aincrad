"""E07221 — Maison-atelier de bobines à double bague et deux brins ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E07221', 'entrance_id': '107221', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '790.440000000', 'plan_z': '2901.270000000', 'game_x': '3624.439941406', 'game_y': '0.496919990', 'game_z': '2683.270019531', 'angle_rad': '2.646093652', 'sx': '1.339444413', 'sy': '1.011958838', 'sz': '0.873275843', 'threshold_x': '3622.314029999', 'threshold_z': '2679.336588135', 'outward_x': '-0.475470698', 'outward_z': '-0.879731559', 'shell_width': '22.288355033', 'shell_depth': '8.942344628', 'ground_storey_height': '3.633944185', 'upper_storey_height': '3.147191985', 'storeys': '3', 'door_width': '3.027144373', 'door_height': '2.774791132', 'door_local_x': '0.000000000', 'door_local_z': '4.471172314', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=164
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
