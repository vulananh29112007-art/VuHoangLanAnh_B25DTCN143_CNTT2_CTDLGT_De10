# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:** Vũ Hoàng Lan Anh
- **Lớp:** CNTT2
- **Link repository:** https://github.com/vulananh29112007-art/VuHoangLanAnh_B25DTCN143_CNTT2_CTDLGT_De10
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
  https://share.gemini.google/37JRpZq2NS7q

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Dán nguyên văn kết quả chạy lệnh trên máy bạn vào đây – xoá dòng này)
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = -1; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = -1; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = -1; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 0; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng | Sai | `size()` trả `-1` thay vì `0` (dù `roi_hang` trả `True`, `to_list() = []`, `head` và `tail` đều `None`). Chỗ sai nằm ở `enqueue(self, value)` (Pha 1) thiếu `self._size += 1`, nên khi tạo hàng `tao("BH-111")` biến `_size` vẫn là `0`; lúc `roi_hang("BH-111")` giảm `self._size -= 1` thì `_size` tụt thành `-1`. |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Sai | `size()` trả `-1` ở cả hai lần in thay vì `2` rồi `3` (các con trỏ `head`, `tail` và `to_list()` đều đúng). Chỗ sai vẫn ở `enqueue(self, value)` thiếu `self._size += 1`: thêm `BH-111`, `BH-222`, `BH-333` xong `_size` vẫn là `0`; gỡ `BH-333` giảm còn `-1`; thêm tiếp `BH-444` thì `_size` không tăng nên giữ nguyên `-1`. |
| TH4. Mã bảo hành không có trong hàng | Sai | `size()` trả `0` dù trong hàng có 2 máy `['BH-111', 'BH-222']` (đáng lẽ phải là `2`). Riêng `roi_hang("BH-999")` xử lý đúng (trả `False`, giữ nguyên danh sách và không trừ `_size`), nhưng do `enqueue(self, value)` thiếu `self._size += 1` nên `_size` ngay từ đầu đã là `0` thay vì `2`. |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất (`value` nằm ở cuối hàng hoặc không tồn tại), vòng lặp `while` phải duyệt tuần tự qua toàn bộ n node tính từ `head`. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Khi đã có sẵn `curr` và `prev`, việc gỡ node chỉ thực hiện số lượng cố định phép kiểm tra, gán lại con trỏ (`head`, `prev.next`, `tail`) và giảm `self._size`, không phụ thuộc vào n. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp của cả `roi_hang` vẫn giữ nguyên là O(n). Danh sách liên kết đôi chỉ giúp truy cập node liền trước để gỡ trong O(1) khi đã có con trỏ tới node đó, còn bước tìm node có giá trị `value` vẫn phải duyệt tuần tự từ đầu đến cuối qua tối đa n node nên tổng độ phức tạp vẫn là O(n) + O(1) = O(n).