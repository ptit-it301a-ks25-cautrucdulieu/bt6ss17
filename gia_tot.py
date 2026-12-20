def cheapest_k(prices, k):
    # Gia tri k khong duong hoac list rong thi tat dai Gia tot.
    if k <= 0 or not prices:
        return []

    # Sao chep de khong lam thay doi thu tu dang ban tren trang shop.
    result = prices.copy()
    so_luong = min(k, len(result))

    # Selection sort tung phan: moi luot dua gia nho nhat con lai len dau.
    for i in range(so_luong):
        min_index = i
        for j in range(i + 1, len(result)):
            if result[j] < result[min_index]:
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]

    return result[:so_luong]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
