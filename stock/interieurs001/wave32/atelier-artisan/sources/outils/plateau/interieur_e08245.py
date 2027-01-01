"""E08245 — Maison-atelier de présentation des petits bols de noix et graines ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E08245', 'entrance_id': '108245', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1815.720000000', 'plan_z': '3086.860000000', 'game_x': '1018.280029297', 'game_y': '0.259999990', 'game_z': '2868.860107422', 'angle_rad': '-2.509259866', 'sx': '1.089444441', 'sy': '1.044947505', 'sz': '1.032758629', 'threshold_x': '1021.405222778', 'threshold_z': '2864.594759521', 'outward_x': '0.591028110', 'outward_z': '-0.806650961', 'shell_width': '18.128355490', 'shell_depth': '10.575448361', 'ground_storey_height': '4.001103997', 'upper_storey_height': '3.249786741', 'storeys': '2', 'door_width': '2.462144436', 'door_height': '2.865246059', 'door_local_x': '0.000000000', 'door_local_z': '5.287724180', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=220
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
