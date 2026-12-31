"""E07051 — Atelier des serviettes à fleurs ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E07051', 'entrance_id': '107051', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+10', 'plan_x': '-722.740000000', 'plan_z': '2870.470000000', 'game_x': '2111.260009766', 'game_y': '0.529999971', 'game_z': '2652.469970703', 'angle_rad': '0.374198586', 'sx': '1.222777785', 'sy': '0.956440032', 'sz': '0.838793081', 'threshold_x': '2109.690211334', 'threshold_z': '2656.467407227', 'outward_x': '-0.365526690', 'outward_z': '0.930800859', 'shell_width': '20.347022347', 'shell_depth': '8.589241148', 'ground_storey_height': '3.855409767', 'upper_storey_height': '2.974528498', 'storeys': '2', 'door_width': '2.763477795', 'door_height': '2.622558566', 'door_local_x': '0.000000000', 'door_local_z': '4.294620574', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=177
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
