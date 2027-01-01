"""E07674 — Maison-atelier de préparation de petits cartons à joli sceau ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E07674', 'entrance_id': '107674', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1854.210000000', 'plan_z': '2979.880000000', 'game_x': '4688.209960938', 'game_y': '0.399999976', 'game_z': '2761.879882812', 'angle_rad': '0.390604685', 'sx': '1.255555530', 'sy': '1.001970172', 'sz': '1.210344834', 'threshold_x': '4685.850480957', 'threshold_z': '2767.610086670', 'outward_x': '-0.380747624', 'outward_z': '0.924678997', 'shell_width': '20.892444016', 'shell_depth': '12.393931100', 'ground_storey_height': '4.038941763', 'upper_storey_height': '3.116127235', 'storeys': '2', 'door_width': '2.837555497', 'door_height': '2.747402211', 'door_local_x': '0.000000000', 'door_local_z': '6.196965550', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=154
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
