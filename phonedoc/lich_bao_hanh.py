"""Mục 4.3 và 4.4: danh sách lịch bảo hành trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichBaoHanh:
    def __init__(self):
        self.ds_bao_hanh = []              # mã bảo hành theo thứ tự đặt trong lịch bảo hành
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_bao_hanh(self, ma_bao_hanh):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã bảo hành vào cuối danh sách, ghi ("dat", ma_bao_hanh).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_bao_hanh.append(ma_bao_hanh)
        self._lich_su.push(("dat", ma_bao_hanh))
        self._lam_lai.is_empty()

    def huy_bao_hanh(self, ma_bao_hanh):
        """Huỷ lần xuất hiện đầu tiên của ma_bao_hanh, ghi ("huy", ma_bao_hanh, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        try:
            vi_tri = self.ds_bao_hanh.index(ma_bao_hanh)
        except ValueError:
            return False
        self.ds_bao_hanh.pop(vi_tri)
        self._lich_su.push(("huy", ma_bao_hanh, vi_tri))
        self._lam_lai.is_empty()
        

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã bảo hành.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        if self._lich_su.is_empty():
            return None

        thao_tac = self._lich_su.pop()
        loai, ma_bao_hanh = thao_tac[0], thao_tac[1]

        if loai == "dat":
            self.ds_bao_hanh.pop()
        else:
            vi_tri = thao_tac[2]
            self.ds_bao_hanh.insert(vi_tri, ma_bao_hanh)

        self._lam_lai.push(thao_tac)
        return ma_bao_hanh

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_bao_hanh (không gọi dat_bao_hanh, huy_bao_hanh),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã bảo hành. _lam_lai rỗng thì trả None."""
        if self._lam_lai.is_empty:
            return None

        thao_tac = self._lam_lai.pop()
        loai,ma_bao_hanh = thao_tac[0], thao_tac[1]

        if loai == "dat":
            self.ds_bao_hanh.append(ma_bao_hanh)
        else:
            vi_tri = thao_tac[2]
            self.ds_bao_hanh.pop(vi_tri)

        self._lich_su.push(thao_tac)
        return ma_bao_hanh


        
        
