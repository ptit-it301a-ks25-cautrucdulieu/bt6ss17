# PHAN TICH - BT6: Loi dai "Gia tot" tren trang shop Lazada

## 1. Input/Output

- Input: `prices` la list gia; `k` la so mon can hien thi.
- Output: list moi gom `min(k, len(prices))` gia nho nhat, tang dan.
- `k <= 0` hoac list rong: tra `[]`.
- `k > len(prices)`: tra ve tat ca gia theo thu tu tang dan.
- Gia trung nhau van duoc giu du so lan xuat hien. Ham khong sua list `prices` ban dau.

## 2. Chay tay ma cu voi k = 3

List ban dau: `[259, 99, 149, 389, 129, 99, 459, 75, 199]`

- Sau luot 1: tim 75, doi voi 259: `[75, 99, 149, 389, 129, 99, 459, 259, 199]`.
- Sau luot 2: gia nho nhat phan con lai la 99, da o vi tri 1: `[75, 99, 149, 389, 129, 99, 459, 259, 199]`.
- Sau luot 3: tim 99 va doi voi 149: `[75, 99, 99, 389, 129, 149, 459, 259, 199]`.

Ba gia dau `[75, 99, 99]` dung, nhung ma cu sap xep truc tiep tren `prices`, nen thu tu dang ban cua trang shop bi thay doi.

## 3. Nguyen nhan va cach sua

Dong gay thay doi list goc la phep hoan doi `prices[i], prices[min_index] = prices[min_index], prices[i]`. Tao ban sao truoc khi Selection sort bang `result = prices.copy()`, sau do sap xep `result` va tra `result[:so_luong]`. Van dung Selection sort tung phan, khong dung `sort()` hay `sorted()`.

## 4. Truong hop k va loi bien

- `k = -2`: `range(-2)` co 0 luot; `prices[:-2]` tra ve tat ca phan tu tru 2 phan tu cuoi.
- `k = 0`: `range(0)` co 0 luot va `prices[:0]` la `[]`, nen tinh co ket qua dung.
- 4 mon, `k = 10`: loi xay ra o luot thu 5 (i = 4), khi truy cap phan tu `result[min_index]` voi chi so 4 trong list chi co 4 phan tu, gay `IndexError`. Gioi han so luot bang `min(k, len(result))` de tranh loi.

## 5. Do phuc tap

So phep so sanh khi chay k luot tren n phan tu:
`(n - 1) + (n - 2) + ... + (n - k) = kn - k(k + 1)/2`.

Voi n = 2.000, k = 5: `1999 + 1998 + 1997 + 1996 + 1995 = 9.985` phep so sanh. Xep ca list bang Selection sort can `n(n-1)/2 = 1.999.000` phep so sanh. Chay k luot phu hop khi chi can k gia nho nhat va k nho hon nhieu so voi n. Neu k = n thi hai cach deu xep ca list va co cung so phep so sanh.

Thoi gian xap xi O(nk), toi da O(n^2) khi k >= n. Bo nho phu O(n) do tao ban sao. Neu muon khong sao chep ca list co the dung heap kich thuoc k hoac tao mang chi so rieng; khong can cai dat trong bai nay.

## 6. Bo du lieu thu va ket qua chay

| Dau vao | Ket qua mong doi | Ket qua chay |
|---|---|---|
| `([], 3)` | `[]` | `[]` |
| `([4, 1, 3], 0)` | `[]` | `[]` |
| `([4, 1, 3], -2)` | `[]` | `[]` |
| `([120, 80, 95, 60], 10)` | `[60, 80, 95, 120]` | `[60, 80, 95, 120]` |
| `([5, 2, 2, 8, 2], 3)` | `[2, 2, 2]` | `[2, 2, 2]` |

Da kiem tra 5 test bang pytest.
