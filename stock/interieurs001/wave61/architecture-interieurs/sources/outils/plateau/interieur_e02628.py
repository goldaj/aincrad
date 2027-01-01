"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02628'
SCENE='E02628'
ROW={'origin': 'E02628', 'entrance_id': '102628', 'model': 'Cite5', 'sx': '1.101666686', 'sy': '1.093028426', 'sz': '1.052586211', 'shell_width': '18.331733650', 'shell_depth': '10.778482801', 'ground_storey_height': '4.084647229', 'upper_storey_height': '3.399318405', 'storeys': '3', 'door_width': '2.489766710', 'door_height': '2.997083945', 'door_local_x': '0.000000000', 'threshold_x': '1388.430897522', 'threshold_z': '1867.925581055', 'outward_x': '0.616211473', 'outward_z': '-0.787580739'}
PROFILE=['Atelier des mesures de consoles de salle de repas', 'Atelier des mesures de consoles de salle de repas', 'occupants partagent formes et lettres', 'atelier_des_mesures_de_consoles_de_salle_de_repas', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:measure:breadboard']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
