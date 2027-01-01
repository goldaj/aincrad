"""E07842 — Maison-atelier de porte-cartes à tablette en gradin ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E07842', 'entrance_id': '107842', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-992.680000000', 'plan_z': '3013.850000000', 'game_x': '1841.319946289', 'game_y': '0.356599987', 'game_z': '2795.850097656', 'angle_rad': '-0.057944932', 'sx': '0.985555536', 'sy': '1.052700520', 'sz': '0.897413804', 'threshold_x': '1841.586040287', 'threshold_z': '2800.437144775', 'outward_x': '0.057912511', 'outward_z': '0.998321662', 'shell_width': '16.399644124', 'shell_depth': '9.189517352', 'ground_storey_height': '3.780247566', 'upper_storey_height': '3.273898616', 'storeys': '3', 'door_width': '2.227355512', 'door_height': '2.886504825', 'door_local_x': '0.000000000', 'door_local_z': '4.594758676', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
