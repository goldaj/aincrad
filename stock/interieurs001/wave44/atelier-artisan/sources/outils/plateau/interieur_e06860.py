"""E06860 — Maison-atelier de préparation des plis à rabats en miroir ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E06860', 'entrance_id': '106860', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '912.920000000', 'plan_z': '2837.420000000', 'game_x': '3746.919921875', 'game_y': '0.569999993', 'game_z': '2619.419921875', 'angle_rad': '-0.559378021', 'sx': '0.744444445', 'sy': '1.007316351', 'sz': '0.913793117', 'threshold_x': '3749.402674561', 'threshold_z': '2623.385452271', 'outward_x': '0.530659120', 'outward_z': '0.847585334', 'shell_width': '12.387555566', 'shell_depth': '9.357241520', 'ground_storey_height': '3.857014308', 'upper_storey_height': '3.132753851', 'storeys': '2', 'door_width': '1.682444446', 'door_height': '2.762061434', 'door_local_x': '0.000000000', 'door_local_z': '4.678620760', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=213
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
