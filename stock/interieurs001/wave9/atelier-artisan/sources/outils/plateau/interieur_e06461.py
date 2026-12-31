"""E06461 — Atelier des gobelets cannelés ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E06461', 'entrance_id': '106461', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '889.360000000', 'plan_z': '2770.980000000', 'game_x': '3723.360107422', 'game_y': '0.658079982', 'game_z': '2552.979980469', 'angle_rad': '-0.471064380', 'sx': '1.013888891', 'sy': '0.942589641', 'sz': '0.957758619', 'threshold_x': '3725.585588989', 'threshold_z': '2557.349619141', 'outward_x': '0.453834996', 'outward_z': '0.891085740', 'shell_width': '16.871111153', 'shell_depth': '9.807448257', 'ground_storey_height': '3.799578841', 'upper_storey_height': '2.931453782', 'storeys': '2', 'door_width': '2.291388895', 'door_height': '2.584580795', 'door_local_x': '0.000000000', 'door_local_z': '4.903724129', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=125
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
