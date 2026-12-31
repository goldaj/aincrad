"""E06286 — Laine peignée du Levant ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E06286', 'entrance_id': '106286', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1510.990000000', 'plan_z': '2742.290000000', 'game_x': '1323.010009766', 'game_y': '0.689999998', 'game_z': '2524.290039062', 'angle_rad': '0.331961610', 'sx': '0.887222224', 'sy': '0.996535063', 'sz': '0.968103435', 'threshold_x': '1321.394633636', 'threshold_z': '2528.976117554', 'outward_x': '-0.325898170', 'outward_z': '0.945404878', 'shell_width': '14.763377800', 'shell_depth': '9.913379175', 'ground_storey_height': '4.017032838', 'upper_storey_height': '3.099224045', 'storeys': '2', 'door_width': '2.005122225', 'door_height': '2.732499142', 'door_local_x': '0.000000000', 'door_local_z': '4.956689587', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
