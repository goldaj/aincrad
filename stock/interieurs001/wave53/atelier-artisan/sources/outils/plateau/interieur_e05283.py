"""E05283 — Maison-atelier de maquettes de chaises à dossier rond ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E05283', 'entrance_id': '105283', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+11_+09', 'plan_x': '229.790000000', 'plan_z': '2578.350000000', 'game_x': '3063.790039062', 'game_y': '0.889999986', 'game_z': '2360.350097656', 'angle_rad': '0.348716801', 'sx': '0.749444424', 'sy': '1.054457068', 'sz': '1.072413824', 'threshold_x': '3061.913890228', 'threshold_z': '2365.510378418', 'outward_x': '-0.341692123', 'outward_z': '0.939811945', 'shell_width': '12.470755214', 'shell_depth': '10.981517561', 'ground_storey_height': '3.786555333', 'upper_storey_height': '3.279361483', 'storeys': '3', 'door_width': '1.693744398', 'door_height': '2.891321282', 'door_local_x': '0.000000000', 'door_local_z': '5.490758781', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=45
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
