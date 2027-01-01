"""E06090 — Maison-atelier de montage des petites coupelles à pied torsadé ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06090', 'entrance_id': '106090', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+09', 'plan_x': '-405.510000000', 'plan_z': '2709.760000000', 'game_x': '2428.489990234', 'game_y': '0.729999959', 'game_z': '2491.760009766', 'angle_rad': '-2.488315925', 'sx': '1.009444428', 'sy': '1.075232148', 'sz': '1.257758597', 'threshold_x': '2432.404001160', 'threshold_z': '2486.646247559', 'outward_x': '0.607791702', 'outward_z': '-0.794096497', 'shell_width': '16.797155276', 'shell_depth': '12.879448037', 'ground_storey_height': '4.018142538', 'upper_storey_height': '3.343971981', 'storeys': '3', 'door_width': '2.281344407', 'door_height': '2.948286550', 'door_local_x': '0.000000000', 'door_local_z': '6.439724018', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=131
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
