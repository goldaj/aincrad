"""E08663 — Maison-atelier de montage des petits modèles de barrières à croisillon ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E08663', 'entrance_id': '108663', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+11', 'plan_x': '-1617.830000000', 'plan_z': '3156.790000000', 'game_x': '1216.170043945', 'game_y': '0.174840003', 'game_z': '2938.790039062', 'angle_rad': '0.151494571', 'sx': '1.337777831', 'sy': '1.118588567', 'sz': '0.997413801', 'threshold_x': '1215.399353561', 'threshold_z': '2943.838308105', 'outward_x': '-0.150915754', 'outward_z': '0.988546628', 'shell_width': '22.260623113', 'shell_depth': '10.213517317', 'ground_storey_height': '4.180165474', 'upper_storey_height': '3.478810443', 'storeys': '3', 'door_width': '3.023377899', 'door_height': '3.067169850', 'door_local_x': '0.000000000', 'door_local_z': '5.106758659', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=305
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
