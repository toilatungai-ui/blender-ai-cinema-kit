# TASK CONTRACT TEMPLATE — Hợp Đồng Giao Việc Cho AI Agent Hậu Kỳ

**Dự án:** `<ten-du-an>`  
**Người duyệt cổng cuối (Human Gate):** `<Ten_Founder>`  
**Agent thực thi Chặng 2:** ChatGPT Codex / Claude Code  

## 1. Đầu vào bàn giao từ Chặng 1
- `01_blender_test/`: file `.blend`, `shotlist_manifest.json`, bảng điểm `≥ 90/100`.
- `02_footage/`: `talking_head.MOV` (Primary Audio) và `screen_record.mov` (chỉ lấy hình, xóa tiếng `-an`).
- `06_voice/`: file giọng Trailer (nếu có) + transcript word-level đã bóc băng sẵn để tiết kiệm hạn mức.
- `07_slides/`: bộ Slide PNG 16:9, đồ họa UI, cặp ảnh so sánh Blender vs AI.

## 2. Đầu ra bắt buộc (Deliverables)
1. **Checkpoint 1 (Chưa render):** `CUT_LIST_APPROVAL.md` (cắt khoảng lặng, nói vấp, lặp 2 lần) + `CHAPTER_TIMELINE.json`.
2. **Video Trailer 16:9 (~40–45s):** `1920×1080`, 30fps, H.264 Rec.709, `−14 LUFS`, `TP ≤ −1.5 dBTP`.
3. **Video Master 16:9 (< 15 phút):** áp dụng micro-crossfade `20ms` giữa các điểm cắt, xóa 100% tiếng `screen_record`, **bắt buộc trộn BGM ambient (ducking `−20 dB`, tắt trong đoạn demo có sẵn nhạc) + SFX chuyển chương/pop-up + hiệu ứng chuyển động/highlight thành phần**, nhúng chapter markers MP4, xuất kèm file `.srt`.
4. **02 Mẫu Thumbnail 2K (2560×1440 JPG)** phục vụ A/B Test CTR.

## 3. Luật tiết kiệm hạn mức & Điều kiện dừng
- Không đọc thô file JSON word-level hàng nghìn từ vào context window; dùng script Python xử lý trực tiếp trên đĩa.
- `Max Retries = 3` cho mọi bước tự động.
- Không tự ý đăng video, không gắn thẻ trên YouTube Studio và không phát sinh credit ngoài phạm vi duyệt.
