"""E07004 — Boîtes à couture ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E07004', 'entrance_id': '107004', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1129.320000000', 'plan_z': '2863.460000000', 'game_x': '1704.680053711', 'game_y': '0.539999962', 'game_z': '2645.459960938', 'angle_rad': '2.785720024', 'sx': '0.902777783', 'sy': '1.035469413', 'sz': '1.037068938', 'threshold_x': '1702.830076904', 'threshold_z': '2640.482864685', 'outward_x': '-0.348408451', 'outward_z': '-0.937342814', 'shell_width': '15.022222313', 'shell_depth': '10.619585922', 'ground_storey_height': '4.173977203', 'upper_storey_height': '3.220309874', 'storeys': '2', 'door_width': '2.040277790', 'door_height': '2.839257130', 'door_local_x': '0.000000000', 'door_local_z': '5.309792961', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
