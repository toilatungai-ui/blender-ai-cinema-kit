# AGENTS.md — Quy Chuẩn Vận Hành 2 Chặng Cho AI Agent

Tài liệu này quy định luật vận hành bắt buộc cho mọi AI Agent (Antigravity, ChatGPT Codex, Claude Code) khi sử dụng bộ `blender-ai-cinema-kit`.

## 1. Phân vai 2 Chặng minh bạch
- **Chặng 1 (Tiền kỳ & Tài sản):** Dựng khung 3D Blender tỷ lệ 1:1 → Chấm điểm qua `RUBRIC.md` (`≥ 90/100`) → Khóa `docs/5_HARD_LOCKS_STYLE_BIBLE.md` → Gọi Higgsfield MCP tạo ảnh 2K & video → Chạy Image QA Gate trước khi chuyển sang bước video.
- **Chặng 2 (Phân tích & Dựng Hậu Kỳ):** Tiếp nhận hồ sơ Chặng 1 + footage quay thật (`talking_head` + `screen_record`) → Xóa 100% âm thanh màn hình (`-map 0:v:0 -an`) → Lọc khoảng lặng, nói vấp, câu lặp 2 lần → Trình **Cut-List chờ duyệt (Human Gate)** → Dựng Master 16:9 (`−14 LUFS`, `TP ≤ −1.5 dBTP`) + Trailer + Thumbnail 2K.
  - **Bắt buộc đủ 3 lớp hoàn thiện hậu kỳ (Zero Dry-Cut Rule):** (1) **BGM ambient** ducking `−20 dB` dưới giọng nói (tự tắt trong đoạn nhúng clip demo có nhạc riêng); (2) **SFX chuyển cảnh & UI** (`open-boomph`, `transition-woosh` ở mọi mốc đổi chương, `pop-blip` ở thẻ pop-up/overlay, `cta-ping` ở End Screen); (3) **Motion Highlight** cho các gạch đầu dòng / thành phần đang được nhắc tới.

## 2. 5 Luật An Toàn Bắt Buộc
1. **Score Before Render:** Dưới `90/100` ở bước Blender tuyệt đối không gọi API tạo ảnh/video tốn credit.
2. **Human-in-the-Loop Gate:** Mọi bảng Cut-List, chi phí credit và bản Master cuối đều phải dừng chờ con người duyệt.
3. **Max Retries = 3:** Quá 3 vòng sửa cho cùng 1 cảnh/lỗi phải dừng lại và báo cáo, không lặp vô hạn đốt quota.
4. **Zero Secret Leakage:** Tuyệt đối không in, không ghi vào log và không commit `.env`, API Key, Token hoặc đường dẫn cá nhân lên Git.
5. **No Hallucinated Metrics:** Không bịa điểm thực đo, thời gian chạy hoặc mức tiêu thụ credit khi chưa có log kiểm chứng.
