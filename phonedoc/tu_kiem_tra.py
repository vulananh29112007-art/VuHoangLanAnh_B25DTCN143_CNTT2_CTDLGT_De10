"""Tự kiểm tra nhanh các trường hợp cơ bản. Chạy trong thư mục phonedoc: python tu_kiem_tra.py
Đạt hết ở đây CHƯA CHẮC được đủ điểm: bài được chấm thêm với nhiều dữ liệu và trường hợp biên khác.
Không sửa file này.
"""


def kiem(ten, viec):
    try:
        viec()
        print("ĐẠT       ", ten)
    except Exception as loi:
        print("CHƯA ĐẠT  ", ten, "->", type(loi).__name__, loi)


def bang(nhan, mong, kq):
    assert kq == mong, f"{nhan} phải là {mong!r}, nhận được {kq!r}"


def k42():
    from hang_doi import LinkedQueue
    q = LinkedQueue()
    q.enqueue("BH-111")
    q.enqueue("BH-222")
    bang("size() sau 2 lần enqueue", 2, q.size())
    bang("dequeue() lần 1", "BH-111", q.dequeue())
    bang("size() sau 1 lần dequeue", 1, q.size())
    bang("dequeue() lần 2", "BH-222", q.dequeue())


def k43_huy():
    from lich_bao_hanh import LichBaoHanh
    lich = LichBaoHanh()
    lich.dat_bao_hanh("BH-111")
    lich.dat_bao_hanh("BH-222")
    bang("huy_bao_hanh(\"BH-111\")", True, lich.huy_bao_hanh("BH-111"))
    bang("ds_bao_hanh sau khi huỷ", ["BH-222"], lich.ds_bao_hanh)
    bang("hoan_tac()", "BH-111", lich.hoan_tac())
    bang("ds_bao_hanh sau khi hoàn tác thao tác huỷ", ["BH-111", "BH-222"], lich.ds_bao_hanh)


def k43_dat():
    from lich_bao_hanh import LichBaoHanh
    lich = LichBaoHanh()
    lich.dat_bao_hanh("BH-111")
    lich.dat_bao_hanh("BH-222")
    bang("hoan_tac()", "BH-222", lich.hoan_tac())
    bang("ds_bao_hanh sau khi hoàn tác thao tác đặt lịch", ["BH-111"], lich.ds_bao_hanh)


def k45a():
    from de_quy import tong_phi
    bang("tong_phi([150, 200, 90])", 440, tong_phi([150, 200, 90]))
    bang("tong_phi([7])", 7, tong_phi([7]))


def k45b():
    from de_quy import la_doi_xung
    bang("la_doi_xung(\"PDP\")", True, la_doi_xung("PDP"))
    bang("la_doi_xung(\"PD\")", False, la_doi_xung("PD"))


def k44_lam_lai():
    from lich_bao_hanh import LichBaoHanh
    lich = LichBaoHanh()
    lich.dat_bao_hanh("X1")
    lich.dat_bao_hanh("X2")
    bang("hoan_tac()", "X2", lich.hoan_tac())
    bang("lam_lai() sau khi hoàn tác thao tác đặt lịch", "X2", lich.lam_lai())
    bang("ds_bao_hanh sau khi làm lại", ["X1", "X2"], lich.ds_bao_hanh)
    bang("hoan_tac() ngay sau khi làm lại", "X2", lich.hoan_tac())
    bang("ds_bao_hanh sau khi hoàn tác lần nữa", ["X1"], lich.ds_bao_hanh)
    lich.dat_bao_hanh("X3")
    bang("lam_lai() sau thao tác mới dat_bao_hanh(\"X3\")", None, lich.lam_lai())
    bang("ds_bao_hanh cuối ví dụ", ["X1", "X3"], lich.ds_bao_hanh)


def k44_xen_ke():
    from lich_bao_hanh import LichBaoHanh
    lich = LichBaoHanh()
    for bs in ["X1", "X2", "X3"]:
        lich.dat_bao_hanh(bs)
    lich.huy_bao_hanh("X1")
    lich.hoan_tac()
    lich.hoan_tac()
    bang("ds_bao_hanh sau 2 lần hoàn tác", ["X1", "X2"], lich.ds_bao_hanh)
    bang("lam_lai() lần 1", "X3", lich.lam_lai())
    bang("lam_lai() lần 2 (làm lại thao tác huỷ)", "X1", lich.lam_lai())
    bang("ds_bao_hanh sau 2 lần làm lại", ["X2", "X3"], lich.ds_bao_hanh)
    bang("hoan_tac() sau khi làm lại", "X1", lich.hoan_tac())
    bang("ds_bao_hanh cuối cùng", ["X1", "X2", "X3"], lich.ds_bao_hanh)


def k46():
    from hang_doi import LinkedQueue
    q = LinkedQueue()
    for bs in ["BH-111", "BH-222", "BH-333"]:
        q.enqueue(bs)
    bang("roi_hang(\"BH-222\")", True, q.roi_hang("BH-222"))
    bang("to_list() sau khi máy giữa rời hàng", ["BH-111", "BH-333"], q.to_list())


print("--- PHA 1 ---")
kiem("4.2 LinkedQueue: enqueue, dequeue, size", k42)
kiem("4.3 LichBaoHanh: huy_bao_hanh rồi hoan_tac", k43_huy)
kiem("4.3 LichBaoHanh: dat_bao_hanh rồi hoan_tac", k43_dat)
kiem("4.4 LichBaoHanh: ví dụ trong đề (làm lại, hoàn tác sau khi làm lại, thao tác mới)", k44_lam_lai)
kiem("4.4 LichBaoHanh: hoàn tác, làm lại xen kẽ với thao tác huỷ", k44_xen_ke)
kiem("4.5.a tong_phi", k45a)
kiem("4.5.b la_doi_xung với 2 mã ví dụ (chưa thử mã độ dài chẵn: tự thử theo đề)", k45b)
print("--- PHA 2 ---")
kiem("4.6 roi_hang: máy ở giữa hàng (các trường hợp biên: chạy kiem_chung.py)", k46)
