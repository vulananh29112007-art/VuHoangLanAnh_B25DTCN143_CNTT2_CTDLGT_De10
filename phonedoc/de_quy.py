"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_phi(ds_phi):
    """Tổng phí sửa (nghìn đồng) trong list ds_phi, tính bằng đệ quy.
    Ví dụ: tong_phi([150, 200, 90]) trả 440; tong_phi([]) trả 0."""
    if len(ds_phi) == 0:
        return 0
    return ds_phi[0] + tong_phi(ds_phi[1:])


def la_doi_xung(ma):
    """Mã giảm giá đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("PDP") trả True; la_doi_xung("PD") trả False."""
    # SUA_LOI
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
