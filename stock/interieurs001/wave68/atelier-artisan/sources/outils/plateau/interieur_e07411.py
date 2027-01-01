"""E07411 — Maison-atelier de porte-registres à pied circulaire et deux brides ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E07411', 'entrance_id': '107411', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+10', 'plan_x': '2475.570000000', 'plan_z': '2934.420000000', 'game_x': '5309.569824219', 'game_y': '0.454319984', 'game_z': '2716.419921875', 'angle_rad': '0.141895260', 'sx': '0.710000029', 'sy': '1.018310428', 'sz': '0.963793113', 'threshold_x': '5308.871972198', 'threshold_z': '2721.304948425', 'outward_x': '-0.141419580', 'outward_z': '0.989949747', 'shell_width': '11.814400475', 'shell_depth': '9.869241478', 'ground_storey_height': '3.656752746', 'upper_storey_height': '3.166945430', 'storeys': '3', 'door_width': '1.604600064', 'door_height': '2.792207193', 'door_local_x': '0.000000000', 'door_local_z': '4.934620739', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=193
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
