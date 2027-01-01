"""E07516 — Maison-atelier de montage de petits arceaux de bouture ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E07516', 'entrance_id': '107516', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+10', 'plan_x': '-1240.300000000', 'plan_z': '2951.760000000', 'game_x': '1593.699951172', 'game_y': '0.429999977', 'game_z': '2733.760009766', 'angle_rad': '2.695835566', 'sx': '1.227222239', 'sy': '0.975648761', 'sz': '0.841379291', 'threshold_x': '1591.842654724', 'threshold_z': '2729.873092651', 'outward_x': '-0.431141112', 'outward_z': '-0.902284512', 'shell_width': '20.420978056', 'shell_depth': '8.615723939', 'ground_storey_height': '3.932840155', 'upper_storey_height': '3.034267646', 'storeys': '2', 'door_width': '2.773522260', 'door_height': '2.675228902', 'door_local_x': '0.000000000', 'door_local_z': '4.307861969', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
