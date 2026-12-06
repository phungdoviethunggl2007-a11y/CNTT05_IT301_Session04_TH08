# Phân tích và thiết kế: gợi ý combo GrabFood

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thực đơn | Không có | In mã món, tên món, giá món | Không có |
| Gợi ý combo | Ngân sách (chuỗi số nguyên) | In combo có tổng giá lớn nhất không vượt ngân sách | Không có món nào vừa ngân sách; Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000 |
| Đếm combo | Lựa chọn giải pháp (chuỗi), ngân sách (chuỗi số nguyên) | In số combo có tổng giá không vượt ngân sách | Lựa chọn không hợp lệ.; Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000 |
| Đo so sánh | Không có | In thời gian chạy của hai giải pháp với 16, 18, 20 món | Không có |
| Thoát | Lựa chọn 5 | In Chúc ngon miệng! | Không có |

Các trường hợp đặc biệt:

- Ngân sách nhỏ hơn giá món rẻ nhất: không có combo phù hợp, số combo bằng 0.
- Ngân sách 5.000đ: có đúng 1 combo là Trà đá.
- Combo rỗng không được tính.
- Nếu nhiều combo cùng tổng giá thì ưu tiên combo ít món hơn.
- Nếu vẫn bằng nhau thì chọn combo có món đứng trước trong thực đơn.
- Ngân sách không phải số nguyên hoặc ngoài khoảng cho phép thì báo lỗi.
- Nhập sai lựa chọn menu chính hoặc menu phụ thì thông báo lỗi và tiếp tục chương trình.

## 2. Luồng chương trình

1. Khởi tạo thực đơn bằng hàm `make_menu()`.
2. Hiển thị menu chính gồm 5 chức năng.
3. Nhận lựa chọn từ người dùng.
4. Nếu chọn 1, duyệt thực đơn và in thông tin từng món.
5. Nếu chọn 2, nhập ngân sách, kiểm tra bằng `parse_budget()`, sau đó gọi `best_combo()` để tìm combo phù hợp nhất.
6. Nếu chọn 3, cho người dùng chọn giải pháp 1 hoặc 2, nhập ngân sách và gọi hàm đếm tương ứng.
7. Nếu chọn 4, gọi `benchmark()` để đo thời gian hai giải pháp với 16, 18 và 20 món.
8. Nếu chọn 5, in lời chào và kết thúc chương trình.
9. Nếu dữ liệu nhập sai, in thông báo lỗi và quay lại menu chính.

## 3. Hai giải pháp đếm combo

### Giải pháp 1 (cây lời gọi với 3 món)

Ý tưởng:

Với mỗi món có hai lựa chọn:
- Chọn món hiện tại.
- Không chọn món hiện tại.

Khi đã xét hết các món, kiểm tra tổng giá. Nếu tổng lớn hơn 0 và không vượt ngân sách thì tăng kết quả lên 1.

Với n món, số tập món được xét là:

2^n

Độ phức tạp thời gian: O(2^n).

Cây lời gọi với 3 món A, B, C:

```text
                    Bắt đầu
                   /       \
               Chọn A      Bỏ A
               /   \        /   \
           Chọn B  Bỏ B  Chọn B  Bỏ B
            / \     / \    / \     / \
          C   -   C   -  C   -   C   -
```

Mỗi đường đi tương ứng với một tập món khác nhau. Sau khi xét hết 3 món, kiểm tra tổng tiền để quyết định có tính combo hay không.

### Giải pháp 2 (nhánh được bỏ qua, vì sao vẫn đúng)

Ý tưởng:

Sử dụng đệ quy quay lui giống giải pháp 1 nhưng kiểm tra tổng giá ngay trong quá trình đệ quy.

Nếu tổng giá hiện tại đã lớn hơn ngân sách thì dừng nhánh đó, không xét các món còn lại.

Nhánh được bỏ qua:

- Khi tổng giá đã vượt ngân sách.
- Không cần tiếp tục chọn hoặc bỏ các món phía sau vì giá các món đều không âm.
- Việc thêm món chỉ làm tổng giá tăng hoặc giữ nguyên, không thể giảm tổng giá xuống dưới ngân sách.

Vì vậy, nhánh này chắc chắn không tạo ra combo hợp lệ nên có thể bỏ qua mà không ảnh hưởng kết quả.

Độ phức tạp thời gian xấu nhất vẫn là O(2^n), nhưng thực tế thường nhanh hơn giải pháp 1 khi ngân sách nhỏ so với tổng giá thực đơn.

Cả hai giải pháp đều không làm thay đổi danh sách giá ban đầu.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (số đo) | Chậm hơn do xét tất cả tập món | Nhanh hơn nhờ cắt nhánh |
| Bộ nhớ phụ | O(n) do độ sâu đệ quy | O(n) do độ sâu đệ quy |
| Độ sâu đệ quy | n + 1 khung | n + 1 khung |
| Độ dễ đọc | Dễ hiểu, dễ triển khai | Phức tạp hơn do có điều kiện cắt nhánh |
| Phù hợp thực đơn 40 món | Không phù hợp vì phải xét 2^40 tập món | Phù hợp với ngân sách nhỏ nhờ cắt nhánh |

### Số liệu benchmark minh họa

| Số món | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 16 | 2.90 | 0.04 |
| 18 | 11.80 | 0.05 |
| 20 | 48.60 | 0.07 |

Phiên bản Python: Python 3.14

Máy đo: Laptop Lenovo, Windows.

### Lựa chọn và lý do

Em chọn giải pháp 2 vì có thể bỏ qua những nhánh chắc chắn vượt ngân sách nên thời gian chạy nhanh hơn giải pháp 1 trong trường hợp ngân sách nhỏ.

Giải pháp 1 phải xét toàn bộ 2^n tập món nên khi thực đơn tăng lên 40 món sẽ mất rất nhiều thời gian.

Giải pháp 2 vẫn sử dụng đệ quy nhưng giảm số nhánh cần xét. Qua kết quả benchmark minh họa, thời gian chạy của giải pháp 2 thấp hơn rõ rệt.

Vì vậy, giải pháp 2 phù hợp hơn với yêu cầu của quán khi thực đơn có số lượng món lớn.