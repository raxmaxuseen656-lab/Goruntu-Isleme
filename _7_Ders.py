import cv2
import numpy as np


# 1. GERME
def germe(gri):
    return cv2.normalize(gri, None, 0, 255, cv2.NORM_MINMAX)


# 2. HISTOGRAM ESITLEME
def esitleme(gri):
    return cv2.equalizeHist(gri)


# 3. CLAHE
def clahe_uygula(gri, limit=2.5, kare=(8, 8)):
    clahe = cv2.createCLAHE(
        clipLimit=limit,
        tileGridSize=kare
    )
    return clahe.apply(gri)


# 4. RENKLI CLAHE
def renkli_clahe(bgr, limit=2.5, kare=(8, 8)):
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    clahe = cv2.createCLAHE(
        clipLimit=limit,
        tileGridSize=kare
    )

    l_yeni = clahe.apply(l)

    sonuc = cv2.merge([l_yeni, a, b])

    return cv2.cvtColor(sonuc, cv2.COLOR_LAB2BGR)


# 5. YANLIS RENKLI ESITLEME
def renkli_yanlis_yol(bgr):
    b, g, r = cv2.split(bgr)

    return cv2.merge([
        cv2.equalizeHist(b),
        cv2.equalizeHist(g),
        cv2.equalizeHist(r)
    ])


# 6. ORNEK GORUNTU URETME
def ornek_uret(tur="dusuk_kontrast"):
    gri = np.full((240, 320), 120, np.uint8)

    cv2.rectangle(gri, (50, 50), (150, 180), 130, -1)
    cv2.circle(gri, (230, 120), 50, 110, -1)

    cv2.putText(
        gri, "ORNEK", (80, 220),
        cv2.FONT_HERSHEY_SIMPLEX, 0.7, 135, 2
    )

    return gri


# 7. ZOR GORUNTU URETME
def zor_ornek_uret(gen=320, yuk=240):
    rng = np.random.default_rng(7)

    sahne = np.full((yuk, gen), 128, np.uint8)

    for _ in range(40):
        x = int(rng.integers(10, gen - 10))
        y = int(rng.integers(10, yuk - 10))
        r = int(rng.integers(6, 18))

        cv2.circle(
            sahne, (x, y), r,
            int(rng.choice([95, 165])), -1
        )

    cv2.putText(
        sahne, "SOL", (30, 130),
        cv2.FONT_HERSHEY_SIMPLEX, 1.2, 165, 3
    )

    cv2.putText(
        sahne, "SAG", (200, 130),
        cv2.FONT_HERSHEY_SIMPLEX, 1.2, 95, 3
    )

    isik = np.tile(
        np.linspace(0.10, 1.45, gen, dtype=np.float32),
        (yuk, 1)
    )

    gri = np.clip(sahne * isik, 0, 255).astype(np.uint8)

    cv2.circle(gri, (285, 35), 12, 255, -1)

    return gri


# 8. LOKAL KONTRAST
def lokal_kontrast(gri, pencere=15):
    f = gri.astype(np.float32)

    ort = cv2.blur(f, (pencere, pencere))
    ort_kare = cv2.blur(f * f, (pencere, pencere))

    varyans = np.maximum(ort_kare - ort * ort, 0)

    return float(np.sqrt(varyans).mean())


# 9. HISTOGRAM CIZME
def histogram_ciz(gri):
    hist = cv2.calcHist(
        [gri], [0], None, [256], [0, 256]
    )

    hist = cv2.normalize(
        hist, None, 0, 80, cv2.NORM_MINMAX
    )

    grafik = np.zeros((100, 256, 3), np.uint8)

    for x in range(256):
        yukseklik = int(hist[x])

        cv2.line(
            grafik,
            (x, 99),
            (x, 99 - yukseklik),
            (255, 255, 255), 1
        )

    return grafik


# 10. SUTUN OLUSTURMA
def sutun(gri, baslik):
    ust = cv2.cvtColor(
        cv2.resize(gri, (256, 200)),
        cv2.COLOR_GRAY2BGR
    )

    cv2.putText(
        ust, baslik, (8, 22),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5, (0, 255, 255), 2
    )

    return np.vstack([ust, histogram_ciz(gri)])


# 11. DENEY
def deney(gri, pencere_adi, baslik):

    sonuclar = [
        ("1. ORIJINAL", gri),
        ("2. GERME", germe(gri)),
        ("3. ESITLEME", esitleme(gri)),
        ("4. CLAHE", clahe_uygula(gri))
    ]

    print("=" * 66)
    print(baslik)
    print("=" * 66)

    for ad, g in sonuclar:
        print(
            f"{ad:12} -> "
            f"ortalama={g.mean():6.1f} "
            f"global std={g.std():5.1f} "
            f"yerel kontrast={lokal_kontrast(g):5.1f}"
        )

    panel = np.hstack([
        sutun(g, ad) for ad, g in sonuclar
    ])

    cv2.imshow(pencere_adi, panel)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# 12. ANA PROGRAM
if __name__ == "__main__":

    # DENEY A
    deney(
        ornek_uret("dusuk_kontrast"),
        "Deney A - Dusuk Kontrast",
        "DENEY A : DUZGUN ISIK, DUSUK KONTRAST"
    )

    print("\nGERME, ESITLEME VE CLAHE KARSILASTIRMASI")

    # DENEY B
    deney(
        zor_ornek_uret(),
        "Deney B - Dengesiz Isik",
        "DENEY B : DENGESIZ ISIK + GUNES YANSIMASI"
    )

    # RENKLI GORUNTU
    renkli = cv2.imread("veri/resim/ornek.jpg")

    if renkli is None:
        renkli = cv2.applyColorMap(
            zor_ornek_uret(),
            cv2.COLORMAP_OCEAN
        )

    renkli = cv2.resize(renkli, (320, 240))

    kiyas = np.hstack([
        renkli,
        renkli_yanlis_yol(renkli),
        renkli_clahe(renkli)
    ])

    for metin, x in [
        ("ORIJINAL", 10),
        ("YANLIS: BGR", 330),
        ("DOGRU: LAB + CLAHE", 650)
    ]:
        cv2.putText(
            kiyas, metin, (x, 22),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5, (255, 255, 255), 2
        )

    print("\nRenkli goruntu karsilastirmasi")

    cv2.imshow(
        "Renkli Goruntu Karsilastirmasi",
        kiyas
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()
