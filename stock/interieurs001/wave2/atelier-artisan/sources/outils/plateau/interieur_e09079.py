"""E09079 — Ébénisterie des poignées ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E09079', 'entrance_id': '109079', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+11', 'plan_x': '-2260.240000000', 'plan_z': '3219.110000000', 'game_x': '573.760009766', 'game_y': '0.099999994', 'game_z': '3001.110107422', 'angle_rad': '-2.824466324', 'sx': '0.802777792', 'sy': '1.070044279', 'sz': '0.869827592', 'threshold_x': '575.148783264', 'threshold_z': '2996.878662720', 'outward_x': '0.311837475', 'outward_z': '-0.950135458', 'shell_width': '13.358222461', 'shell_depth': '8.907034545', 'ground_storey_height': '3.998755471', 'upper_storey_height': '3.327837708', 'storeys': '3', 'door_width': '1.814277810', 'door_height': '2.934061413', 'door_local_x': '0.000000000', 'door_local_z': '4.453517273', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=333
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
