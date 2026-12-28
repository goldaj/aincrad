"""Prépare les WAV d'ambiance à partir des six prises de travail du plateau.

Les prises et leurs états de continuation restent dans l'atelier privé. Le jeu
ne dépend que des WAV montés, suivis par Git. Exécuter sur un répertoire neuf.
"""
from argparse import ArgumentParser
from pathlib import Path
import wave

import numpy as np


FREQUENCE = 48_000


def lire(chemin):
    with wave.open(str(chemin), "rb") as wav:
        if wav.getframerate() != FREQUENCE or wav.getsampwidth() != 2:
            raise ValueError(f"{chemin.name} attend un PCM 16 bits à 48 kHz")
        y = np.frombuffer(wav.readframes(wav.getnframes()), "<i2")
        return y.reshape(-1, wav.getnchannels()).astype(np.float64) / 32768


def enregistrer(chemin, y, db):
    y -= y.mean(axis=0)
    # Compression progressive de quelques transitoires très brefs du clapot.
    # Les niveaux de travail sont ceux du bassin et des semelles du village.
    gain = 10 ** (db / 20) / np.mean(y*y) ** .5
    for _ in range(5):
        x = .813 * np.tanh(gain * y / .813)
        gain *= 10 ** (db / 20) / np.mean(x*x) ** .5
    with wave.open(str(chemin), "wb") as wav:
        wav.setparams((x.shape[1], 2, FREQUENCE, len(x), 'NONE', 'not compressed'))
        wav.writeframes(np.rint(x * 32767).astype('<i2').tobytes())


def eau_continue(x):
    """Réduire les événements ponctuels en arrière-plan de la prise d'eau."""
    n = 4096
    fenetre = np.hanning(n)
    blocs = np.lib.stride_tricks.sliding_window_view(x[:, 0], n)[::n//4]
    spectre = np.fft.rfft(blocs * fenetre, axis=1)
    reference = np.median(np.abs(spectre), axis=0)
    # Compression par bande, phase de la prise intacte. La modulation lente
    # de l'écume et les hautes fréquences restent celles de l'enregistrement.
    amplitude = np.abs(spectre)
    borne = np.maximum(1e-10, reference * 1.65)
    facteur = np.minimum(1, borne / np.maximum(1e-10, amplitude))
    rampe = np.clip((np.fft.rfftfreq(n, 1/FREQUENCE)-4200)/1800, 0, 1)
    spectre *= facteur + rampe * (1-facteur)
    sortie = np.zeros(len(x))
    for j, bloc in enumerate(np.fft.irfft(spectre, axis=1)):
        i = j * (n//4)
        sortie[i:i+n] += bloc * fenetre / 1.5
    return sortie[n:-n, None]


def boucle(x, duree):
    n = round(duree * FREQUENCE)
    if 2*n >= len(x):
        raise ValueError("Prise trop courte pour le fondu")
    angle = np.linspace(0, .5 * np.pi, n)[:, None]
    jonction = x[-n:] * np.cos(angle) + x[:n] * np.sin(angle)
    return np.concatenate([jonction, x[n:-n]])


def fabriquer(prises, dossier):
    dossier.mkdir(parents=True, exist_ok=False)
    for nom, duree, db in [('cascade', 1.24, -23.8), ('clapot', 1.98, -25.5),
                            ('feuilles', 2.61, -26.4)]:
        x = lire(prises / (nom + '.wav'))
        if nom != 'feuilles':
            x = x.mean(axis=1, keepdims=True)
        if nom == "cascade":
            x = eau_continue(x)
        enregistrer(dossier / (nom + '.wav'), boucle(x, duree), db)
    planches = lire(prises / "bois.wav").mean(axis=1, keepdims=True)
    for i, t in enumerate([1.088, 2.085, 4.029]):
        j = round(t * FREQUENCE)
        semelle = planches[j:j+round(.448 * FREQUENCE)].copy()
        semelle[:384, 0] *= np.linspace(0, 1, 384)
        semelle[-4800:, 0] *= np.linspace(1, 0, 4800)
        enregistrer(dossier / f"bois{i}.wav", semelle, -23.5)

    # Le bois de la meule fait un tour pendant celui des ailes. Le fondu
    # tombe entre deux chocs de chevilles. La vitesse normale est 0,486 rad/s.
    axe = lire(prises / "meule.wav").mean(axis=1, keepdims=True)
    tour = 2*np.pi / .486
    roue = boucle(axe, len(axe)/FREQUENCE - tour)
    enregistrer(dossier / "meule.wav", roue, -29.8)
    # La sonnerie horaire comporte une seule attaque. Préserver son déclin,
    # beaucoup plus long que le bruit du marteau, sans comprimer le bronze.
    note = lire(prises / "cloche.wav").mean(axis=1, keepdims=True)
    note = note[round(.103*FREQUENCE):round(7.548*FREQUENCE)].copy()
    note -= note.mean()
    note[:960] *= np.linspace(0,1,960)[:,None]
    note[-48000:] *= np.linspace(1,0,48000)[:,None]
    note *= 10**(-4.5 / 20) / np.max(np.abs(note))
    with wave.open(str(dossier / "cloche.wav"), "wb") as wav:
        wav.setparams((1,2,FREQUENCE,len(note),'NONE','not compressed'))
        wav.writeframes(np.rint(note * 32767).astype('<i2').tobytes())


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('prises', type=Path)
    cli.add_argument('sortie', type=Path)
    args = cli.parse_args()
    fabriquer(args.prises, args.sortie)
