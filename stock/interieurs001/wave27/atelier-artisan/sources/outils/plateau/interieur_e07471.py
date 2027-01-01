"""E07471 — Maison-atelier de préparation des pots à pousses de trois hauteurs ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E07471', 'entrance_id': '107471', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1304.210000000', 'plan_z': '2942.790000000', 'game_x': '4138.209960938', 'game_y': '0.440840006', 'game_z': '2724.790039062', 'angle_rad': '2.940181667', 'sx': '0.990555563', 'sy': '0.972094417', 'sz': '0.875000022', 'threshold_x': '4137.313727951', 'threshold_z': '2720.400600891', 'outward_x': '-0.200051994', 'outward_z': '-0.979785282', 'shell_width': '16.482844561', 'shell_depth': '8.960000229', 'ground_storey_height': '3.918512593', 'upper_storey_height': '3.023213636', 'storeys': '2', 'door_width': '2.238655571', 'door_height': '2.665482890', 'door_local_x': '0.000000000', 'door_local_z': '4.480000115', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=178
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
