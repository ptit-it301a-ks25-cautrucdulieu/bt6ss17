from gia_tot import cheapest_k


def test_shop_mau_va_khong_sua_list():
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    assert cheapest_k(prices, 3) == [75, 99, 99]
    assert prices == [259, 99, 149, 389, 129, 99, 459, 75, 199]


def test_list_rong():
    assert cheapest_k([], 3) == []


def test_k_khong_duong():
    prices = [4, 1, 3]
    assert cheapest_k(prices, 0) == []
    assert cheapest_k(prices, -2) == []
    assert prices == [4, 1, 3]


def test_k_lon_hon_so_phan_tu():
    assert cheapest_k([120, 80, 95, 60], 10) == [60, 80, 95, 120]


def test_gia_trung_nhau():
    assert cheapest_k([5, 2, 2, 8, 2], 3) == [2, 2, 2]
