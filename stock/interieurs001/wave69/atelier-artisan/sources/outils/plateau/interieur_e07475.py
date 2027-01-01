"""E07475 — Maison-atelier de cahiers à couverture nervurée et insigne carré ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E07475', 'entrance_id': '107475', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-491.930000000', 'plan_z': '2943.260000000', 'game_x': '2342.070068359', 'game_y': '0.439999998', 'game_z': '2725.260009766', 'angle_rad': '0.384670556', 'sx': '0.837222214', 'sy': '1.112705588', 'sz': '1.078448277', 'threshold_x': '2339.998046265', 'threshold_z': '2730.378153992', 'outward_x': '-0.375253789', 'outward_z': '0.926922108', 'shell_width': '13.931377637', 'shell_depth': '11.043310352', 'ground_storey_height': '3.995725768', 'upper_storey_height': '3.460514380', 'storeys': '3', 'door_width': '1.892122203', 'door_height': '3.051038723', 'door_local_x': '0.000000000', 'door_local_z': '5.521655176', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=138
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
