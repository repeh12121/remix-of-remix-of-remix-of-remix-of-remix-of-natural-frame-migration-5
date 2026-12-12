"""Run: python3 scripts/test_harga_promo.py  — weekend promo rule: every treatment is 50% off the normal price, except GGS Cowok haircuts and haircut packages: 20% off."""
from harga_promo import harga_promo, promo_baris, SLIDES, SLIDES_COWOK, DISKON, DISKON_COWOK, DISKON_BEAUTY

def test_single_price_is_halved():
    assert harga_promo('50.000') == '25.000'
    assert harga_promo('25.000') == '12.500'
    assert harga_promo('175.000') == '87.500'

def test_range_halves_both_ends():
    assert harga_promo('650.000 - 1.000.000') == '325.000 - 500.000'
    assert harga_promo('2.000 - 3.000') == '1.000 - 1.500'

def test_start_price_in_k():
    assert harga_promo('Start 100K') == 'Start 50K'

def test_price_list_is_complete():
    assert sum(len(rows) for _, secs in SLIDES for _, rows in secs) == 86

def beauty_promo(name):
    for _, secs in SLIDES:
        for title, rows in secs:
            for r in rows:
                if r[0] == name: return r[1], promo_baris(r[0], r[1], DISKON_BEAUTY.get(title, DISKON))
    raise KeyError(name)

def test_beauty_bundling_is_not_in_the_promo():
    for _, secs in SLIDES:
        for title, rows in secs:
            if title == 'Bundling Package':
                assert len(rows) == 8 and all(promo_baris(r[0], r[1], DISKON_BEAUTY.get(title, DISKON)) is None for r in rows)

def test_beauty_plain_nails_are_35000():
    assert beauty_promo('Kuku asli polos/glitter') == ('50.000', '35.000')
    assert beauty_promo('Kuku asli kaki') == ('50.000', '35.000')

def test_beauty_kuku_asli_motif_is_removed():
    assert all(r[0] != 'Kuku asli motif' for _, secs in SLIDES for _, rows in secs for r in rows)

def test_beauty_motif_and_accessories_have_no_discount():
    for n in ('Motif', 'Motif sulit', 'Tambah aksesoris'): assert beauty_promo(n)[1] is None

def test_beauty_lice_treatment_with_catok():
    assert beauty_promo('Treatment kutu anak (1-5 th) + catok') == ('175.000', '100.000')
    assert beauty_promo('Treatment kutu dewasa + catok') == ('200.000', '135.000')

def test_beauty_other_rows_stay_50_percent_off():
    assert beauty_promo('Kuku asli cat eye') == ('100.000', '50.000')
    assert beauty_promo('Treatment rambut bercabang') == ('100.000', '50.000')

def test_beauty_dandruff_mask_and_treatment():
    assert beauty_promo('Masker ketombe') == ('150.000', '75.000')
    assert beauty_promo('Treatment ketombe') == ('250.000', '125.000')
    hair = [r[0] for _, secs in SLIDES for t, rows in secs if t == 'Hair Treatment' for r in rows]
    assert 'Masker' not in hair and len(hair) == 5

def cowok_promo(name):
    for _, secs in SLIDES_COWOK:
        for title, rows in secs:
            for r in rows:
                if r[0] == name: return harga_promo(r[1], DISKON_COWOK.get(title, DISKON))

def test_cowok_haircut_is_20_percent_off():
    assert cowok_promo('Anak & Pelajar') == '20.000'
    assert cowok_promo('Dewasa (only cut)') == '28.000'
    assert cowok_promo('Botak Licin') == '32.000'
    assert cowok_promo('Panjang Gondrong') == '32.000'

def test_cowok_haircut_packages_are_20_percent_off():
    assert cowok_promo('Paket G (Ganteng)') == '36.000'
    assert cowok_promo('Paket GP (Ganteng Pisan)') == '40.000'
    assert cowok_promo('Paket GPS (Ganteng Pisan Sob)') == '80.000'
    assert cowok_promo('Paket GPSS (Ganteng Pisan Sob Sob)') == '60.000'

def test_cowok_other_treatments_stay_50_percent_off():
    assert cowok_promo('Keramas') == '5.000'
    assert cowok_promo('Colouring Bleaching') == '175.000'

def test_cowok_price_list_is_complete():
    assert sum(len(rows) for _, secs in SLIDES_COWOK for _, rows in secs) == 21

if __name__ == '__main__':
    for n, f in list(globals().items()):
        if n.startswith('test_'): f(); print('ok', n)
