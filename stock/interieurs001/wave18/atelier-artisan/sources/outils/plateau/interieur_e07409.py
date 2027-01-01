"""E07409 — Atelier des contenants de bulbes à poser ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E07409', 'entrance_id': '107409', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2320.510000000', 'plan_z': '2933.520000000', 'game_x': '513.489990234', 'game_y': '0.457919985', 'game_z': '2715.520019531', 'angle_rad': '3.097784891', 'sx': '0.767222246', 'sy': '1.079457521', 'sz': '1.124137897', 'threshold_x': '513.237931519', 'threshold_z': '2709.769955444', 'outward_x': '-0.043793752', 'outward_z': '-0.999040593', 'shell_width': '12.766578173', 'shell_depth': '11.511172069', 'ground_storey_height': '4.133242850', 'upper_storey_height': '3.357112892', 'storeys': '2', 'door_width': '1.733922276', 'door_height': '2.959872524', 'door_local_x': '0.000000000', 'door_local_z': '5.755586034', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=224
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
