"""E08186 — Atelier des bols de fruits confits ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E08186', 'entrance_id': '108186', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '2000.290000000', 'plan_z': '3076.980000000', 'game_x': '4834.290039062', 'game_y': '0.274079978', 'game_z': '2858.979980469', 'angle_rad': '0.414166646', 'sx': '1.313888852', 'sy': '0.971271455', 'sz': '0.831896576', 'threshold_x': '4832.575976868', 'threshold_z': '2862.879174805', 'outward_x': '-0.402427174', 'outward_z': '0.915452003', 'shell_width': '21.863110503', 'shell_depth': '8.518620939', 'ground_storey_height': '3.915195236', 'upper_storey_height': '3.020654226', 'storeys': '2', 'door_width': '2.969388806', 'door_height': '2.663226330', 'door_local_x': '0.000000000', 'door_local_z': '4.259310470', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
