"""E08190 — Maison-atelier de montage des petits casiers de boutures ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E08190', 'entrance_id': '108190', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1573.990000000', 'plan_z': '3078.100000000', 'game_x': '1260.010009766', 'game_y': '0.269999981', 'game_z': '2860.100097656', 'angle_rad': '-2.911907331', 'sx': '1.048333381', 'sy': '0.996529520', 'sz': '1.187930977', 'threshold_x': '1261.394752655', 'threshold_z': '2854.177621460', 'outward_x': '0.227671122', 'outward_z': '-0.973738086', 'shell_width': '17.444267463', 'shell_depth': '12.164413207', 'ground_storey_height': '3.815711530', 'upper_storey_height': '3.099206806', 'storeys': '2', 'door_width': '2.369233441', 'door_height': '2.732483943', 'door_local_x': '0.000000000', 'door_local_z': '6.082206603', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=229
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
