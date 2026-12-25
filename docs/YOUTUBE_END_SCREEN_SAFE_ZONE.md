# Chuẩn Vùng An Toàn YouTube End Screen & Info Card (1920×1080)

Thông số đã kiểm chứng thực tế để thiết kế End Screen (15–20 giây cuối) khớp trực tiếp trong YouTube Studio mà không bị che chữ hoặc chạm mép:

| Thành phần | Tọa độ khung (`1920×1080`) | Kích thước | Lưu ý YouTube Studio |
|---|---|---|---|
| **Video Card (trái)** | `(192, 318)` → `(992, 768)` | `800 × 450 px` (16:9) | Có thể kéo giãn góc cho vừa khít khung |
| **Nút Subscribe (phải)** | `(1305, 393)` → `(1615, 703)` | Đường kính `310 px` | YouTube cố định cỡ ~296–306 px, chừa viền thở 2–7 px |
| **Pop-up Info Card** | Góc trên phải (`y: 40–180`) | 5 giây | Đặt ngay dưới vị trí thẻ `i` mặc định của YouTube |
| **Thời lượng End Screen** | 15–20 giây cuối | Tối đa `20s` | Không đặt chữ quan trọng ở 150 px đáy (vùng thanh tua) |
