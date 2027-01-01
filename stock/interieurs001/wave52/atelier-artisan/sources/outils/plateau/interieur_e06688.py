"""E06688 — Maison-atelier de plats à pied annulaire et deux tons ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E06688', 'entrance_id': '106688', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+10', 'plan_x': '-667.370000000', 'plan_z': '2808.650000000', 'game_x': '2166.629882812', 'game_y': '0.610000014', 'game_z': '2590.649902344', 'angle_rad': '-2.723062715', 'sx': '0.931111120', 'sy': '0.949871838', 'sz': '1.150862025', 'threshold_x': '2169.024664307', 'threshold_z': '2585.266078491', 'outward_x': '0.406417716', 'outward_z': '-0.913687386', 'shell_width': '15.493689040', 'shell_depth': '11.784827140', 'ground_storey_height': '3.637059268', 'upper_storey_height': '2.954101416', 'storeys': '2', 'door_width': '2.104311132', 'door_height': '2.604548580', 'door_local_x': '0.000000000', 'door_local_z': '5.892413570', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=180
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
