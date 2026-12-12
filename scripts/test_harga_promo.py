"""Run: python3 scripts/test_harga_promo.py  — weekend promo rule: every treatment is 50% off the normal price, except GGS Cowok haircuts and haircut packages: 20% off."""
from harga_promo import harga_promo, SLIDES, SLIDES_COWOK, DISKON, DISKON_COWOK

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
    assert sum(len(rows) for _, secs in SLIDES for _, rows in secs) == 87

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
