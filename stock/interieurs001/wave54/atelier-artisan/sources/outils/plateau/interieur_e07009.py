"""E07009 — Maison-atelier de cahiers à trois bandes de reliure ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07009', 'entrance_id': '107009', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1800.920000000', 'plan_z': '2864.790000000', 'game_x': '1033.079956055', 'game_y': '0.539999962', 'game_z': '2646.790039062', 'angle_rad': '0.620464567', 'sx': '1.106111100', 'sy': '1.071427345', 'sz': '1.243103485', 'threshold_x': '1029.379441528', 'threshold_z': '2651.968404541', 'outward_x': '-0.581413199', 'outward_z': '0.813608439', 'shell_width': '18.405688700', 'shell_depth': '12.729379685', 'ground_storey_height': '4.102495305', 'upper_storey_height': '3.332139044', 'storeys': '2', 'door_width': '2.499811085', 'door_height': '2.937853781', 'door_local_x': '0.000000000', 'door_local_z': '6.364689842', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=157
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
