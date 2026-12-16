"""Kadry z oryginalnych zrzutów. Współrzędne w pikselach od lewego górnego rogu."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "kadry"


def wytnij(nazwa, **kadry):
    with Image.open(ROOT / "LABT5" / (nazwa + ".png")) as obraz:
        for cel, (x, y, x2, y2) in kadry.items():
            if not (0 <= x < x2 <= obraz.width and 0 <= y < y2 <= obraz.height):
                raise ValueError(cel)
            obraz.crop((x, y, x2, y2)).save(OUT / (cel + ".png"))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for plik, cel in [("1_1a_2", "czas5"), ("1_1_b_2", "czas15"), ("1_1_c_2", "walsh")]:
        wytnij(plik, **{cel: (5, 85, 1334, 720)})
    wytnij("1_1_b_3", parametry=(28, 79, 506, 263))
    for plik, cel in [("1_1a", "gold5"), ("1_1_b", "gold15"), ("1_1_c_1", "widmoW"),
                      ("2_1_a_modulowny_skupiony", "skupiony"),
                      ("2_1_a_rozproszony", "rozproszony"),
                      ("2_1_b_skuipny_bez_opoznienai", "zgodny"),
                      ("2_1_b_skuipny_opoznienai", "przesuniety")]:
        with Image.open(ROOT / "LABT5" / (plik + ".png")) as img:
            wytnij(plik, **{cel: (2, 86, img.width - 3, img.height - 2)})
    wytnij("4_1_po_lewej_nadajnik1_po_prawej_ndajnik2",
           tx1=(26,123,826,550), tx2=(867,119,1667,546),
           iq1=(340,716,592,949), iq2=(1135,711,1387,944))
    wytnij("4_1_po_lewej_przed_skupieniem_po_prawej_po",
           przed=(0,110,794,605), po=(800,115,1598,585),
           suma=(449,699,698,931), iloczyn=(842,697,1128,969))
    wytnij("4_2_PO_OPOZNIENIU", delay=(0,667,410,771),
           opoznione=(832,153,1630,622))
    wytnij("4_2_QPSK", decyzje=(49,83,336,356))
    wytnij("5_2_wszytko", wejscie=(95,568,838,778), ramka=(824,565,1854,805),
           ascii=(32,925,735,1034), d0=(74,159,359,432), d7=(819,137,1104,410),
           d8=(1434,153,1719,426), d9=(2059,193,2344,466),
           d1=(2629,180,2914,453), d2=(3143,165,3428,438), d3=(3404,598,3689,871))
    wytnij("5_2_comment_a", wariantA=(186,585,613,686), a8=(1434,143,1719,416),
           a9=(2059,184,2344,457), a1=(2629,171,2914,444), lag=(1040,677,1165,735))
